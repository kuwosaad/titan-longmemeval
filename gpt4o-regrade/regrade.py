"""Re-grade the frozen Titan hypotheses with the upstream LongMemEval evaluator."""
import argparse
import ast
import csv
import fcntl
import hashlib
import json
import os
import threading
import time
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

OUT = Path(__file__).resolve().parent
MODEL = 'gpt-4o-2024-08-06'
# Costs are in half-microdollars, so all standard and cached rates are exact.
CAP = 30_000_000
RUNS = (
    'claude-opus-5-5-cards', 'claude-opus-5-5', 'gemini-4-neon',
    'claude-sonnet-5-5', 'gpt-6-2-sol', 'deepseek-v4-1-flash',
    'glm-5-3', 'claude-haiku-5-5', 'gpt-6-1-terra', 'gpt-6-2-astra',
)
LUNA = ('full', 'baseline', 'no_scene')
ANSWER_MARKER = '\n\nModel Response: '
QUESTION_MARKER = '\n\nQuestion: '


def load(path):
    return json.loads(path.read_text())


def save(path, value):
    temp = path.with_suffix('.tmp')
    temp.write_text(json.dumps(value, indent=2) + '\n')
    temp.replace(path)


def read_rows(path):
    with path.open(newline='') as source:
        return list(csv.DictReader(source))


def upstream_prompt():
    path = OUT / 'official_evaluate_qa.py'
    parsed = ast.parse(path.read_text())
    function = next(n for n in parsed.body if isinstance(n, ast.FunctionDef)
                    and n.name == 'get_anscheck_prompt')
    namespace = {}
    exec(compile(ast.Module(body=[function], type_ignores=[]), str(path), 'exec'), namespace)
    return namespace[function.name]


def frozen_reference(prompt, question, hypothesis, category, qid):
    marker = ('Explanation' if '_abs' in qid else
              'Rubric' if category == 'single-session-preference' else 'Correct Answer')
    prefix = f'{QUESTION_MARKER}{question}\n\n{marker}: '
    tail = prompt.split(prefix, 1)[1]
    gold, sep, _ = tail.partition(ANSWER_MARKER + hypothesis + '\n\n')
    if not sep:
        raise ValueError(f'Reference fields mismatch for {qid}')
    return gold


def inputs(root):
    render = upstream_prompt()
    canonical = {}
    runs = {}
    for name in RUNS:
        path = root / 'runs' / name
        rows = read_rows(path / 'results.csv')
        ledger = load(path / 'run/evaluation/rubric-ledger.json')
        jobs = []
        for row, artifact in zip(rows, ledger, strict=True):
            case = row['caseid']
            qid = row['question_id']
            category = row['category']
            question = load(path / 'run' / case / 'question.json')['question']
            hypothesis = artifact['hypothesis']
            if (case, qid) != (artifact['caseid'], artifact['question_id']):
                raise ValueError(f'Frozen case mismatch for {name}/{case}')
            gold = frozen_reference(artifact['prompt'], question, hypothesis, category, qid)
            fields = question, gold, category
            if canonical.setdefault(qid, fields) != fields:
                raise ValueError(f'Benchmark fields disagree for {name}/{case}')
            original = row.get('claude_label', row.get('neon_label'))
            if original not in ('yes', 'no'):
                raise ValueError(f'Missing original verdict on {name}/{case}')
            missing = not hypothesis and artifact['reader_infrastructure_failure']
            jobs.append(make_job(render, case, qid, fields, hypothesis, original, missing))
        runs[name] = jobs

    path = root / 'runs/gpt-6-luna'
    rows = read_rows(path / 'results.csv')
    for arm in LUNA:
        jobs = []
        for row in (r for r in rows if r['arm'] == arm):
            case = f"case-{int(row['case']):03}"
            qid = row['question_id']
            question, gold, category = canonical[qid]
            if row['question_type'] != category:
                raise ValueError(f'Luna category mismatch for {arm}/{case}')
            missing = bool(row['reader_error'])
            hypothesis = ''
            if not missing:
                prompt = (path / 'judges' / arm / case / 'prompt.txt').read_text()
                suffix = ('Does the model correctly identify the question as unanswerable?'
                          if '_abs' in qid else 'Is the model response correct?')
                hypothesis = prompt.split(ANSWER_MARKER, 1)[1].rsplit(
                    f'\n\n{suffix} Answer yes or no only.', 1)[0]
                if frozen_reference(prompt, question, hypothesis, category, qid) != gold:
                    raise ValueError(f'Luna reference mismatch for {arm}/{case}')
            original = 'yes' if row['correct'] == 'True' else 'no'
            jobs.append(make_job(render, case, qid, (question, gold, category),
                                 hypothesis, original, missing))
        runs[f'gpt-6-luna-{arm}'] = jobs

    for name, jobs in runs.items():
        if len(jobs) != 500 or {r['question_id'] for r in jobs} != canonical.keys():
            raise ValueError(f'Incorrect benchmark membership for {name}')
    return runs


def make_job(render, case, qid, fields, hypothesis, original, missing):
    question, gold, category = fields
    prompt = None if missing else render(category, question, gold, hypothesis,
                                         abstention='_abs' in qid)
    return {'case': case, 'question_id': qid, 'category': category,
            'original': original, 'prompt': prompt}


class Spend:
    def __init__(self):
        self.guard = threading.Lock()
        self.file = OUT / 'requests.jsonl'
        self.entries = {}
        if self.file.exists():
            for line in self.file.read_text().splitlines():
                record = json.loads(line)
                self.entries[record['request']] = record

    def record(self, request, usd_units, state):
        row = {'request': request, 'usd_units': usd_units, 'state': state}
        with self.file.open('a') as out:
            out.write(json.dumps(row) + '\n')
            out.flush()
        self.entries[request] = row

    def reserve(self, request, ceiling):
        with self.guard:
            if request in self.entries:
                raise RuntimeError(f'Previous charge needs reconciliation: {request}')
            if self.total() + ceiling > CAP:
                raise RuntimeError('The next reservation would exceed the $15 cap')
            self.record(request, ceiling, 'reserved')

    def settle(self, request, cost):
        with self.guard:
            if cost > self.entries[request]['usd_units']:
                raise RuntimeError('API charges exceeded reservation')
            self.record(request, cost, 'settled')

    def total(self):
        return sum(entry['usd_units'] for entry in self.entries.values())

    def next_attempt(self, key):
        with self.guard:
            for attempt in range(1, 13):
                request = f'{key}/{attempt}'
                entry = self.entries.get(request)
                if entry is None:
                    return request
                if entry['state'] != 'settled' or entry['usd_units']:
                    raise RuntimeError(f'Previous charge needs reconciliation: {request}')
        raise RuntimeError(f'No attempts remaining for {key}')


class Judge:
    def __init__(self, key, spend, requests_per_second):
        self.key = key
        self.spend = spend
        self.interval = 1 / requests_per_second
        self.next_start = 0
        self.pace = threading.Lock()

    def __call__(self, name, job):
        item = {k: v for k, v in job.items() if k != 'prompt'}
        prompt = job['prompt']
        if prompt is None:
            return dict(item, verdict='no', administrative_zero=True, usd_units=0)

        body = json.dumps({
            'model': MODEL, 'messages': [{'role': 'user', 'content': prompt}],
            'n': 1, 'temperature': 0, 'max_tokens': 10, 'service_tier': 'default',
        }).encode()
        http_request = urllib.request.Request('https://api.openai.com/v1/chat/completions',
            body, {'Authorization': 'Bearer ' + self.key, 'Content-Type': 'application/json'})
        # A text token encodes at least one UTF-8 byte. Allow 64 more for chat framing.
        ceiling = (len(prompt.encode()) + 64) * 5 + 10 * 20
        for attempt in range(6):
            with self.pace:
                time.sleep(max(0, self.next_start - time.monotonic()))
                self.next_start = time.monotonic() + self.interval
            request = self.spend.next_attempt(f"{name}/{job['case']}")
            self.spend.reserve(request, ceiling)
            try:
                with urllib.request.urlopen(http_request, timeout=40) as response:
                    completion = json.load(response)
            except urllib.error.HTTPError as error:
                code = error.code
                if code in (400, 401, 403, 404, 429):
                    self.spend.settle(request, 0)
                if code != 429:
                    raise RuntimeError(f'OpenAI HTTP {code} on {request}') from None
                try:
                    details = json.load(error).get('error', {})
                except ValueError:
                    details = {}
                if details.get('code') in ('insufficient_quota', 'billing_hard_limit_reached'):
                    raise RuntimeError(f"OpenAI {details['code']} on {request}") from None
                delay = min(30, max(2 ** attempt, float(error.headers.get('Retry-After', '0') or 0)))
                with self.pace:
                    self.next_start = max(self.next_start, time.monotonic() + delay)
                continue
            except (OSError, ValueError) as error:
                raise RuntimeError(f'{type(error).__name__} on {request}; budget reserved') from None

            usage = completion['usage']
            cached = (usage.get('prompt_tokens_details') or {}).get('cached_tokens') or 0
            cost = 5 * (usage['prompt_tokens'] - cached) + 2.5 * cached + 20 * usage['completion_tokens']
            self.spend.settle(request, cost)
            if completion['model'] != MODEL:
                raise RuntimeError(f'Unexpected judge model on {request}')
            raw = completion['choices'][0]['message']['content'].strip()
            return dict(item, verdict='yes' if 'yes' in raw.lower() else 'no',
                        administrative_zero=False, raw=raw, usage=usage,
                        model=MODEL, usd_units=cost,
                        prompt_sha256=hashlib.sha256(prompt.encode()).hexdigest())
        raise RuntimeError(f"Rate limit retry budget exhausted on {name}/{job['case']}")


def load_verdicts(name):
    path = OUT / f'{name}.jsonl'
    if not path.exists():
        return {}
    return {v['case']: v for v in (json.loads(line) for line in path.read_text().splitlines())}


def grade(name, jobs, judge, pool):
    seen = load_verdicts(name)
    pending = [job for job in jobs if job['case'] not in seen]
    # Persist each verdict as its request finishes. Limit queued work on error.
    def work(job):
        verdict = judge(name, job)
        with judge.spend.guard, (OUT / f'{name}.jsonl').open('a') as out:
            out.write(json.dumps(verdict, ensure_ascii=False) + '\n')
        return verdict

    for start in range(0, len(pending), 36):
        futures = [pool.submit(work, job) for job in pending[start:start + 36]]
        for future in futures:
            verdict = future.result()
            seen[verdict['case']] = verdict
    return [seen[job['case']] for job in jobs]


def summarize(verdicts):
    categories = defaultdict(Counter)
    agreement = Counter()
    for r in verdicts:
        categories[r['category']]['n'] += 1
        categories[r['category']]['correct'] += r['verdict'] == 'yes'
        agreement[(r['original'], r['verdict'])] += 1
    correct = sum(r['verdict'] == 'yes' for r in verdicts)
    return {
        'correct': correct, 'n': len(verdicts), 'percent': correct * 100 / len(verdicts),
        'by_category': {k: dict(c, percent=100 * c['correct'] / c['n']) for k, c in categories.items()},
        'both_yes': agreement['yes', 'yes'], 'both_no': agreement['no', 'no'],
        'yes_to_no': agreement['yes', 'no'], 'no_to_yes': agreement['no', 'yes'],
        'administrative_zeros': sum(r['administrative_zero'] for r in verdicts),
        'cost_usd': sum(r['usd_units'] for r in verdicts) / 2_000_000,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, required=True)
    parser.add_argument('--prepare-only', action='store_true')
    parser.add_argument('--requests-per-second', type=float, default=13)
    args = parser.parse_args()
    runs = inputs(args.repo)
    print('Verified frozen inputs:', ', '.join(f'{name} ({len(jobs)})'
          for name, jobs in runs.items()), flush=True)
    if args.prepare_only:
        return

    with (OUT / 'run.lock').open('a') as lock, ThreadPoolExecutor(max_workers=24) as pool:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        spend = Spend()
        api_key = os.environ.get('OPENAI_API_KEY')
        if not api_key:
            parser.error('Set OPENAI_API_KEY before grading')
        judge = Judge(api_key, spend, args.requests_per_second)
        pilot_name = RUNS[0]
        pilot_jobs = [runs[pilot_name][i] for i in range(0, 500, 50)]
        pilot = grade(pilot_name, pilot_jobs, judge, pool)
        units_per_byte = sum(v['usd_units'] for v in pilot) / sum(
            len(j['prompt'].encode()) for j in pilot_jobs)
        projection = {
            name: units_per_byte * sum(len(j['prompt'].encode()) for j in jobs if j['prompt'])
            for name, jobs in runs.items()
        }
        summary = {'model': MODEL, 'pilot': summarize(pilot),
                   'projected_cost_usd': {n: p / 2_000_000 for n, p in projection.items()},
                   'projected_all_runs_usd': sum(projection.values()) / 2_000_000,
                   'runs': {}, 'total_cost_usd': spend.total() / 2_000_000}
        save(OUT / 'summary.json', summary)
        print('Pilot:', summary['pilot']['cost_usd'], 'Projected all runs:',
              summary['projected_all_runs_usd'], flush=True)
        for name, jobs in runs.items():
            previous = load_verdicts(name)
            remaining_projection = units_per_byte * sum(
                len(j['prompt'].encode()) for j in jobs
                if j['prompt'] and j['case'] not in previous)
            if spend.total() + remaining_projection > CAP:
                print(f'Budget projection stops before {name}', flush=True)
                break
            summary['runs'][name] = summarize(grade(name, jobs, judge, pool))
            summary['total_cost_usd'] = spend.total() / 2_000_000
            save(OUT / 'summary.json', summary)
            print(name, summary['runs'][name]['correct'], summary['total_cost_usd'], flush=True)


if __name__ == '__main__':
    main()

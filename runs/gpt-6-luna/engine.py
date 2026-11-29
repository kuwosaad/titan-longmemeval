"""One-pass R5 reader and frozen-rubric judge workers."""
import argparse
import concurrent.futures
import hashlib
import json
import re
import subprocess
import sys
import threading
import time
from pathlib import Path

import settings
from harness.reader import parse_final
from harness.evaluate import hypothesis, renderer

ROOT = settings.ROOT
_local = threading.local()


def gate():
    data = settings.load(ROOT / 'PREFLIGHT.json')
    if data.get('passed') is not True or data.get('cases') != 500 or data.get('source_round') != 5:
        raise ValueError('R5 preflight has not passed')
    hashes = data.get('frozen_sha256')
    if not isinstance(hashes, dict) or not {'engine.py', 'settings.py', 'mcp_server.py', 'harness/reader.py', 'harness/evaluate.py'} <= hashes.keys():
        raise ValueError('Preflight lacks implementation hashes')
    for name, expected in hashes.items():
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT.resolve()) or settings.sha(path) != expected:
            raise ValueError(f'Frozen artifact mismatch: {name}')


def worker_gate():
    if not getattr(_local, 'checked', False):
        gate()
        _local.checked = True


def write_once(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x') as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write('\n')


def command(target, phase, case, arm):
    opaque = hashlib.sha256(f'{phase}:{arm}:{case}'.encode()).hexdigest()
    cwd = ROOT / 'sessions' / opaque
    cwd.mkdir(parents=True, exist_ok=True)
    if any(cwd.iterdir()):
        raise ValueError('Session directory must be empty')
    model, effort = (settings.MODEL, settings.EFFORT) if phase == 'readers' else (settings.JUDGE, settings.JUDGE_EFFORT)
    cmd = ['codex', 'exec', '--ignore-user-config', '--skip-git-repo-check', '--ephemeral',
           '-C', str(cwd), '-m', model, '-s', 'read-only', '--json',
           '-c', f'model_reasoning_effort="{effort}"', '-c', 'project_doc_max_bytes=0',
           '-c', 'features.shell_tool=false', '-c', 'features.apply_patch_freeform=false',
           '-c', 'features.multi_agent=false', '-c', 'features.apps=false',
           '-c', 'memories.use_memories=false', '-c', 'memories.generate_memories=false',
           '-c', 'web_search="disabled"',
           '-c', 'developer_instructions="Use only the supplied task evidence and case-bound MCP tools. Do not access files, external services, personal memory, other cases, or answer keys."',
           '-o', str(target / 'rawfinal.txt')]
    if phase == 'readers' and arm != 'baseline':
        args = [str(ROOT / 'mcp_server.py'), '--case', str(case), '--arm', arm]
        cmd += ['-c', 'mcp_servers.titan.command=' + json.dumps(sys.executable),
                '-c', 'mcp_servers.titan.args=' + json.dumps(args),
                '-c', 'mcp_servers.titan.startup_timeout_sec=60',
                '-c', 'mcp_servers.titan.tool_timeout_sec=120']
    return cmd + ['-'], model, effort


def execute(target, prompt, phase, case, arm):
    cmd, model, effort = command(target, phase, case, arm)
    write_once(target / 'attempt.json', {'command': cmd, 'model': model, 'effort': effort,
                                        'prompt_sha256': settings.sha(target / 'prompt.txt')})
    start = time.monotonic()
    code, error = None, None
    with (target / 'events.jsonl').open('x') as out, (target / 'stderr.txt').open('x') as err:
        try:
            code = subprocess.run(cmd, input=prompt, text=True, stdout=out, stderr=err,
                                  timeout=1200 if phase == 'readers' else 600).returncode
        except subprocess.TimeoutExpired:
            error = 'execution_timeout'
        except OSError as exc:
            error = f'local_execution_error: {type(exc).__name__}: {exc}'
    events = []
    for line in (target / 'events.jsonl').read_text().splitlines():
        try:
            events.append(json.loads(line))
        except ValueError:
            pass
    usage = {}
    for event in events:
        if event.get('type') == 'turn.completed':
            for key, value in event.get('usage', {}).items():
                if isinstance(value, (int, float)):
                    usage[key] = usage.get(key, 0) + value
    final = target / 'rawfinal.txt'
    if error is None and (code != 0 or not final.exists()):
        error = 'provider_or_transport_failure'
    started = any(e.get('type') == 'thread.started' for e in events)
    stderr = (target / 'stderr.txt').read_text(errors='replace')
    startup_failure = bool(error and not started and (not final.exists() or final.stat().st_size == 0))
    return {'exit_code': code, 'error': error, 'startup_failure': startup_failure,
            'thread_started': started, 'wall_seconds': time.monotonic() - start,
            'usage': usage, 'command': cmd, 'requested_model': model, 'requested_effort': effort,
            'prompt_sha256': settings.sha(target / 'prompt.txt'),
            'rawfinal_sha256': settings.sha(final) if final.exists() else None,
            'provider_errors': [e for e in events if e.get('type') in {'error', 'turn.failed'}],
            'startup_eperm': startup_failure and ('Operation not permitted' in stderr or 'EPERM' in stderr)}


def tool_count(target):
    log = target / 'tools.jsonl'
    if not log.exists():
        return 0
    return sum(1 for line in log.read_text().splitlines()
               if json.loads(line).get('args', {}).get('action') != 'instructions')


def reader(case, arm):
    target = settings.case_dir(arm, case)
    receipt = target / 'receipt.json'
    if receipt.exists():
        return settings.load(receipt)
    if (target / 'attempt.json').exists():
        raise RuntimeError(f'Unfinished preserved attempt: {target}')
    inp = settings.load(target / 'input.json')
    if settings.sha(target / 'prompt.txt') != inp['prompt_sha256']:
        raise ValueError(f'Prepared prompt mismatch: {target}')
    db_hash = None
    if arm != 'baseline':
        db_hash = settings.sha(target / 'home/out/memories/memory_store.db')
        if db_hash != inp['store_raw_sha256']:
            raise ValueError(f'Prepared store mismatch: {target}')
    result = execute(target, (target / 'prompt.txt').read_text(), 'readers', case, arm)
    result.update(case=case, arm=arm, initial_store_sha256=db_hash)
    result['tool_calls'] = tool_count(target)
    # Seal the original wrapper only after the subprocess has stopped.
    write_once(target / 'delivery-pending.json', {'rawfinal_sha256': result['rawfinal_sha256'], 'error': result['error']})
    if result['error'] is None:
        try:
            answer = parse_final((target / 'rawfinal.txt').read_text())
        except (ValueError, UnicodeError) as exc:
            result['error'] = 'invalid_reader_final'
            result['parse_error'] = f'{type(exc).__name__}: {exc}'
        else:
            write_once(target / 'answer.json', answer)
            if arm != 'baseline' and answer.get('tool_failure_status') and result['tool_calls'] == 0:
                result['error'] = 'tools_unavailable'
    write_once(receipt, result)
    return result


def judge(case, arm):
    target = ROOT / 'judges' / arm / f'case-{case:03}'
    target.mkdir(parents=True, exist_ok=True)
    receipt = target / 'receipt.json'
    if receipt.exists():
        return settings.load(receipt)
    if (target / 'attempt.json').exists():
        raise RuntimeError(f'Unfinished preserved attempt: {target}')
    reader_dir = settings.case_dir(arm, case)
    rr = settings.load(reader_dir / 'receipt.json')
    if rr.get('error'):
        result = {'case': case, 'arm': arm, 'error': 'reader_' + rr['error'],
                  'raw_label': None, 'effective_correct': False, 'startup_failure': False}
        write_once(receipt, result)
        return result
    scorer = settings.load(settings.ORIGINAL / 'private/scorer.json')
    gold = scorer[case]
    if gold['caseid'] != f'case-{case:03}':
        raise ValueError('Scorer case ID mismatch')
    question = settings.load(ROOT / 'inputs' / f'case-{case:03}' / 'question.json')['question']
    answer = settings.load(reader_dir / 'answer.json')
    prompt = renderer(settings.ORIGINAL)(gold['question_type'], question, gold['answer'], hypothesis(answer),
                                          abstention='_abs' in gold['question_id'])
    with (target / 'prompt.txt').open('x') as f:
        f.write(prompt)
    result = execute(target, prompt, 'judges', case, arm)
    result.update(case=case, arm=arm, raw_label=None, effective_correct=False)
    if result['error'] is None:
        text = (target / 'rawfinal.txt').read_text().strip().casefold()
        match = re.fullmatch(r'(yes|no)[.!]?', text)
        if match:
            result['raw_label'] = match.group(1)
            result['effective_correct'] = result['raw_label'] == 'yes'
        else:
            result['error'] = 'invalid_judge_final'
    write_once(receipt, result)
    return result


def work(phase, task):
    worker_gate()
    result = (reader if phase == 'readers' else judge)(*task)
    print(json.dumps({'phase': phase, 'case': task[0], 'arm': task[1],
                      'error': result.get('error')}), flush=True)
    return result


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--phase', required=True, choices=('readers', 'judges'))
    p.add_argument('--start', required=True, type=int)
    p.add_argument('--end', required=True, type=int)
    p.add_argument('--workers', type=int, default=5)
    a = p.parse_args()
    if not (0 <= a.start < a.end <= 500 and a.workers > 0):
        p.error('Invalid range or worker count')
    gate()
    tasks = iter((n, arm) for n in range(a.start, a.end) for arm in settings.ARMS)
    results, exceptions, stopped = [], [], False
    with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:
        pending = {}
        def submit():
            task = next(tasks, None)
            if task is not None:
                pending[pool.submit(work, a.phase, task)] = task
        for _ in range(a.workers):
            submit()
        while pending:
            done, _ = concurrent.futures.wait(pending, return_when=concurrent.futures.FIRST_COMPLETED)
            for future in done:
                task = pending.pop(future)
                try:
                    result = future.result()
                    results.append(result)
                    if result.get('startup_failure'):
                        stopped = True
                except Exception as exc:
                    exceptions.append({'case': task[0], 'arm': task[1], 'error': f'{type(exc).__name__}: {exc}'})
                    stopped = True
            if not stopped:
                for _ in done:
                    submit()
    summary = {'phase': a.phase, 'start': a.start, 'end': a.end,
               'expected': (a.end-a.start)*len(settings.ARMS), 'accounted': len(results),
               'errors': [{'case': r['case'], 'arm': r['arm'], 'error': r['error']} for r in results if r.get('error')],
               'exceptions': exceptions, 'stopped_dispatch': stopped}
    path = ROOT / f'worker-{a.phase}-{a.start:03}-{a.end:03}.json'
    suffix = 1
    while True:
        try:
            write_once(path, summary)
            break
        except FileExistsError:
            path = ROOT / f'worker-{a.phase}-{a.start:03}-{a.end:03}-{suffix:03}.json'
            suffix += 1
    print(json.dumps(summary), flush=True)
    if summary['errors'] or exceptions or stopped:
        sys.exit(1)


if __name__ == '__main__':
    main()

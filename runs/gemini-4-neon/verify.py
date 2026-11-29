import json
import sqlite3
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from harness import evaluate_next as evaluation
from harness.audit_stores import logical_hash, sha
from harness.reader import parse_final
from grade import EFFORT, JUDGE, parse
from settings import ROOT, SOURCE


def load(path):
    return json.loads(path.read_text())


def read_log(path):
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def verify_case(row):
    cid = row['caseid']
    target = ROOT / 'run' / cid
    baseline = SOURCE / 'run' / cid
    database = Path('home/out/memories/memory_store.db')
    if sha(baseline / database) != row['copied_raw_sha256']:
        raise ValueError(f'Frozen original raw store changed: {cid}')
    case_db = target / database
    if case_db.with_name(case_db.name + '-wal').exists():
        raise ValueError(f'Unread WAL in candidate store: {cid}')
    with sqlite3.connect(case_db.as_uri() + '?mode=ro&immutable=1', uri=True) as con:
        if logical_hash(con) != row['logical_sha256']:
            raise ValueError(f'Candidate logical store changed: {cid}')
    if sha(target / 'question.json') != row['question_sha256']:
        raise ValueError(f'Candidate question changed: {cid}')
    receipt = load(target / 'delivery-provenance.json')
    events = read_log(target / 'events.jsonl')
    if receipt['caseid'] != cid or receipt['retryable']:
        raise ValueError(f'Unfinished candidate: {cid}')
    if any(e.get('modelVersion') != 'gemini-4-neon' for e in events):
        raise ValueError(f'Unexpected provider model: {cid}')
    if len(events) != receipt['turns']:
        raise ValueError(f'Provider event count changed: {cid}')
    if receipt['thinking_level'] != 'HIGH':
        raise ValueError(f'Unexpected reader settings: {cid}')
    logs = read_log(target / 'tools.jsonl')
    for log in logs:
        args = log['args']
        if args['case'] != int(cid.split('-')[1]) or Path(args['root']).resolve() != ROOT:
            raise ValueError(f'Unbound tool call: {cid}')
    act = Counter(r['args']['action'] for r in logs if r['args']['action'] != 'instructions')
    if act.keys() - {'search', 'scene', 'recent'}:
        raise ValueError(f'Unexpected tool: {cid}')
    if receipt['error'] is None:
        if not events or events[-1]['candidates'][0].get('finishReason') != 'STOP':
            raise ValueError(f'Missing terminal model response: {cid}')
        parts = events[-1]['candidates'][0]['content']['parts']
        raw = ''.join(part.get('text', '') for part in parts if not part.get('thought'))
        if (target / 'rawfinal.txt').read_text() != raw or parse_final(raw) != load(target / 'answer.json'):
            raise ValueError(f'Raw provider final mismatch: {cid}')
    return {'caseid': cid, 'error': receipt['error'], 'model_requests': len(events), 'tool_calls': act,
            'recorded_provider_errors': len(read_log(target / 'provider-errors.jsonl')),
            'resumed_attempts': len(list(target.glob('transport-attempt-*.json')))}


def main():
    report = load(ROOT / 'preflight.json')
    manifest = load(SOURCE / 'code-manifest.json')
    if len(manifest) != 459 or sha(SOURCE / 'code-manifest.json') != report['code_manifest_sha256']:
        raise ValueError('Wrong Round 5 code manifest')
    for name, expected in manifest.items():
        if sha(ROOT / 'code' / name) != expected:
            raise ValueError(f'Round 5 code changed: {name}')
    if sha(ROOT / 'run/frozen/SKILL.md') != report['skill_sha256']:
        raise ValueError('Reader skill changed')
    if sha(ROOT / 'harness/newtool.py') != report['wrapper_sha256']:
        raise ValueError('Titan wrapper changed')
    with ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(verify_case, report['stores']))
    output = ROOT / 'run/evaluation'
    validated_batches = {}
    for kind in ('rubric', 'source'):
        for stage in ('input', 'label'):
            evaluation.verify_freeze(output, f'{kind}-{stage}-freeze.json')
        labels = load(output / f'{kind}-labels.json')['cases']
        if [r['caseid'] for r in labels] != [r['caseid'] for r in results]:
            raise ValueError(f'{kind} labels are incomplete or out of order')
        judged = list((output / f'{kind}-outputs').glob('batch-*.json'))
        for accepted in judged:
            batch = accepted.stem
            target = output / f'{kind}-attempts' / batch
            attempt = sorted(target.glob('attempt-*'))[-1]
            receipt = load(attempt / 'receipt.json')
            if receipt['error'] or receipt['model'] != JUDGE or receipt['effort'] != EFFORT:
                raise ValueError(f'Invalid judge delivery: {kind} {batch}')
            final = attempt / 'rawfinal.txt'
            inputs = load(output / f'{kind}-inputs' / accepted.name)
            if sha(final) != receipt['raw_sha256'] or parse(final.read_text(), inputs, kind) != load(accepted):
                raise ValueError(f'Judge final mismatch: {kind} {batch}')
            events = read_log(attempt / 'events.jsonl')
            if not any(e.get('type') == 'turn.completed' for e in events):
                raise ValueError(f'Missing judge completion: {kind} {batch}')
        validated_batches[kind] = len(judged)
    result = {'cases': len(results), 'valid_model_finals': sum(r['error'] is None for r in results),
              'code_files_verified': len(manifest), 'logical_stores_verified': len(results),
              'model_requests': sum(r['model_requests'] for r in results),
              'recorded_provider_errors': sum(r['recorded_provider_errors'] for r in results),
              'tools': dict(sum((r['tool_calls'] for r in results), Counter())),
              'resumed_cases': sum(bool(r['resumed_attempts']) for r in results),
              'reader_errors': [r for r in results if r['error']]}
    (ROOT / 'verification.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()

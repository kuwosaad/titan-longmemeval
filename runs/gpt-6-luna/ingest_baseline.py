"""Ingest baseline JSON responses using the baseline prompt's citation contract.

Run only after all reader jobs in the requested range have finished. This does not change Titan parsing.
"""
import argparse
import fcntl
import json
import os
import tempfile
from pathlib import Path

import settings


def parse_baseline(raw):
    text = raw.strip()
    if text.startswith('```json\n') and text.endswith('\n```'):
        text = text[8:-4]
    elif text.startswith('```\n') and text.endswith('\n```'):
        text = text[4:-4]
    value = json.loads(text)
    required = {'answer', 'citations', 'uncertainty', 'tool_failure_status'}
    if not isinstance(value, dict) or not required <= value.keys():
        raise ValueError('Final must contain the four requested fields')
    if not isinstance(value['citations'], list):
        raise ValueError('Citations must be a list')
    return value


def write_once(path, value):
    with path.open('x') as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write('\n')


def replace_json(path, value):
    fd, temporary = tempfile.mkstemp(prefix='.' + path.name + '-', dir=path.parent)
    try:
        with os.fdopen(fd, 'w') as f:
            json.dump(value, f, ensure_ascii=False, indent=2)
            f.write('\n')
            f.flush()
            os.fsync(f.fileno())
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def ingest(start, end):
    # Completed receipts for the range prove its reader jobs are no longer in flight.
    missing = [(arm, n) for arm in settings.ARMS for n in range(start, end)
               if not (settings.case_dir(arm, n) / 'receipt.json').is_file()]
    if missing:
        raise RuntimeError(f'Readers in range are not all accounted for: {len(missing)} receipts missing')
    audit_path = settings.ROOT / f'baseline-ingestion-{start:03}-{end:03}.json'
    lock_path = settings.ROOT / f'baseline-ingestion-{start:03}-{end:03}.lock'
    converted, rejected = 0, []
    with lock_path.open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        audit = settings.load(audit_path) if audit_path.exists() else {'entries': []}
        seen = {entry['case'] for entry in audit['entries']}
        for n in range(start, end):
            target = settings.case_dir('baseline', n)
            receipt_path = target / 'receipt.json'
            receipt = settings.load(receipt_path)
            if receipt.get('error') != 'invalid_reader_final':
                continue
            raw_path = target / 'rawfinal.txt'
            try:
                raw = raw_path.read_text()
                answer = parse_baseline(raw)
            except (OSError, UnicodeError, ValueError) as exc:
                rejected.append({'case': n, 'reason': f'{type(exc).__name__}: {exc}'})
                continue
            raw_hash = settings.sha(raw_path)
            if receipt.get('rawfinal_sha256') != raw_hash:
                raise ValueError(f'Raw final hash mismatch: case {n}')
            original = target / 'receipt.original-r5-format.json'
            if original.exists():
                if original.read_bytes() != receipt_path.read_bytes():
                    raise ValueError(f'Original receipt differs: case {n}')
            else:
                with original.open('xb') as f:
                    f.write(receipt_path.read_bytes())
            answer_path = target / 'answer.json'
            if answer_path.exists():
                if settings.load(answer_path) != answer:
                    raise ValueError(f'Existing answer differs: case {n}')
            else:
                write_once(answer_path, answer)
            entry = {'case': n, 'rawfinal_sha256': raw_hash, 'original_error': receipt['error'],
                     'reason': 'Baseline prompt requires a citations array, without requiring Titan scene citation objects.'}
            if n in seen:
                if next(x for x in audit['entries'] if x['case'] == n) != entry:
                    raise ValueError(f'Audit entry differs: case {n}')
            else:
                audit['entries'].append(entry)
                seen.add(n)
                audit['count'] = len(audit['entries'])
                replace_json(audit_path, audit)
            receipt['error'] = None
            receipt['baseline_format_note'] = entry['reason']
            replace_json(receipt_path, receipt)
            converted += 1
    return {'start': start, 'end': end, 'converted': converted, 'rejected': rejected}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--start', type=int, default=0)
    parser.add_argument('--end', type=int, default=500)
    args = parser.parse_args()
    if not 0 <= args.start < args.end <= 500:
        parser.error('Invalid case range')
    print(json.dumps(ingest(args.start, args.end), ensure_ascii=False))


if __name__ == '__main__':
    main()

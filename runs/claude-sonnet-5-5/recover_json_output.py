"""Uniform post-run delivery normalization (no model or Titan calls):
(1) cases zeroed because the reader used Claude Code's built-in json_output formatting tool;
(2) finals with prose around one fenced ```json block -> parse that block (format_recovered).
Strict sensitivity counts every recovered case as zero. Reads only the saved original trace; makes no model or Titan calls."""
import json
import re

from harness.reader import parse_final
from settings import ROOT

ALLOWED = {'mcp__titan__search', 'mcp__titan__scene', 'mcp__titan__recent', 'json_output', 'json'}  # 'json' only ever returned 'No such tool' (case-459)
fixed = []
for receipt_path in sorted((ROOT / 'run').glob('case-*/delivery-provenance.json')):
    receipt = json.loads(receipt_path.read_text())
    err = str(receipt.get('error') or '')
    target = receipt_path.parent
    if err.startswith('JSONDecodeError') or (err.startswith('ValueError') and receipt.get('recovered_from_trace')):
        raw = (target / 'rawfinal.txt').read_text()
        blocks = re.findall(r'```(?:json)?\n(.*?)\n```', raw, re.S)
        try:
            if len(blocks) != 1:
                raise ValueError(f'{len(blocks)} fenced blocks')
            parsed = parse_final(blocks[0])
        except ValueError as exc:
            print(receipt['caseid'], 'format not recoverable:', exc)
            continue
        (target / 'answer.json').write_text(json.dumps(parsed, ensure_ascii=False, indent=2) + '\n')
        receipt.update(original_error=receipt.get('original_error') or err, error=None, format_recovered=True)
        receipt_path.write_text(json.dumps(receipt, indent=2) + '\n')
        fixed.append(receipt['caseid'] + ':format')
        continue
    if not err.startswith('RuntimeError: Unexpected tools used'):
        continue
    target = receipt_path.parent
    rows = [json.loads(l) for l in (target / 'events.jsonl').read_text().splitlines() if l.startswith('{')]
    names = {b.get('name') for r in rows if r.get('type') == 'assistant'
             for b in r['message'].get('content', []) if b.get('type') == 'tool_use'}
    extra = names - ALLOWED
    if extra:
        ids = {b['id']: b['name'] for r in rows if r.get('type') == 'assistant'
               for b in r['message'].get('content', []) if b.get('type') == 'tool_use' and b.get('name') in extra}
        res = {b.get('tool_use_id'): str(b.get('content')) for r in rows if r.get('type') == 'user'
               for b in (r['message'].get('content') or []) if isinstance(b, dict) and b.get('type') == 'tool_result'}
        if not ids or not all('No such tool available' in res.get(i, '') for i in ids):
            print(receipt['caseid'], 'still has disallowed tools', extra)
            continue
    final = next(r for r in reversed(rows) if r.get('type') == 'result')
    if final.get('is_error') or final.get('subtype') != 'success':
        print(receipt['caseid'], 'original result was not a success; left as is')
        continue
    raw = final.get('result') or ''
    try:
        parsed = parse_final(raw)
    except ValueError as exc:
        receipt.update(original_error=receipt['error'], error=f'ValueError: {exc}', recovered_from_trace=True)
        receipt_path.write_text(json.dumps(receipt, indent=2) + '\n')
        print(receipt['caseid'], 'final unparseable; stays an administrative zero')
        continue
    (target / 'rawfinal.txt').write_text(raw)
    (target / 'answer.json').write_text(json.dumps(parsed, ensure_ascii=False, indent=2) + '\n')
    receipt.update(original_error=receipt['error'], error=None, recovered_from_trace=True,
                   turns=final.get('num_turns', 0), usage=final.get('usage', {}),
                   cost_usd=final.get('total_cost_usd'), subtype=final.get('subtype'))
    receipt_path.write_text(json.dumps(receipt, indent=2) + '\n')
    fixed.append(receipt['caseid'])
print(f'Recovered {len(fixed)} cases from saved traces: {fixed}')

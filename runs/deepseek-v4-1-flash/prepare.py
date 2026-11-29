import json
import shutil
import sqlite3
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from harness.audit_stores import logical_hash, sha
from settings import ROOT, SOURCE


def verify(path, expected):
    actual = sha(path)
    if actual != expected:
        raise ValueError(f'Hash mismatch for {path}: {actual}')


def prepare_case(row, preflight):
    case = row['caseid']
    old = SOURCE / 'run' / case
    new = ROOT / 'run' / case
    db_path = Path('home/out/memories/memory_store.db')
    new_db = new / db_path
    new_db.parent.mkdir(parents=True, exist_ok=True)
    source_db = old / db_path
    if source_db.with_name(source_db.name + '-wal').exists():
        raise ValueError(f'Unexpected WAL beside frozen store: {source_db}')
    with sqlite3.connect(source_db.as_uri() + '?mode=ro&immutable=1', uri=True) as connection:
        if logical_hash(connection) != row['logical_sha256']:
            raise ValueError(f'Frozen logical store mismatch for {case}')
    raw_sha = sha(source_db)
    if not new_db.exists():
        subprocess.run(['/bin/cp', '-c', str(old / db_path), str(new_db)], check=True)
    verify(new_db, raw_sha)
    for name in ('prompt.txt', 'question.json'):
        verify(old / name, preflight[f'run/{case}/{name}'])
        if not (new / name).exists():
            shutil.copyfile(old / name, new / name)
        verify(new / name, preflight[f'run/{case}/{name}'])
    verify(old / 'histories.json', row['histories_sha256'])
    (new / 'dispatch-claim.json').write_text(json.dumps({'caseid': case, 'model': 'deepseek-v4.1-flash', 'effort': 'provider-default'}))
    return dict(row, copied_raw_sha256=raw_sha)


def main():
    expected_manifest = '35ff2eb9cc81a13e6bc7a2bbac186c59d1bf2ad1621cd9046aca32261113ec37'
    verify(SOURCE / 'code-manifest.json', expected_manifest)
    manifest = json.loads((SOURCE / 'code-manifest.json').read_text())
    for name, digest in manifest.items():
        verify(ROOT / 'code' / name, digest)
    gate = json.loads((SOURCE / 'RUN-PREFLIGHT.json').read_text())
    if not gate['passed'] or gate['cases'] != 500:
        raise ValueError('Round 5 original preflight failed')
    preflight = gate['frozen_sha256']
    verify(ROOT / 'harness/newtool.py', preflight['harness/newtool.py'])
    (ROOT / 'run/frozen').mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE / 'run/frozen/SKILL.md', ROOT / 'run/frozen/SKILL.md')
    verify(ROOT / 'run/frozen/SKILL.md', preflight['run/frozen/SKILL.md'])
    preparation = json.loads((SOURCE / 'preparation.json').read_text())['cases']
    if [row['caseid'] for row in preparation] != [f'case-{n:03}' for n in range(500)]:
        raise ValueError('Round 5 case membership mismatch')
    with ThreadPoolExecutor(max_workers=5) as pool:
        stores = list(pool.map(lambda row: prepare_case(row, preflight), preparation))
    labels = json.loads((SOURCE / 'run/evaluation/rubric-labels.json').read_text())['cases']
    if [r['caseid'] for r in labels] != [r['caseid'] for r in stores] or sum(r['label'] == 'yes' for r in labels) != 477:
        raise ValueError('Round 5 labels do not match published total')
    result = {'source': str(SOURCE), 'code_files_verified': len(manifest), 'code_manifest_sha256': expected_manifest,
              'wrapper_sha256': preflight['harness/newtool.py'], 'skill_sha256': preflight['run/frozen/SKILL.md'],
              'original_rubric_cases': len(labels), 'original_rubric_correct': 477, 'stores': stores}
    (ROOT / 'preflight.json').write_text(json.dumps(result, indent=2) + '\n')
    print('Verified and copied 500 case stores. Verified frozen prompts, wrapper, skill and 459 code files.')


if __name__ == '__main__':
    main()

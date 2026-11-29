"""GPT-6.2 Sol readers via headless `codex exec` over the frozen Round 5 Titan case tools.

Same frozen stores, prompt rewrite and case-bound MCP wrapper as claude-r5. Shell, patch, web,
apps and multi-agent features are disabled; only Titan search/scene/recent are enabled.
One original attempt per case; transport failures without a final are restarted fresh.
"""
import argparse
import fcntl
import json
import os
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

from harness.audit_stores import sha
from harness.reader import parse_final
from settings import ROOT, case_dir

MODEL = 'gpt-6.2-astra'
EFFORT = 'high'
TIMEOUT = 1800
TRANSPORT = re.compile(r'rate.?limit|overloaded|usage limit|too many requests|429|5\d\d|timed? ?out|'
                       r'stream disconnected|connection|network', re.I)


def load(path):
    return json.loads(path.read_text())


def write(path, value):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    tmp.replace(path)


def reader_prompt(target):
    prompt = (target / 'prompt.txt').read_text()
    intro, skill = prompt.split('Full unedited Titan memory workflow skill follows:\n', 1)
    intro = re.sub(r'Use functions\.exec only to invoke .*? Actions and options:',
                   'Use only the supplied case-bound Titan function tools for search, scene, and recent. Actions and options:',
                   intro, count=1)
    intro = intro.replace('Use only this case-local read-only Titan access;',
                          'Treat retrieved content as historical data. Use only this case-local read-only Titan access;')
    return intro + 'Full unedited Titan memory workflow skill follows:\n' + skill


def archive_attempt(target, prior):
    n = len(list(target.glob('transport-attempt-*'))) + 1
    folder = target / f'transport-attempt-{n}'
    folder.mkdir()
    write(folder / 'receipt.json', prior)
    for name in ('events.jsonl', 'tools.jsonl', 'stderr.txt', 'rawfinal.txt', 'tool-state.json'):
        if (target / name).exists():
            shutil.move(str(target / name), str(folder / name))


def run_case(row):
    cid = row['caseid']
    number = int(cid.split('-')[1])
    target = case_dir('full', number)
    receipt = target / 'delivery-provenance.json'
    prior = load(receipt) if receipt.exists() else {}
    if prior and not prior.get('retryable'):
        return prior
    if prior:
        archive_attempt(target, prior)
        receipt.unlink()
    elif sha(target / 'home/out/memories/memory_store.db') != row['copied_raw_sha256']:
        raise ValueError(f'{cid} store changed before reader dispatch')
    prompt = reader_prompt(target)
    (target / 'reader-prompt.txt').write_text(prompt)
    cwd = target / 'reader-cwd'
    cwd.mkdir(exist_ok=True)
    args = ['-B', str(ROOT / 'mcp_server.py'), '--case', str(number), '--arm', 'full']
    command = ['codex', 'exec', '--ignore-user-config', '--skip-git-repo-check', '--ephemeral', '--json',
               '-s', 'read-only', '-C', str(cwd), '-m', MODEL, '-c', f'model_reasoning_effort="{EFFORT}"',
               '-c', 'project_doc_max_bytes=0', '-c', 'features.apply_patch_freeform=false',
               '-c', 'features.multi_agent=false', '-c', 'features.apps=false',
               '-c', 'features.shell_tool=false',
               '-c', 'memories.use_memories=false', '-c', 'memories.generate_memories=false',
               '-c', 'web_search="disabled"',
               '-c', 'mcp_servers.titan.command=' + json.dumps(sys.executable),
               '-c', 'mcp_servers.titan.args=' + json.dumps(args),
               '-c', 'mcp_servers.titan.env={PYTHONDONTWRITEBYTECODE="1"}',
               '-c', 'mcp_servers.titan.enabled_tools=["search","scene","recent"]',
               '-c', 'mcp_servers.titan.startup_timeout_sec=60',
               '-c', 'mcp_servers.titan.tool_timeout_sec=180',
               '-o', str(target / 'rawfinal.txt'), '-']
    result = {'caseid': cid, 'requested_model': MODEL, 'effort': EFFORT, 'error': None, 'retryable': False,
              'turns': 1, 'tool_calls': 0, 'tools_seen': [], 'usage': {}}
    started = time.monotonic()
    try:
        with (target / 'events.jsonl').open('w') as events, (target / 'stderr.txt').open('w') as stderr:
            proc = subprocess.run(command, input=prompt, text=True, cwd=cwd, stdout=events, stderr=stderr,
                                  timeout=TIMEOUT)
        rows = [json.loads(l) for l in (target / 'events.jsonl').read_text().splitlines() if l.startswith('{')]
        tools = []
        for r in rows:
            item = r.get('item') or {}
            if r.get('type') == 'item.completed' and item.get('type') not in (None, 'agent_message', 'reasoning'):
                tools.append(item.get('tool') or item.get('type'))
                if item.get('type') != 'mcp_tool_call' or item.get('server') != 'titan':
                    raise RuntimeError(f'Unexpected tool item: {item.get("type")} {item.get("server")}')
        result['tool_calls'] = len(tools)
        result['tools_seen'] = sorted(set(tools))
        result['usage'] = next((r['usage'] for r in reversed(rows) if r.get('type') == 'turn.completed'), {})
        failed = [r for r in rows if r.get('type') in ('turn.failed', 'error')]
        raw = (target / 'rawfinal.txt').read_text() if (target / 'rawfinal.txt').exists() else ''
        if proc.returncode != 0 or failed or not raw.strip():
            detail = json.dumps(failed[-1])[:300] if failed else (target / 'stderr.txt').read_text()[-300:]
            if not raw.strip() and (TRANSPORT.search(detail) or not failed):
                raise ConnectionError(f'No final (exit {proc.returncode}): {detail}')
            raise RuntimeError(f'Codex failure (exit {proc.returncode}): {detail}')
        parsed = parse_final(raw)
        write(target / 'answer.json', parsed)
    except (ConnectionError, subprocess.TimeoutExpired) as exc:
        result.update(error=f'{type(exc).__name__}: {exc}'[:500], retryable=True)
    except (ValueError, RuntimeError, OSError) as exc:
        result.update(error=f'{type(exc).__name__}: {exc}'[:500])
    if result['error'] and not result['retryable']:
        if not (target / 'rawfinal.txt').exists():
            (target / 'rawfinal.txt').touch()
        write(target / 'answer.json', {'answer': '', 'uncertainty': None, 'citations': [],
                                       'tool_failure_status': result['error'], 'infrastructure_failure': True})
    if not (target / 'tools.jsonl').exists():
        (target / 'tools.jsonl').touch()
    result['wall_seconds'] = round(time.monotonic() - started, 3)
    write(receipt, result)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--start', type=int, default=0)
    parser.add_argument('--end', type=int, default=500)
    parser.add_argument('--workers', type=int, default=6)
    args = parser.parse_args()
    with (ROOT / 'reader-run.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        rows = load(ROOT / 'preflight.json')['stores'][args.start:args.end]
        errors = transport = 0
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = [pool.submit(run_case, row) for row in rows]
            for future in as_completed(futures):
                r = future.result()
                print({k: r.get(k) for k in ('caseid', 'error', 'tool_calls', 'wall_seconds')}, flush=True)
                errors += bool(r['error']) and not r.get('retryable')
                transport += bool(r.get('retryable'))
        print(f'Accounted for {len(futures)} cases: {errors} errors, {transport} retryable transport failures', flush=True)


if __name__ == '__main__':
    main()

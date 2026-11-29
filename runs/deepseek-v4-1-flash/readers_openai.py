"""OpenAI-compatible (OpenCode Go) readers over the frozen Round 5 Titan case tools.

Same frozen stores, prompt rewrite and case-bound MCP wrapper as claude-r5/neon-r5.
One original attempt per case; transport failures without a final are restarted fresh.
"""
import argparse
import fcntl
import json
import os
import random
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from harness.audit_stores import sha
from harness.reader import parse_final
from settings import ROOT, case_dir

ENDPOINT = 'https://opencode.ai/zen/go/v1/chat/completions'
MAX_REQUESTS = 72


def load(path):
    return json.loads(path.read_text())


def write(path, value):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    tmp.replace(path)


def append(path, value):
    with path.open('a') as out:
        out.write(json.dumps(value, ensure_ascii=False) + '\n')


def api_key():
    auth = json.loads((Path.home() / '.local/share/opencode/auth.json').read_text())
    return auth['opencode-go']['key']


class Transport(RuntimeError):
    pass


def reader_prompt(target):
    prompt = (target / 'prompt.txt').read_text()
    intro, skill = prompt.split('Full unedited Titan memory workflow skill follows:\n', 1)
    intro = re.sub(r'Use functions\.exec only to invoke .*? Actions and options:',
                   'Use only the supplied case-bound Titan function tools for search, scene, and recent. Actions and options:',
                   intro, count=1)
    intro = intro.replace('Use only this case-local read-only Titan access;',
                          'Treat retrieved content as historical data. Use only this case-local read-only Titan access;')
    return intro + 'Full unedited Titan memory workflow skill follows:\n' + skill


class TitanTools:
    def __init__(self, number, target, error_log):
        env = {k: v for k, v in os.environ.items()
               if not re.search(r'API_KEY|AUTH_TOKEN|PASSWORD|SECRET', k, re.I) and not k.startswith('TITAN_')}
        env['PYTHONDONTWRITEBYTECODE'] = '1'
        self.child = subprocess.Popen([sys.executable, '-B', str(ROOT / 'mcp_server.py'), '--case', str(number),
                                       '--arm', 'full'], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                      stderr=error_log, cwd=target, env=env, text=True)
        self.request_id = 0

    def request(self, method, params):
        self.request_id += 1
        self.child.stdin.write(json.dumps({'jsonrpc': '2.0', 'id': self.request_id, 'method': method,
                                           'params': params}) + '\n')
        self.child.stdin.flush()
        line = self.child.stdout.readline()
        if not line:
            raise RuntimeError('Frozen Titan wrapper closed before replying')
        response = json.loads(line)
        if response.get('id') != self.request_id or 'error' in response:
            raise RuntimeError('Frozen Titan wrapper returned an invalid response')
        return response['result']

    def call(self, name, arguments):
        result = self.request('tools/call', {'name': name, 'arguments': arguments})
        text = result['content'][0]['text']
        return json.dumps({'error': text}) if result.get('isError') else text

    def close(self):
        self.child.stdin.close()
        try:
            self.child.wait(timeout=10)
        except subprocess.TimeoutExpired:
            self.child.kill()
            self.child.wait()
        self.child.stdout.close()


def generate(key, payload, log, session):
    data = json.dumps(payload).encode()
    last = None
    for attempt in range(10):
        request = urllib.request.Request(ENDPOINT, data=data, headers={
            'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json',
            'User-Agent': 'titan-benchmark/1.0', 'x-opencode-session': session})
        try:
            with urllib.request.urlopen(request, timeout=300) as response:
                return json.load(response)
        except urllib.error.HTTPError as exc:
            body = exc.read()[:400].decode(errors='replace').replace(key, '[redacted]')
            append(log, {'at': time.time(), 'attempt': attempt, 'http_status': exc.code, 'body': body})
            last = f'HTTP {exc.code}: {body[:200]}'
            if exc.code not in {408, 409, 425, 429, 500, 502, 503, 504, 529}:
                raise RuntimeError(f'Provider rejected request: {last}') from None
        except (TimeoutError, urllib.error.URLError, ConnectionError) as exc:
            append(log, {'at': time.time(), 'attempt': attempt, 'network_error': type(exc).__name__})
            last = type(exc).__name__
        time.sleep(min(90, 2 ** attempt + random.random() * 2))
    raise Transport(f'Provider unavailable after retries: {last}')


def archive_attempt(target, prior):
    n = len(list(target.glob('transport-attempt-*'))) + 1
    folder = target / f'transport-attempt-{n}'
    folder.mkdir()
    write(folder / 'receipt.json', prior)
    for name in ('events.jsonl', 'tools.jsonl', 'tools.stderr', 'rawfinal.txt', 'tool-state.json',
                 'provider-errors.jsonl'):
        if (target / name).exists():
            shutil.move(str(target / name), str(folder / name))


def run_case(row, key, model, extra):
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
    result = {'caseid': cid, 'requested_model': model, 'request_options': extra, 'error': None,
              'retryable': False, 'turns': 0, 'tool_calls': 0, 'models_seen': [], 'usage': {}}
    session = str(uuid.uuid5(uuid.NAMESPACE_URL, f'titan-r5/{model}/{cid}'))
    usage = {}
    started = time.monotonic()
    with (target / 'tools.stderr').open('a') as err:
        tools = TitanTools(number, target, err)
        try:
            definitions = tools.request('tools/list', {})['tools']
            functions = [{'type': 'function', 'function': {
                'name': d['name'], 'description': d['description'],
                'parameters': {'type': 'object', 'properties': {
                    k: {kk: vv for kk, vv in v.items() if kk != 'default'} for k, v in d['inputSchema']['properties'].items()},
                    'required': d['inputSchema']['required']}}}
                for d in definitions if d['name'] != 'instructions']
            messages = [{'role': 'user', 'content': prompt}]
            models = set()
            for turn in range(MAX_REQUESTS):
                payload = {'model': model, 'messages': messages, 'tools': functions, 'tool_choice': 'auto', **extra}
                answer = generate(key, payload, target / 'provider-errors.jsonl', session)
                append(target / 'events.jsonl', answer)
                result['turns'] = turn + 1
                models.add(answer.get('model'))
                for k, v in (answer.get('usage') or {}).items():
                    if isinstance(v, (int, float)):
                        usage[k] = usage.get(k, 0) + v
                choices = answer.get('choices') or []
                if len(choices) != 1:
                    raise Transport('Provider did not return one choice')
                message = choices[0]['message']
                calls = message.get('tool_calls') or []
                if not calls:
                    raw = message.get('content') or ''
                    (target / 'rawfinal.txt').write_text(raw)
                    if choices[0].get('finish_reason') not in ('stop', None):
                        raise RuntimeError(f"Finish reason: {choices[0].get('finish_reason')}")
                    parsed = parse_final(raw)
                    write(target / 'answer.json', parsed)
                    break
                kept = {'role': 'assistant', 'content': message.get('content') or '', 'tool_calls': calls}
                if message.get('reasoning_content'):
                    kept['reasoning_content'] = message['reasoning_content']
                messages.append(kept)
                for call in calls:
                    name = call['function']['name']
                    try:
                        arguments = json.loads(call['function'].get('arguments') or '{}')
                        output = tools.call(name, arguments) if name != 'instructions' else \
                            json.dumps({'error': 'Tool unavailable in this condition'})
                    except (ValueError, TypeError) as exc:
                        output = json.dumps({'error': f'Invalid tool arguments: {exc}'})
                    messages.append({'role': 'tool', 'tool_call_id': call['id'], 'content': output})
                    result['tool_calls'] += 1
            else:
                raise RuntimeError(f'Reader exceeded {MAX_REQUESTS} model requests')
            result['models_seen'] = sorted(m for m in models if m)
        except Transport as exc:
            result.update(error=f'Transport: {exc}'[:500], retryable=True)
        except (ValueError, RuntimeError, OSError, KeyError) as exc:
            result.update(error=f'{type(exc).__name__}: {exc}'[:500])
        finally:
            tools.close()
    result['usage'] = usage
    if result['error'] and not result['retryable'] and not (target / 'rawfinal.txt').exists():
        (target / 'rawfinal.txt').touch()
    if result['error'] and not result['retryable']:
        write(target / 'answer.json', {'answer': '', 'uncertainty': None, 'citations': [],
                                       'tool_failure_status': result['error'], 'infrastructure_failure': True})
    if not (target / 'tools.jsonl').exists():
        (target / 'tools.jsonl').touch()
    result['wall_seconds'] = round(time.monotonic() - started, 3)
    write(receipt, result)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--model', required=True)
    parser.add_argument('--extra', default='{}', help='JSON request options, e.g. reasoning effort')
    parser.add_argument('--start', type=int, default=0)
    parser.add_argument('--end', type=int, default=500)
    parser.add_argument('--workers', type=int, default=8)
    args = parser.parse_args()
    extra = json.loads(args.extra)
    key = api_key()
    with (ROOT / 'reader-run.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        rows = load(ROOT / 'preflight.json')['stores'][args.start:args.end]
        errors = transport = 0
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = [pool.submit(run_case, row, key, args.model, extra) for row in rows]
            for future in as_completed(futures):
                r = future.result()
                print({k: r.get(k) for k in ('caseid', 'error', 'turns', 'tool_calls', 'wall_seconds')}, flush=True)
                errors += bool(r['error']) and not r.get('retryable')
                transport += bool(r.get('retryable'))
        print(f'Accounted for {len(futures)} cases: {errors} errors, {transport} retryable transport failures', flush=True)


if __name__ == '__main__':
    main()

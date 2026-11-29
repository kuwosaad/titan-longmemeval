"""Case-bound read-only source audit evidence over MCP stdio."""
import json
import re
import sqlite3
import sys
from pathlib import Path

SCHEMA = {
    'type': 'object',
    'properties': {
        'caseid': {'type': 'string'},
        'view': {'type': 'string', 'enum': ['overview', 'history', 'trace', 'saved']},
        'session': {'type': 'integer', 'minimum': 0},
        'scene_id': {'type': 'string'},
        'contains': {'type': 'string'},
        'offset': {'type': 'integer', 'minimum': 0},
        'max_chars': {'type': 'integer', 'minimum': 1000, 'maximum': 50000}
    },
    'required': ['caseid', 'view'],
    'additionalProperties': False
}


def page(text, offset, maximum):
    end = min(offset + maximum, len(text))
    return {'text': text[offset:end], 'total_chars': len(text),
            'next_offset': end if end < len(text) else None}


def read(paths, args):
    view = args['view']
    offset = args.get('offset', 0)
    maximum = args.get('max_chars', 28000)
    if type(offset) is not int or type(maximum) is not int or offset < 0 or not 1000 <= maximum <= 50000:
        raise ValueError('Invalid pagination')
    if view in ('overview', 'history'):
        sessions = json.loads(Path(paths['histories.json']).read_text())
        number = args.get('session')
        contains = args.get('contains')
        if view == 'overview':
            return {'sessions': [{'index': i, 'id': f'conversation{i:04d}',
                                  'timestamp': s['timestamp'], 'turn_count': len(s['turns'])}
                                 for i, s in enumerate(sessions)]}
        if number is not None and (type(number) is not int or not 0 <= number < len(sessions)):
            raise ValueError('Invalid session index')
        selected = range(len(sessions)) if number is None else [number]
        lines = []
        for index in selected:
            for i, turn in enumerate(sessions[index]['turns']):
                content = turn['content']
                if contains and contains.casefold() not in content.casefold():
                    continue
                lines.append(f"[e{index:04d}_{i:04d} {turn['role']}] {content}")
        return page('\n\n'.join(lines), offset, maximum)
    if view == 'trace':
        records = [json.loads(line) for line in Path(paths['tools.jsonl']).read_text().splitlines()]
        chosen = [r for r in records if r['args']['action'] != 'instructions']
        text = '\n\n'.join(json.dumps({'args': r['args'], 'output': r['output']}, ensure_ascii=False)
                           for r in chosen)
        if args.get('contains'):
            text = '\n'.join(line for line in text.splitlines() if args['contains'].casefold() in line.casefold())
        return page(text, offset, maximum)
    if view == 'saved':
        path = Path(paths['home/out/memories/memory_store.db'])
        with sqlite3.connect(path.as_uri() + '?mode=ro&immutable=1', uri=True) as db:
            row = db.execute('SELECT raw_events_json FROM scenes WHERE scene_id=?',
                             (args.get('scene_id'),)).fetchone()
        return page(row[0], offset, maximum) if row else {'error': 'No such saved scene'}
    raise ValueError('Unknown view')


def main():
    batch_file = Path(sys.argv[1])
    assigned = {}
    for row in json.loads(batch_file.read_text()):
        packet = json.loads(Path(row['packet']).read_text())
        if packet['caseid'] != row['caseid']:
            raise ValueError('Packet ID mismatch')
        assigned[row['caseid']] = packet['source_paths']
    for line in sys.stdin:
        request = json.loads(line)
        if 'id' not in request:
            continue
        method = request['method']
        params = request.get('params', {})
        if method == 'initialize':
            result = {'protocolVersion': params.get('protocolVersion', '2024-11-05'),
                      'capabilities': {'tools': {}}, 'serverInfo': {'name': 'case-evidence', 'version': '1.0'}}
        elif method == 'tools/list':
            result = {'tools': [{'name': 'read_evidence', 'inputSchema': SCHEMA,
                                 'annotations': {'readOnlyHint': True},
                                 'description': ('Read only assigned original histories, exact Titan trace or a saved scene. '
                                      'Overview lists session indexes; history defaults to all sessions in order. '
                                      'Use offset and next_offset to read the complete history in chunks. '
                                      'Contains filters literal text in history or trace. '
                                      'Saved requires the Titan scene_id.')} ]}
        elif method == 'tools/call' and params.get('name') == 'read_evidence':
            try:
                args = params['arguments']
                if args['caseid'] not in assigned:
                    raise ValueError('Case is outside the assigned batch')
                value = read(assigned[args['caseid']], args)
                result = {'content': [{'type': 'text', 'text': json.dumps(value, ensure_ascii=False)}]}
            except (ValueError, KeyError, OSError, sqlite3.Error, TypeError) as exc:
                result = {'isError': True, 'content': [{'type': 'text', 'text': str(exc)}]}
        else:
            result = {}
        print(json.dumps({'jsonrpc': '2.0', 'id': request['id'], 'result': result}), flush=True)


if __name__ == '__main__':
    main()

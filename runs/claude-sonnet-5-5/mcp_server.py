"""Expose the unchanged Round 5 case harness over MCP stdio."""
import argparse
import contextlib
import json
import os
from pathlib import Path
import socket
import sys

import settings
from harness import newtool


def serve(case, arm):
    root = settings.arm_root(arm).resolve()
    target = settings.case_dir(arm, case).resolve()
    branch = root / 'code'
    home = target / 'home'
    for key in list(os.environ):
        if key.startswith('TITAN_'):
            del os.environ[key]
    os.environ.update(TITAN_HOME=str(home), TITAN_BASE_DIR=str(home), TITAN_SHARED_HOME=str(home),
                      TITAN_MEMORY_BACKEND='sqlite', TITAN_AGENT_NAME='benchmark',
                      TITAN_EMBEDDING_CONFIG_PATH=str(branch / 'config/embedding_models.yaml'),
                      PYTHONDONTWRITEBYTECODE='1')
    original_connect = socket.socket.connect

    def guarded(sock, address):
        if isinstance(address, tuple) and address[0] in {'127.0.0.1', '::1'} and address[1] == 11434:
            return original_connect(sock, address)
        raise RuntimeError('Only local embedding requests allowed')

    socket.socket.connect = guarded
    sys.path.insert(0, str(branch))
    with contextlib.redirect_stdout(sys.stderr):
        from app.storage.sessions import BASE_DIR, interprocess_lock, atomic_write_text
        from app.save_pipeline.pipeline import retrieve_memory_brief, get_scene_context, serialize_public_memory
        from app.storage.memories import get_recent_memories
        from app.storage.scenes import get_session_scenes
        from app.retrieval_pipeline.source_search import canonical_scene_messages
    if BASE_DIR.resolve() != home.resolve():
        raise RuntimeError('Titan runtime base does not match case home')

    nonnegative = {'type': 'integer', 'minimum': 0}
    search = {'query': {'type': 'string'}, 'limit': {**nonnegative, 'default': 8},
              'max_items': nonnegative, 'max_chars': nonnegative, 'mode': {'type': 'string'},
              'session': {'type': 'string'}, 'date_from': {'type': 'string'}, 'date_to': {'type': 'string'},
              'date_basis': {'type': 'string', 'enum': ['capture', 'event']},
              'detail': {'type': 'string', 'enum': ['full', 'compact'], 'default': 'full'}}
    recent = {'limit': {**nonnegative, 'default': 8}, 'session': {'type': 'string'}}
    scene = {'scene_id': {'type': 'string'}, 'event': {'type': 'string'}, 'contains': {'type': 'string'},
             'offset': {**nonnegative, 'default': 0}, 'max_chars': nonnegative,
             'raw': {'type': 'boolean', 'default': False},
             'neighbors': {'type': 'integer', 'minimum': 0, 'maximum': 5, 'default': 0}}
    specs = [('instructions', 'Read the original case instructions.', {}, []),
             ('search', 'Search Titan memories.', search, ['query']),
             ('recent', 'Read recent Titan memories.', recent, [])]
    if arm == 'full':
        specs.append(('scene', 'Open a source scene and optionally its neighbors.', scene, ['scene_id']))
    definitions = [{'name': name, 'description': desc,
                    'inputSchema': {'type': 'object', 'properties': props, 'required': required,
                                    'additionalProperties': False},
                    'annotations': {'readOnlyHint': True, 'destructiveHint': False,
                                    'idempotentHint': True, 'openWorldHint': False}}
                   for name, desc, props, required in specs]
    schemas = {name: (props, required) for name, _, props, required in specs}
    delivered = False

    def invoke(name, arguments):
        if name not in schemas:
            raise ValueError('Tool unavailable in this condition')
        if not isinstance(arguments, dict):
            raise ValueError('Arguments must be an object')
        props, required = schemas[name]
        if set(arguments) - set(props) or any(key not in arguments for key in required):
            raise ValueError('Invalid tool arguments')
        for key, value in arguments.items():
            spec = props[key]
            expected = {'integer': int, 'string': str, 'boolean': bool}[spec['type']]
            if type(value) is not expected or ('minimum' in spec and value < spec['minimum']) or \
                    ('maximum' in spec and value > spec['maximum']) or \
                    ('enum' in spec and value not in spec['enum']):
                raise ValueError(f'Invalid argument: {key}')
        argv = ['--root', str(root), '--case', str(case), name]
        positional = {'search': 'query', 'scene': 'scene_id'}.get(name)
        if positional:
            argv.append(arguments[positional])
        for key, value in arguments.items():
            if key == positional:
                continue
            if key == 'raw':
                if value:
                    argv.append('--raw')
            else:
                argv.extend(['--' + key, str(value)])
        args = newtool.parser().parse_args(argv)
        return newtool.run_action(args, target, retrieve_memory_brief, get_scene_context,
                                  interprocess_lock, atomic_write_text, get_recent_memories,
                                  serialize_public_memory, canonical_scene_messages, get_session_scenes,
                                  root / 'run/frozen/SKILL.md')

    for line in sys.stdin:
        req = None
        try:
            req = json.loads(line)
            if 'id' not in req:
                continue
            method = req['method']
            if method == 'initialize':
                result = {'protocolVersion': req.get('params', {}).get('protocolVersion', '2024-11-05'),
                          'capabilities': {'tools': {}}, 'serverInfo': {'name': 'titan-r5', 'version': '1.0'}}
            elif method == 'tools/list':
                result = {'tools': definitions}
            elif method == 'ping':
                result = {}
            elif method == 'tools/call':
                params = req['params']
                try:
                    with contextlib.redirect_stdout(sys.stderr):
                        name = params['name']
                        # Reject unavailable tools before invoking even the instructions gate.
                        if name not in schemas:
                            raise ValueError('Tool unavailable in this condition')
                        if not delivered and name != 'instructions':
                            invoke('instructions', {})
                            delivered = True
                        output = invoke(name, params.get('arguments', {}))
                        if name == 'instructions':
                            delivered = True
                    result = {'content': [{'type': 'text', 'text': output}], 'isError': False}
                except Exception as exc:
                    result = {'content': [{'type': 'text', 'text': str(exc)}], 'isError': True}
            else:
                print(json.dumps({'jsonrpc': '2.0', 'id': req['id'],
                                  'error': {'code': -32601, 'message': 'Unknown method'}}), flush=True)
                continue
            response = {'jsonrpc': '2.0', 'id': req['id'], 'result': result}
        except Exception as exc:
            response = {'jsonrpc': '2.0', 'id': req.get('id') if isinstance(req, dict) else None,
                        'error': {'code': -32603, 'message': str(exc)}}
        print(json.dumps(response, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--case', type=int, choices=range(500), required=True)
    parser.add_argument('--arm', choices=['full', 'no_scene'], required=True)
    args = parser.parse_args()
    serve(args.case, args.arm)

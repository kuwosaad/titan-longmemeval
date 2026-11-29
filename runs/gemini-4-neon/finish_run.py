"""Wait for the active reader pass, then grade and verify the complete run."""
import fcntl
import json
import os
import subprocess
import sys
import threading
from pathlib import Path

from lanes import tune

ROOT = Path(__file__).resolve().parent
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')


def readers_remaining():
    run = ROOT / 'run'
    pending = []
    for number in range(500):
        case = run / f'case-{number:03}'
        path = case / 'delivery-provenance.json'
        if not path.exists() or json.loads(path.read_text())['retryable']:
            pending.append(number)
    return pending


def run(script, *args):
    subprocess.run([sys.executable, str(ROOT / script), *args], cwd=ROOT, env=ENV, check=True)


def main():
    with (ROOT / 'reader-run.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
    stop_tuner = threading.Event()
    tuner = None
    checkpoint = ROOT / 'lane-tuning.json'
    tuning_done = checkpoint.exists() and json.loads(checkpoint.read_text())['phase'] == 'selected'
    if (ROOT / 'reader-lanes.txt').exists() and not tuning_done:
        tuner = threading.Thread(target=tune, args=(ROOT, stop_tuner))
        tuner.start()
    try:
        for _ in range(3):
            pending = readers_remaining()
            if not pending:
                break
            print(f'Continuing {len(pending)} unresolved readers from preserved state', flush=True)
            run('readers.py', '--workers', '10' if tuner else '4')
    finally:
        stop_tuner.set()
        if tuner:
            tuner.join()
    pending = readers_remaining()
    if pending:
        raise RuntimeError(f'{len(pending)} readers still need provider deliveries: {pending}')
    print('Reader phase complete. Starting the official rubric grading and strict source audit.', flush=True)
    run('grade.py', 'all', '--workers', '4')
    run('verify.py')


if __name__ == '__main__':
    main()

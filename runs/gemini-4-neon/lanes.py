"""Limit case starts and tune the Google reader pool from observed deliveries."""
import json
import threading
import time
from contextlib import contextmanager

WINDOW = 600


def atomic(path, data):
    temp = path.with_suffix('.tmp')
    temp.write_text(data)
    temp.replace(path)


class LaneLimit:
    def __init__(self, path, maximum):
        self.path = path
        self.maximum = maximum
        self.active = 0
        self.changed = threading.Condition()

    def limit(self):
        if not self.path.exists():
            return self.maximum
        return min(self.maximum, max(1, int(self.path.read_text().strip())))

    @contextmanager
    def occupy(self):
        with self.changed:
            while self.active >= self.limit():
                self.changed.wait(timeout=1)
            self.active += 1
        try:
            yield
        finally:
            with self.changed:
                self.active -= 1
                self.changed.notify_all()


def activity(run, since):
    successes, errors = 0, []
    for path in run.glob('case-*/requests.jsonl'):
        if path.stat().st_mtime < since:
            continue
        for line in path.read_text().splitlines():
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if event['at'] < since:
                continue
            if event.get('http_status') == 200:
                successes += 1
            else:
                errors.append({'caseid': path.parent.name, **event})
    return successes, errors


def tune(root, stop):
    control = root / 'reader-lanes.txt'
    checkpoint = root / 'lane-tuning.json'
    stage = int(control.read_text().strip())
    last_stable = 4
    history = []
    began = time.time()
    print(f'Testing {stage} Google reader lanes', flush=True)
    while not stop.wait(15):
        completed, errors = activity(root / 'run', began)
        elapsed = time.time() - began
        atomic(checkpoint, json.dumps({'phase': 'testing', 'lanes': stage, 'started_at': began,
                                      'sample_seconds': round(elapsed), 'accepted_requests': completed,
                                      'errors': errors, 'history': history}, indent=2) + '\n')
        if errors:
            history.append({'lanes': stage, 'elapsed_seconds': round(elapsed), 'accepted_requests': completed,
                            'provider_error_count': len(errors), 'provider_errors': errors})
            if stage == 8:
                stage = 6
            elif stage == 6:
                stage = 5
            else:
                break
            atomic(control, f'{stage}\n')
            began = time.time()
            print(f'Testing {stage} lanes after a provider error', flush=True)
        elif elapsed >= WINDOW and completed >= 20:
            history.append({'lanes': stage, 'elapsed_seconds': round(elapsed), 'accepted_requests': completed,
                            'provider_error_count': 0})
            last_stable = stage
            if stage in (5, 7, 10):
                break
            stage += 1
            atomic(control, f'{stage}\n')
            began = time.time()
            print(f'Testing {stage} lanes after {last_stable} lanes passed', flush=True)
    else:
        return
    atomic(control, f'{last_stable}\n')
    atomic(checkpoint, json.dumps({'phase': 'selected', 'lanes': last_stable, 'history': history}, indent=2) + '\n')
    print(f'Selected {last_stable} Google reader lanes', flush=True)

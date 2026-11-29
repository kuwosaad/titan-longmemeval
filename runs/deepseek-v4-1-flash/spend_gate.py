"""Pace benchmark requests against Gemini's rolling spend-rate limit."""
import json
import math
import threading
import time
from collections import deque

WINDOW_SECONDS = 600
USD_CAP = 8.50
INPUT = 3.0 / 1_000_000
CACHED = 0.15 / 1_000_000
OUTPUT = 15.0 / 1_000_000


def billed_estimate(usage):
    cached = usage.get('cachedContentTokenCount', 0)
    prompt = usage.get('promptTokenCount', 0)
    generated = usage.get('candidatesTokenCount', 0) + usage.get('thoughtsTokenCount', 0)
    return (prompt - cached) * INPUT + cached * CACHED + generated * OUTPUT


def reserve_estimate(payload, prior_usage):
    parts = payload['contents'][-1]['parts']
    fresh_bytes = sum(len(json.dumps(part, ensure_ascii=False).encode()) for part in parts)
    last_prompt = prior_usage.get('promptTokenCount', 0)
    uncached = last_prompt - prior_usage.get('cachedContentTokenCount', 0)
    fresh_tokens = math.ceil(fresh_bytes / 3.0)
    instructions = 1000 if not last_prompt else 0
    prompt_cost = (fresh_tokens + max(uncached, instructions)) * INPUT + last_prompt * CACHED
    response_tokens = prior_usage.get('thoughtsTokenCount', 0) + prior_usage.get('candidatesTokenCount', 0)
    return min(USD_CAP, max(0.025, prompt_cost + max(600, response_tokens) * OUTPUT))


class BillingCapReached(RuntimeError):
    pass


class SpendGate:
    def __init__(self, events):
        self.events = deque(sorted(events))
        self.in_flight = 0.0
        self.cooldown_until = 0.0
        self.billing_blocked = False
        self.changed = threading.Condition()

    @classmethod
    def from_run(cls, run):
        cutoff = time.time() - WINDOW_SECONDS
        events = []
        for path in run.glob('case-*/events.jsonl'):
            mtime = path.stat().st_mtime
            if mtime < cutoff:
                continue
            for line in path.read_text().splitlines():
                try:
                    usage = json.loads(line).get('usageMetadata', {})
                except ValueError:
                    continue
                events.append((mtime, billed_estimate(usage)))
        return cls(events)

    def acquire(self, reservation):
        start = time.monotonic()
        with self.changed:
            while True:
                if self.billing_blocked:
                    raise BillingCapReached('Gemini account monthly spending cap')
                now = time.time()
                while self.events and self.events[0][0] <= now - WINDOW_SECONDS:
                    self.events.popleft()
                committed = sum(cost for _, cost in self.events)
                if now >= self.cooldown_until and committed + self.in_flight + reservation <= USD_CAP:
                    self.in_flight += reservation
                    return time.monotonic() - start
                first_expiration = self.events[0][0] + WINDOW_SECONDS if self.events else now + 1
                self.changed.wait(timeout=max(0.2, min(45, max(first_expiration, self.cooldown_until) - now)))

    def block_billing(self):
        with self.changed:
            self.billing_blocked = True
            self.changed.notify_all()

    def settle(self, reservation, usage, cooldown=0):
        with self.changed:
            self.in_flight = max(0.0, self.in_flight - reservation)
            if usage:
                self.events.append((time.time(), billed_estimate(usage)))
            if cooldown:
                self.cooldown_until = max(self.cooldown_until, time.time() + cooldown)
            self.changed.notify_all()

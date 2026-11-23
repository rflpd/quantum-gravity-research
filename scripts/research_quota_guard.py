#!/usr/bin/env python3
"""Read weekly Codex allowance; exit 0=continue, 3=pause, 2=unknown.

Uses documented read-only account/rateLimits/read via local app-server.
No model requests, reset-credit consumption, or authentication output.
This check does not itself pause a goal; the calling agent must do so.
"""
import json
import math
import queue
import subprocess
import tempfile
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'data/derived/research-quota/latest.json'
RESERVE = 10
STOP_AT = 10


def assess(result, now):
    buckets = result.get('rateLimitsByLimitId') or {'default': result.get('rateLimits')}
    windows = []
    for key, bucket in buckets.items():
        if not isinstance(bucket, dict):
            continue
        for name in ('primary', 'secondary'):
            window = bucket.get(name)
            if not isinstance(window, dict) or window.get('windowDurationMins') != 10080:
                continue
            used, reset = window.get('usedPercent'), window.get('resetsAt')
            if (isinstance(used, bool) or not isinstance(used, (int, float))
                    or not math.isfinite(used) or not 0 <= used <= 100
                    or isinstance(reset, bool) or not isinstance(reset, (int, float))
                    or not math.isfinite(reset) or reset <= now):
                raise ValueError('Invalid or expired weekly meter')
            windows.append({'bucket': key, 'window': name,
                            'remaining_percent': 100 - used,
                            'resets_at_utc': datetime.fromtimestamp(reset, timezone.utc).isoformat()})
    if not windows:
        raise ValueError('No identifiable weekly allowance returned')
    remaining = min(w['remaining_percent'] for w in windows)
    return {'decision': 'pause' if remaining <= STOP_AT else 'continue',
            'minimum_weekly_remaining_percent': remaining, 'weekly_windows': windows}


def read_limits():
    proc = subprocess.Popen(['codex', 'app-server', '--stdio'], stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                            text=True, bufsize=1)
    messages = queue.Queue()

    def reader():
        for line in proc.stdout:
            try:
                messages.put(json.loads(line))
            except ValueError:
                pass
        messages.put(None)

    threading.Thread(target=reader, daemon=True).start()
    deadline = time.monotonic() + 25

    def send(message):
        proc.stdin.write(json.dumps(message) + '\n')
        proc.stdin.flush()

    def receive(request_id):
        while True:
            message = messages.get(timeout=max(0.01, deadline - time.monotonic()))
            if message is None:
                raise RuntimeError('App-server closed before answering')
            if message.get('id') == request_id:
                if 'error' in message:
                    raise RuntimeError('Account meter request rejected')
                return message['result']
            if time.monotonic() >= deadline:
                raise TimeoutError('Account meter timed out')

    try:
        send({'id': 1, 'method': 'initialize', 'params': {
            'clientInfo': {'name': 'physics_quota_guard', 'version': '1.0'}}})
        receive(1)
        send({'method': 'initialized'})
        send({'id': 2, 'method': 'account/rateLimits/read'})
        return receive(2)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
        proc.stdin.close()


def main():
    report = {'checked_at_utc': datetime.now(timezone.utc).isoformat(),
              'reserve_percent': RESERVE, 'stop_at_remaining_percent': STOP_AT,
              'source': 'codex app-server account/rateLimits/read'}
    try:
        report.update(assess(read_limits(), time.time()))
    except Exception as error:
        # Do not expose unexpected server/authentication details.
        report.update(decision='unknown', error_type=type(error).__name__)
    report['checked_at_utc'] = datetime.now(timezone.utc).isoformat()
    SNAPSHOT.parent.mkdir(parents=True, exist_ok=True)
    # Parent, reviewers and the read-only monitor may check concurrently.
    # Give each atomic write its own temporary file instead of racing on .tmp.
    with tempfile.NamedTemporaryFile(mode='w', dir=SNAPSHOT.parent,
                                     prefix='.quota-', suffix='.tmp',
                                     delete=False) as handle:
        handle.write(json.dumps(report, indent=2) + '\n')
        temporary = Path(handle.name)
    temporary.replace(SNAPSHOT)
    print(json.dumps(report, indent=2))
    return {'continue': 0, 'pause': 3, 'unknown': 2}[report['decision']]


if __name__ == '__main__':
    raise SystemExit(main())

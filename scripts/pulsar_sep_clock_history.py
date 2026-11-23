#!/usr/bin/env python3
"""Pin a publication-date clock snapshot and compare relevant node slices."""
from bisect import bisect_left, bisect_right
from datetime import datetime, timezone
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import shutil
from urllib.request import urlopen

import pulsar_sep_clocks as clocks
from pulsar_sep_clock_audit import parse

ROOT = clocks.ROOT
COMMIT = 'c23e36919e811a782ad239fe37ecab4c522b7672'
RAW = ROOT/'data/raw/pulsar-sep-clock-history-v1'
OUT = ROOT/'data/derived/pulsar-sep-clock-history-v1'
NAMES = ('ncyobs2obspm.clk', 'obspm2gps.clk', 'gps2utc_tempo2.clk', 'utc2tai.clk', 'tai2tt_bipm2019.clk')
LOW, HIGH = Decimal('56492.305416889269051'), Decimal('59480.159759980791637')


def window(rows, low=LOW, high=HIGH):
    epochs = [x for x,y in rows]
    if any(a >= b for a,b in zip(epochs,epochs[1:])):
        raise ValueError('Strictly increasing unique nodes required')
    if not epochs or epochs[0] > low or epochs[-1] < high:
        raise ValueError('Interval not bracketed')
    start = max(0, bisect_right(epochs, low)-1)
    stop = bisect_left(epochs, high)+1
    return rows[start:stop]


def main():
    if RAW.exists() or OUT.exists():
        raise FileExistsError('Preserve existing history audit')
    if shutil.disk_usage(ROOT).free < 100*1024**3:
        raise RuntimeError('Disk reserve')
    RAW.mkdir(parents=True)
    OUT.mkdir(parents=True)
    acquired, records = [], []

    def fetch(url, name):
        remaining = 5*1024**2-sum(r['bytes'] for r in acquired)
        with urlopen(url, timeout=30) as response:
            blob = response.read(remaining+1)
        if len(blob) > remaining:
            raise RuntimeError('Acquisition cap')
        path = RAW/name
        with path.open('xb') as stream:
            stream.write(blob)
        acquired.append({'path': str(path.relative_to(ROOT)), 'url': url, 'bytes': len(blob),
                         'sha256': hashlib.sha256(blob).hexdigest(),
                         'retrieved_utc': datetime.now(timezone.utc).isoformat()})
        return blob, path

    tree, _ = fetch(f'https://api.github.com/repos/ipta/pulsar-clock-corrections/git/trees/{COMMIT}?recursive=1', 'tree.json')
    tree = json.loads(tree)
    if tree.get('truncated'):
        raise ValueError('Truncated tree')
    entries = {item['path']: item for item in tree['tree']}
    comparisons = {}
    for name in NAMES:
        entry = entries['T2runtime/clock/'+name]
        current = clocks.OUT/('current-'+name)
        now = current.read_bytes()
        now_git = hashlib.sha1(f'blob {len(now)}\0'.encode()+now).hexdigest()
        if now_git == entry['sha']:
            blob, path, reused = now, current, True
        else:
            blob, path = fetch(f'https://raw.githubusercontent.com/ipta/pulsar-clock-corrections/{COMMIT}/T2runtime/clock/{name}', name)
            reused = False
        git = hashlib.sha1(f'blob {len(blob)}\0'.encode()+blob).hexdigest()
        if len(blob) != entry['size'] or git != entry['sha']:
            raise ValueError('Git size/hash mismatch')
        a, old = parse(blob.decode('utf-8'))
        b, new = parse(now.decode('utf-8'))
        oldw, neww = window(old), window(new)
        record = {'name': name, 'path': str(path.relative_to(ROOT)), 'git_blob_sha1': git,
                  'sha256': hashlib.sha256(blob).hexdigest(), 'bytes': len(blob), 'reused': reused}
        records.append(record)
        comparisons[name] = {'whole_file_equal': blob == now, 'endpoints_equal': a == b,
                             'bracketed_nodes_equal': oldw == neww,
                             'publication_node_count': len(oldw), 'current_node_count': len(neww),
                             'publication_window_endpoints': [str(oldw[0][0]),str(oldw[-1][0])],
                             'current_window_endpoints': [str(neww[0][0]),str(neww[-1][0])],
                             'current_sha256': hashlib.sha256(now).hexdigest()}
    result = {'snapshot_commit': COMMIT, 'interval': [str(LOW),str(HIGH)],
              'files': records, 'comparisons': comparisons, 'acquisitions': acquired,
              'retained_source_bytes': sum(r['bytes'] for r in acquired),
              'original_author_runtime_established': False,
              'hashes': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                         for p in (Path(__file__), ROOT/'scripts/pulsar_sep_clock_audit.py',
                                   ROOT/'docs/pulsar_sep_clock_history_scope_20260924.md')}}
    with (OUT/'checks.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Exact clock-node/policy inspection, not Tempo2 interpolation."""
from decimal import Decimal
import hashlib
import json

import pulsar_sep_clocks as source


def parse(text):
    lines = text.splitlines()
    endpoints = lines[0].split()[1:3]
    if len(endpoints) != 2:
        raise ValueError('Missing clock endpoints')
    rows = []
    for line in lines[1:]:
        parts = line.split('#', 1)[0].split()
        if not parts:
            continue
        if len(parts) != 2:
            raise ValueError('Unexpected clock row')
        row = tuple(map(Decimal, parts))
        if not all(x.is_finite() for x in row):
            raise ValueError('Nonfinite clock row')
        rows.append(row)
    if not rows:
        raise ValueError('Missing clock data')
    return endpoints, rows


def main():
    parsed, reports, hashes = {}, {}, {}
    for path in sorted(source.OUT.glob('*.clk')):
        text = path.read_text()
        endpoints, rows = parse(text)
        normal = [r for r in rows if r[0] < 70000]
        reports[path.name] = {
            'endpoints': endpoints, 'rows': len(rows),
            'duplicate_epochs': len(rows)-len(set(x for x, y in rows)),
            'descending_epoch_pairs': [[str(a[0]), str(b[0])] for a, b in zip(rows, rows[1:]) if a[0] > b[0]],
            'first_mjd': str(rows[0][0]), 'last_before_far_future_sentinel': str(normal[-1][0]),
            'far_future_rows': [[str(x), str(y)] for x, y in rows if x >= 70000],
            'comments': [line for line in text.splitlines() if line.startswith('#')][:6],
        }
        parsed[path.name] = (endpoints, rows)
        hashes[str(path.relative_to(source.ROOT))] = hashlib.sha256(path.read_bytes()).hexdigest()
    names = ['ncyobs2obspm.clk', 'obspm2gps.clk', 'gps2utc_tempo2.clk', 'utc2tai.clk', 'tai2tt_bipm2019.clk']
    route = [parsed['current-'+name][0] for name in names]
    connected = all(a[1] == b[0] for a, b in zip(route, route[1:]))
    left = {x: y for x, y in parsed['current-ncyobs2obspm.clk'][1] if 58000 <= x < 70000}
    right = {x: y for x, y in parsed['current-obspm2gps.clk'][1] if 58000 <= x < 70000}
    common = sorted(left.keys() & right.keys())
    maxsum = max(abs(left[x]+right[x]) for x in common)
    result = {'files': reports, 'candidate_route': names, 'route_endpoints_connect': connected,
              'post58000_pair': {'identical_epoch_sets': left.keys() == right.keys(),
                                'common_epochs': len(common), 'max_abs_node_sum_seconds': str(maxsum)},
              'original_author_runtime_established': False,
              'tempo2_interpolation_executed': False,
              'hashes': hashes}
    result['hashes']['scripts/pulsar_sep_clock_audit.py'] = hashlib.sha256((source.ROOT/'scripts/pulsar_sep_clock_audit.py').read_bytes()).hexdigest()
    with (source.RESULT.parent/'audit.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('hashes','files')}, indent=2))
    for name, report in reports.items():
        print(name, report['endpoints'], report['last_before_far_future_sentinel'], 'duplicates', report['duplicate_epochs'], 'descending', report['descending_epoch_pairs'])


if __name__ == '__main__':
    main()

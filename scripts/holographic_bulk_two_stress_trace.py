#!/usr/bin/env python3
"""Independent positive trace formula versus saved canonical stress tensors."""
import json
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import holographic_bulk_two_stress as pilot
from holographic_json_records import write, show


def trace_row(point):
    r = point[1]
    return np.array([1/(1+r*r), 0, 0, 1+r*r, 0, 1/(r*r)])


def positive_integral(index):
    x, y = pilot.PAIRS[index]
    t, phi, weights = pilot.source_grid(48, 96)
    def source_values(point, source_times):
        tau, r, angle = point
        f = np.sqrt(1+r*r)*np.cosh(tau-source_times)-r*np.cos(angle-phi)
        b = (2*f)**(-pilot.DELTA)/np.sqrt(2*np.pi)
        return b/f
    xm, ym = source_values(x, -t), source_values(y, -t)
    xp, yp = source_values(x, t), source_values(y, t)
    total = 0.
    for start in range(0, len(t), 128):
        sl = slice(start, start+128)
        boundary_separation = np.cosh(t[sl, None]+t[None, :])-np.cos(phi[sl, None]-phi[None, :])
        positive = (8*(9/8)**2*boundary_separation**2
                    *(xm[sl]*ym[sl]*weights[sl])[:, None]
                    *(xp*yp*weights)[None, :])
        total += float(positive.sum())
    return total


def main():
    cases = json.loads((pilot.OUT/'cases.json').read_text())
    with ProcessPoolExecutor(max_workers=2) as pool:
        exact = list(pool.map(positive_integral, range(2)))
    checks = []
    for i, scalar in enumerate(exact):
        row = next(c for c in cases if c['pair'] == i and c['time_order'] == 48 and c['angles'] == 96)
        blocks = np.array(row['blocks'])
        tx, ty = [trace_row(p) for p in pilot.PAIRS[i]]
        means, crossed, line = [float(tx@block@ty) for block in blocks]
        checks.append(dict(pair=i, saved_mean_double_trace=means,
                           saved_crossed_double_trace=crossed,
                           saved_line_double_trace=line,
                           independent_positive_integral=scalar,
                           relative_difference=abs(crossed/scalar-1),
                           mean_to_cross_absolute_ratio=abs(means/crossed)))
    gates = dict(trace_identity=max(c['relative_difference'] for c in checks) < 1e-10,
                 strict_crossed_positivity=all(c['independent_positive_integral'] > 0 and c['saved_crossed_double_trace'] > 0 for c in checks),
                 same_source_mean_traceless=max(c['mean_to_cross_absolute_ratio'] for c in checks) < 1e-12)
    paths = ('scripts/holographic_bulk_two_stress_trace.py',
             'docs/holographic_bulk_two_stress_trace_20261024.md',
             'data/derived/holographic-bulk-two-stress-v1/cases.json',
             'scripts/holographic_bulk_two_stress.py')
    result = dict(inputs={p: pilot.sha(pilot.ROOT/p) for p in paths},
                  checks=checks, gates=gates, all_pass=all(gates.values()),
                  scope='Actual-source crossed-stress trace qualification; particular conformal completion not a physical full inverse')
    write(pilot.OUT/'trace-check.json', result)
    show(result)
    return 0 if result['all_pass'] else 1


if __name__ == '__main__':
    raise SystemExit(main())

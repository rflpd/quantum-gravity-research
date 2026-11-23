#!/usr/bin/env python3
"""Component-wise refinement of the actual initial constrained metric jet."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import numpy as np

import holographic_bulk_initial_commutator_refined as refined

ROOT = refined.ROOT
OUT = ROOT/'data/derived/holographic-bulk-initial-metric-jets-v1/report.json'


def qualifies(difference, target, prearrival):
    difference, target = np.asarray(difference), np.asarray(target)
    zero = np.array([False, prearrival, False, prearrival])
    normalized = abs(difference)/np.maximum(1e-10, abs(target))
    return bool(np.all(np.where(zero, abs(difference) < 1e-8, normalized < 1e-5)))


def case(row):
    r = row['r']
    coeff = refined.moments(*refined.CONFIGURATIONS[-1])
    fine = refined.base.metric(r, coeff, 1537)
    controls = dict(shells=refined.base.metric(r, coeff[:2049], 1025),
        time=refined.base.metric(r, refined.moments(*refined.CONFIGURATIONS[0]), 1537),
        source=refined.base.metric(r, refined.moments(*refined.CONFIGURATIONS[1]), 1537))
    refined.base.verify(row['metric'], fine.tolist())
    return dict(r=r, prearrival=row['prearrival'], metric=fine.tolist(),
        controls={key: value.tolist() for key, value in controls.items()},
        refinements={key: dict(absolute=abs(value-fine).tolist(),
            component_relative_errors=(abs(value-fine)/np.maximum(1e-10, abs(fine))).tolist())
            for key, value in controls.items()},
        gates={key: qualifies(value-fine, fine, row['prearrival']) for key, value in controls.items()})


def make_report(workers=4):
    if not 1 <= workers <= 28:
        raise ValueError('Require1 to28 workers')
    previous = json.loads(refined.OUT.read_text())
    if not previous['all_gates_pass']:
        raise ValueError('Requires passing initial commutator v2')
    for path, digest in previous['provenance'].items():
        if refined.base.prepared.join.sha(ROOT/path) != digest:
            raise ValueError('Frozen input changed: '+path)
    for config in refined.CONFIGURATIONS:
        refined.moments(*config)
    with ProcessPoolExecutor(max_workers=min(workers, len(previous['rows']))) as pool:
        rows = list(pool.map(case, previous['rows']))
    paths = [str(refined.OUT.relative_to(ROOT)), 'scripts/holographic_bulk_initial_metric_jets.py',
        'tests/test_holographic_bulk_initial_metric_jets.py',
        'docs/holographic_bulk_initial_metric_jet_protocol_20261004.md',
        'docs/holographic_bulk_initial_commutator_review_20261004.md']
    gates = {key: all(row['gates'][key] for row in rows) for key in ('shells', 'time', 'source')}
    return dict(schema='holographic-bulk-initial-metric-jets-v1', rows=rows, gates=gates,
        all_gates_pass=all(gates.values()), metric_entries=['tt', 'rr', 'dt_tt', 'dt_rr'],
        provenance={**previous['provenance'], **{p: refined.base.prepared.join.sha(ROOT/p) for p in paths}},
        scope='Separate component-wise numerical stability of initial reduced metric data, not its equivalence to a covariant contour or QES surface result')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, default=4)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report(args.workers)
    serialized = json.dumps(report, indent=2, sort_keys=True, allow_nan=False)+'\n'
    refined.base.verify(report, json.loads(serialized))
    if args.verify:
        refined.base.verify(json.loads(OUT.read_text()), report)
        print('Initial metric jet replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(serialized)
        print(OUT)
    print(json.dumps(gates := report['gates'], indent=2))
    if not all(gates.values()):
        raise SystemExit('Initial metric jet refinements failed; report retained')


if __name__ == '__main__':
    main()

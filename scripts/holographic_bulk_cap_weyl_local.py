#!/usr/bin/env python3
"""Local UV subtraction in the uniform metric direction, with box check."""

import argparse
import json
import numpy as np

import holographic_bulk_cap_weyl as original
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-weyl-local-v1/report.json'


def make_report():
    old = json.loads(original.OUT.read_text())
    centers = original.source.distances(513)
    mass = float(2*np.sum(original.source.prepared.source_grid(128, 256)[2]))
    rows = []
    for previous in old['rows']:
        ell = previous['ell']
        fine = original.integrated(centers, original.derivative_table(ell, centers, 128., 65536))
        coarse = np.array([previous['f'], previous['v']])
        divergence = mass/(8*np.sqrt(np.pi)*ell**3)
        response = lambda pair: float(np.sqrt(2)*np.pi*(pair[1]-pair[0]-2*divergence))
        rows.append(dict(ell=ell, fine=fine.tolist(), coarse=coarse.tolist(),
            divergence=float(divergence), fine_response=response(fine), coarse_response=response(coarse),
            response_change=abs(response(fine)-response(coarse)),
            component_errors=original.source.relative(coarse, fine)))
    gates = dict(component_domain=max(max(r['component_errors']) for r in rows) < 1e-5,
                 subtracted_domain=max(r['response_change'] for r in rows) < 2e-6)
    paths = ['docs/holographic_bulk_cap_weyl_local_protocol_20261012.md',
        'scripts/holographic_bulk_cap_weyl_local.py', 'scripts/holographic_bulk_cap_weyl.py',
        'scripts/holographic_bulk_cap_source.py', 'scripts/holographic_bulk_heat_preparation.py',
        'scripts/holographic_bulk_metric.py', 'scripts/entropy_remainder_bounds.py',
        'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-cap-weyl-v1/report.json']
    return dict(rows=rows, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        scope='Local identity subtraction in a uniform metric direction; finite box check, not full renormalization or entropy.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full local-Weyl subtraction replay matches')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report, handle, indent=2, sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__ == '__main__':
    main()

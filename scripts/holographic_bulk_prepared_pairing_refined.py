#!/usr/bin/env python3
"""Same distinct-source pairing with quadrature resolving the probe onset."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np

import holographic_bulk_prepared_pairing as base
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-prepared-pairing-v2/report.json'
ZPANELS = (.65, .675, .7, .7125, .725, .75, .8, .9, 1.05)
XPANELS = (1.8, 1.9, 2., 2.1, 2.2)


def rule(order, panels):
    pairs = [base.prepared.surface.quadrature(order, (a, b)) for a, b in zip(panels[:-1], panels[1:])]
    return tuple(np.concatenate([p[i] for p in pairs]) for i in (0, 1))


def integral(config):
    order, probe_order, prepared_order = config
    zn, zw = rule(order, ZPANELS)
    xn, xw = rule(order, XPANELS)
    volume = 0.
    for z, weight in zip(zn, zw):
        row = base.local(np.full_like(xn, z), xn, probe_order, prepared_order)
        volume += weight*np.dot(xw, row['density'])
    faces = {}
    for side in (0, 1):
        faces['z'+str(side)] = float((2*side-1)*np.dot(xw, base.flux(np.full_like(xn, base.BOX[0][side]), xn, probe_order, prepared_order)[:, 1]))
        faces['x'+str(side)] = float((2*side-1)*np.dot(zw, base.flux(zn, np.full_like(zn, base.BOX[1][side]), probe_order, prepared_order)[:, 2]))
    boundary = sum(faces.values())
    return dict(config=list(config), volume=float(volume), faces=faces, boundary=boundary,
        relative_error=float(abs(volume-boundary)/max(abs(volume), abs(boundary), 1e-24)))


def boundary_case(config):
    epsilon, order, probe_order, prepared_order = config
    xn, xw = rule(order, np.linspace(0., 4., 41))
    values = base.flux(np.full_like(xn, epsilon), xn, probe_order, prepared_order)[:, 1]
    answer = -float(np.dot(xw, values))
    return dict(config=list(config), boundary=answer, absolute_integral=float(np.dot(xw, abs(values))),
                scaled=answer/epsilon**6)


def make_report(workers=16):
    if not 1 <= workers <= 32:
        raise ValueError('Require 1 to 32 workers')
    configs = [(n, 384, 96) for n in (12, 20, 32)]+[(32, 512, 128)]
    edges = [(e, 12, 768, 96) for e in (.2, .1, .05, .025)]
    edges += [(e, 20, 768, 96) for e in (.2, .1, .05, .025)]
    edges += [(e, 20, 1024, 128) for e in (.2, .1, .05, .025)]
    with ProcessPoolExecutor(max_workers=min(workers, 16)) as pool:
        jobs = [pool.submit(integral, c) for c in configs]
        edge_jobs = [pool.submit(boundary_case, c) for c in edges]
        rows, boundary = [j.result() for j in jobs], [j.result() for j in edge_jobs]
    scale = max(abs(rows[-1]['volume']), abs(rows[-1]['boundary']), 1e-24)
    refinement = {name: max(abs(rows[i][key]-rows[j][key])/scale for key in ('volume', 'boundary'))
        for name, i, j in (('quadrature', 1, 2), ('source', 2, 3))}
    edge_refinement = [dict(epsilon=boundary[i]['config'][0],
        quadrature=base.relative(boundary[i]['boundary'], boundary[i+4]['boundary']),
        source=base.relative(boundary[i+4]['boundary'], boundary[i+8]['boundary'])) for i in range(4)]
    gates = dict(finite_pairing=rows[-1]['relative_error'] < 1e-6,
        quadrature_refinement=refinement['quadrature'] < 1e-6,
        source_refinement=refinement['source'] < 1e-6,
        boundary_quadrature=all(r['quadrature'] < 1e-5 for r in edge_refinement),
        boundary_source=all(r['source'] < 1e-5 for r in edge_refinement))
    paths = ['scripts/holographic_bulk_prepared_pairing_refined.py',
        'tests/test_holographic_bulk_prepared_pairing_refined.py',
        'docs/holographic_bulk_prepared_pairing_refinement_protocol_20261004.md',
        'scripts/holographic_bulk_prepared_pairing.py', 'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-prepared-pairing-v1/report.json']
    return dict(schema='holographic-bulk-prepared-pairing-v2', rows=rows, boundary=boundary,
        refinement=refinement, boundary_refinement=edge_refinement,
        panels=dict(z=list(ZPANELS), x=list(XPANELS)), gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        scope=dict(same_source_region_normalization=True, bare_initial_pairing=True,
            original_double_integral=False, selected_entropy=False, full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=16)
    args = parser.parse_args()
    report = make_report(args.workers)
    payload = json.dumps(report, indent=2, sort_keys=True)+'\n'
    verify(report, json.loads(payload))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full resolved-onset pairing replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__ == '__main__':
    main()

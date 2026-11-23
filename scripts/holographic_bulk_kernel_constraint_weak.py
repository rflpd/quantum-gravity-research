#!/usr/bin/env python3
"""Same finite initial constraint inverse in its first-derivative weak form."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np

from entropy_remainder_bounds import ROOT, sha
import holographic_bulk_kernel_constraint as base
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-kernel-constraint-weak-v1/report.json'
GRIDS = ((96, 256, .03), (128, 256, .03), (192, 256, .03),
         (192, 384, .03), (192, 384, .015))


def kernel_jet(z, x, z0, x0):
    delta = ((z-z0)**2+(x-x0)**2)/(2*z*z0)
    k, dk = base.green(delta)
    return k, dk*(z*z-z0*z0-(x-x0)**2)/(2*z0*z*z), dk*(x-x0)/(z*z0)


def case(args):
    rho, y, order, source_order, epsilon = args
    z0, x0 = np.exp(y)/rho, np.exp(y)/rho*np.sqrt(rho*rho-1)
    points, weights = base.quadrature(order, z0, x0, epsilon)
    volume = np.zeros(2)
    for start in range(0, len(points), 128):
        sl = slice(start, start+128)
        z, x = points[sl].T
        value, gradient, _ = base.probe.plane_jet((np.zeros_like(z), z, x), source_order)
        for i, target in enumerate((x0, -x0)):
            k, kz, kx = kernel_jet(z, x, z0, target)
            volume[i] += np.dot(weights[sl], kz*gradient[:, 1]+kx*gradient[:, 2]+2*k*value/z**2)
    nodes, w = np.polynomial.legendre.leggauss(2*order)
    x, weights = 3.7*(nodes+1)/2, 3.7*w/2
    z = np.full_like(x, epsilon)
    value, _, _ = base.probe.plane_jet((np.zeros_like(z), z, x), source_order)
    boundary = np.zeros(2)
    for i, target in enumerate((x0, -x0)):
        _, kz = base.kernel(z, x, z0, target)
        boundary[i] = np.dot(weights, value*kz)
    expected = float(base.probe.plane_jet((0., z0, x0), 768)[0])
    reconstructed = volume+boundary
    direct, reflected = reconstructed
    image = direct-reflected
    return dict(rho=rho, y=y, z=z0, x=x0, order=order, source_order=source_order,
        epsilon=epsilon, weak_volume=volume.tolist(), boundary=boundary.tolist(),
        reconstructed=reconstructed.tolist(), expected=expected, dirichlet=image,
        errors=dict(full=abs(direct/expected-1), image=abs(image/expected-1), reflected=abs(reflected)))


def make_report(workers=10):
    if not 1 <= workers <= 10:
        raise ValueError('Require1to10 workers')
    args = [(rho, y, *grid) for rho, y in base.POINTS for grid in GRIDS]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(case, args))
    groups, refinements = [], []
    for point in base.POINTS:
        group = [r for r in rows if (r['rho'], r['y']) == point]
        groups.append(group)
        for name, i, j in (('quadrature', 1, 2), ('source', 2, 3), ('epsilon', 3, 4)):
            a, b = group[i], group[j]
            refinements.append(dict(point=list(point), kind=name,
                full=abs(a['reconstructed'][0]-b['reconstructed'][0])/abs(b['expected']),
                image=abs(a['dirichlet']-b['dirichlet'])/abs(b['expected']),
                reflected=abs(a['reconstructed'][1]-b['reconstructed'][1])))
    gates = dict(actual_full=all(g[-1]['errors']['full'] < 1e-6 for g in groups),
        original_wedge=all(g[-1]['errors']['image'] < 1e-6 for g in groups),
        reflected_zero=all(g[-1]['errors']['reflected'] < 1e-7 for g in groups),
        refinements=all(r['full'] < 1e-6 and r['image'] < 1e-6 and r['reflected'] < 1e-7 for r in refinements))
    paths = ['scripts/holographic_bulk_kernel_constraint_weak.py',
        'tests/test_holographic_bulk_kernel_constraint_weak.py',
        'docs/holographic_bulk_kernel_constraint_weak_protocol_20261004.md',
        'scripts/holographic_bulk_kernel_constraint.py', 'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-kernel-constraint-v1/report.json']
    return dict(schema='holographic-bulk-kernel-constraint-weak-v1', rows=rows,
        refinements=refinements, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths}, scope=dict(initial_scalar_constraint_weak_inverse=True,
            actual_unprojected_source=True, finite_bottom_boundary_retained=True,
            strong_quadrature_qualified=False, general_momentum_operator=False,
            paper_kernel_contact_matched=False, full_original_contour=False,
            selected_diagram_value=False, full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=10)
    args = parser.parse_args()
    report = make_report(args.workers)
    serialized = json.dumps(report, indent=2, sort_keys=True)+'\n'
    verify(report, json.loads(serialized))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full weak initial constraint replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(serialized)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__ == '__main__':
    main()

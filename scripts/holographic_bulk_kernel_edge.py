#!/usr/bin/env python3
"""Actual prepared-source Poisson data for the initial constraint block."""

import argparse
import json

import numpy as np
from scipy.integrate import quad

from entropy_remainder_bounds import ROOT, sha
import holographic_bulk_kernel_constraint as kernel
import holographic_bulk_join as join
import holographic_bulk_surface as surface
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-kernel-edge-v1/report.json'
POINTS = ((1.8, .4), (1.95, .5), (2.1, .6))
GRIDS = ((64, 48, 8), (96, 64, 8), (128, 96, 8),
         (192, 96, 8), (192, 96, 10), (128, 64, 8))


def boundary_value(y, order=96, alpha=None):
    if alpha is None:
        a = join.prepared.BALL
        alpha = (1+a*a)/(2*a)
    ch, _, weights = join.source_nodes(order)
    w = 1/(alpha*np.cosh(np.asarray(y, dtype=float)))**2
    value = w[..., None]**1.5*(2*ch*ch+1-w[..., None])/(8*(ch*ch-1+w[..., None])**2.5)
    return np.sum(weights*value, axis=-1)


def poisson(z, x, y):
    if z <= 0 or x <= 0:
        raise ValueError('Require an interior right-wedge observation')
    zz = np.exp(np.asarray(y, dtype=float))
    delta = ((z-zz)**2+x*x)/(2*z*zz)
    _, derivative = kernel.green(delta)
    return -2*x/z*derivative


def completion(rho, y, order=128, source_order=96, limit=8):
    z, x = np.exp(y)/rho, np.exp(y)/rho*np.sqrt(rho*rho-1)
    nodes, weights = np.polynomial.legendre.leggauss(order)
    yy = limit*nodes
    value = float(np.dot(limit*weights, poisson(z, x, yy)*boundary_value(yy, source_order)))
    wrong = float(np.dot(limit*weights, poisson(z, x, yy)*boundary_value(yy, source_order, alpha=1.)))
    full = float(join.source_jet(0., rho, y, source_order)[0].real)
    return dict(rho=rho, y=y, order=order, source_order=source_order, limit=limit,
        poisson_completion=value, u_edge_per_g=-3*value/np.sqrt(2),
        full_prepared_scalar=full, boundary_fraction=value/full,
        wrong_frame_relative_error=abs(wrong/value-1))


def normalization(h):
    numerical, error = quad(lambda y: float(poisson(1., h, y)), -30., 30.,
                            epsabs=1e-12, epsrel=1e-12, limit=300)
    expected = 1-h*np.arctan(1/h)
    return dict(h=h, numerical=numerical, expected=expected, quad_error_estimate=error,
                relative_error=abs(numerical/expected-1))


def make_report():
    rows = [completion(rho, y, *grid) for rho, y in POINTS for grid in GRIDS]
    source_checks = []
    for y in (-1., 0., 1.):
        aa, _, _, weight = surface.source_data(y, 64, 128)
        plane = float(2*join.prepared.BALL**3*np.sum(weight/aa**3))
        value = float(boundary_value(y))
        source_checks.append(dict(y=y, global_value=value, plane_value=plane,
                                 relative_error=abs(value/plane-1)))
    norms = [normalization(h) for h in (.03, .2, 1., 3.)]
    refinements, final = [], []
    for rho, y in POINTS:
        group = [r for r in rows if r['rho'] == rho and r['y'] == y]
        final.append(group[4])
        for name, i, j in (('source', 5, 2), ('quadrature', 2, 3), ('range', 3, 4)):
            refinements.append(dict(rho=rho, y=y, kind=name,
                relative_error=abs(group[i]['poisson_completion']/group[j]['poisson_completion']-1)))
    gates = dict(source_frame=all(r['relative_error'] < 1e-7 for r in source_checks),
        poisson_normalization=all(r['relative_error'] < 1e-9 for r in norms),
        refinements=all(r['relative_error'] < 1e-7 for r in refinements),
        actual_nonzero=all(r['poisson_completion'] > 1e-8 for r in final),
        wrong_frame=all(r['wrong_frame_relative_error'] > .01 for r in final))
    paths = ['scripts/holographic_bulk_kernel_edge.py', 'tests/test_holographic_bulk_kernel_edge.py',
        'docs/holographic_bulk_kernel_edge_protocol_20261004.md',
        'scripts/holographic_bulk_kernel_constraint.py', 'scripts/holographic_bulk_join.py',
        'scripts/holographic_bulk_metric.py', 'scripts/holographic_bulk_surface.py',
        'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-kernel-constraint-weak-v1/report.json']
    return dict(schema='holographic-bulk-kernel-edge-v1', rows=rows, source_checks=source_checks,
        normalization=norms, refinements=refinements, final=final, gates=gates,
        all_gates_pass=all(gates.values()), provenance={p: sha(ROOT/p) for p in paths},
        scope=dict(actual_euclidean_leg_boundary=True, correct_ball_frame=True,
            bulk_remainder_independently_computed=False, numerical_tail_certified=False,
            paper_kernel_contact_matched=False, full_contour=False, selected_diagram=False,
            full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    serialized = json.dumps(report, indent=2, sort_keys=True)+'\n'
    verify(report, json.loads(serialized))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full prepared constraint boundary replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(serialized)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__ == '__main__':
    main()

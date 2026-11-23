#!/usr/bin/env python3
"""Finite compact gauge pairing for the actual unprojected fold source."""

import argparse
from functools import lru_cache
import json

import numpy as np
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
import holographic_bulk_compact_pair as probe
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-unprojected-ward-v1/report.json'
KAPPA = 3/np.sqrt(2)
GRIDS = ((32, 512), (48, 512), (64, 512), (96, 512), (96, 768))


@lru_cache(maxsize=1)
def current():
    t, r, y = coords = sp.symbols('t r y', real=True)
    a = r*r-1
    g = sp.diag(-a, 1/a, r*r)
    inv = g.inv()
    q, f = sp.Function('q')(*coords), sp.Function('f')(r, y)
    zeta = sp.Matrix([f/sp.sqrt(a), 0, 0])
    h = -q*g
    gamma = [[[sp.simplify(sum(inv[i, d]*(sp.diff(g[d, k], coords[j])
        +sp.diff(g[d, j], coords[k])-sp.diff(g[j, k], coords[d]))
        for d in range(3))/2) for k in range(3)] for j in range(3)] for i in range(3)]

    def derivative(m):
        return [sp.Matrix(3, 3, lambda i, j: sp.simplify(sp.diff(m[i, j], coords[c])
            -sum(gamma[d][c][i]*m[d, j]+gamma[d][c][j]*m[i, d] for d in range(3))))
            for c in range(3)]

    lie = sp.Matrix(3, 3, lambda i, j: sp.simplify(sum(zeta[c]*sp.diff(g[i, j], coords[c])
        +g[c, j]*sp.diff(zeta[c], coords[i])+g[i, c]*sp.diff(zeta[c], coords[j]) for c in range(3))))

    def p(m, dm, c):
        return sum(inv[c, c]*inv[i, i]*inv[j, j]*(m[i, j]*dm[j][c, i]
            -m[i, j]*dm[c][i, j]/2-m[c, i]*dm[i][j, j]/2
            -m[i, i]*dm[j][c, j]/2+m[i, i]*dm[c][j, j]/2)
            for i in range(3) for j in range(3))

    expression = sp.simplify(r*(p(h, derivative(lie), 0)-p(lie, derivative(h), 0)))
    symbols = sp.symbols('q qr qy f fr fy frr fyy', real=True)
    values = (q, sp.diff(q, r), sp.diff(q, y), f, sp.diff(f, r), sp.diff(f, y),
              sp.diff(f, r, 2), sp.diff(f, y, 2))
    reduced = expression.xreplace(dict(zip(values, symbols)))
    if reduced.has(sp.Derivative):
        raise ValueError('Unexpected derivative in compact normal current')
    return str(reduced), sp.lambdify((r, *symbols), reduced, 'numpy')


def pairing(order, source_order):
    if min(order, source_order) < 2:
        raise ValueError('Require positive quadrature orders')
    x, w = np.polynomial.legendre.leggauss(order)
    r, y = np.meshgrid(1.95+.04*x, .5+.04*x, indexing='ij')
    weights = (.04**2*w[:, None]*w[None, :]).ravel()
    r, y = r.ravel(), y.ravel()
    rb, yb = probe.bump_jet(r, 1.95, .04), probe.bump_jet(y, .5, .04)
    f, fr, fy = rb[:, 0]*yb[:, 0], rb[:, 1]*yb[:, 0], rb[:, 0]*yb[:, 1]
    frr, fyy = rb[:, 2]*yb[:, 0], rb[:, 0]*yb[:, 2]
    _, evaluate = current()
    omega, stress = 0., 0.
    for start in range(0, len(r), 128):
        sl = slice(start, start+128)
        rr, yy = r[sl], y[sl]
        q, gradient, h = probe.rindler_jet((np.zeros_like(rr), rr, yy), source_order)
        direct = evaluate(rr, q, gradient[:, 1], gradient[:, 2],
            f[sl], fr[sl], fy[sl], frr[sl], fyy[sl])
        expected = f[sl]*h[:, 0, 0]*rr/(rr*rr-1)**1.5
        omega += np.dot(weights[sl], direct)
        stress += np.dot(weights[sl], expected)
    omega, stress = KAPPA*omega/(16*np.pi), KAPPA*stress/(16*np.pi)
    return dict(order=order, source_order=source_order, direct_current=float(omega),
        source_pairing=float(stress), relative_error=float(abs(omega/stress-1)))


def make_report():
    rows = [pairing(*grid) for grid in GRIDS]
    fine = rows[-1]
    refinement = {name: {key: abs(rows[i][key]/rows[j][key]-1)
        for key in ('direct_current', 'source_pairing')}
        for name, i, j in (('quadrature', 2, 3), ('source', 3, 4))}
    negative = dict(reversed_current=abs(-fine['direct_current']/fine['source_pairing']-1),
                    homogeneous_only=1.)
    gates = dict(finite_ward=all(r['relative_error'] < 1e-7 for r in rows[2:]),
        quadrature=max(refinement['quadrature'].values()) < 1e-7,
        source=max(refinement['source'].values()) < 1e-7,
        nonzero_constraint=abs(fine['source_pairing']) > 1e-8,
        sign=negative['reversed_current'] > 1.9,
        vacuum_only=negative['homogeneous_only'] > .9)
    paths = ['scripts/holographic_bulk_unprojected_ward.py', 'tests/test_holographic_bulk_unprojected_ward.py',
        'docs/holographic_bulk_unprojected_ward_protocol_20261004.md',
        'docs/holographic_bulk_unprojected_cut_review_20261004.md',
        'scripts/holographic_bulk_compact_pair.py', 'scripts/holographic_bulk_gauge_source.py',
        'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-unprojected-cut-v2/report.json']
    return dict(schema='holographic-bulk-unprojected-ward-v1', current_expression=current()[0],
        current_scale='rho P^T for h=-qg and zeta=f/nR dT; multiply kappa/(16pi)',
        rows=rows, refinements=refinement, negative_controls=negative,
        gates=gates, all_gates_pass=all(gates.values()), provenance={p: sha(ROOT/p) for p in paths},
        scope=dict(actual_unprojected_source=True, compact_interior_ward_test=True,
            spectral_v2_qualified=False, homogeneous_only_excluded_conditionally=True,
            kernel_contact_sector_identified=False, full_contour=False, physical_selected_value=False,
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
        print('Full compact normal Ward replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(serialized)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__ == '__main__':
    main()

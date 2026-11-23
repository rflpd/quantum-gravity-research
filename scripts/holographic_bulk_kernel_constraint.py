#!/usr/bin/env python3
"""Finite-domain actual-source test of the initial scalar ADM constraint kernel."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json

import numpy as np
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
import holographic_bulk_compact_pair as probe
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-kernel-constraint-v1/report.json'
POINTS = ((1.8, .4), (1.95, .5))
GRIDS = ((96, 384, .03), (128, 384, .03), (192, 384, .03),
         (192, 512, .03), (192, 512, .015))


def green(delta):
    """Return K and dK/dw, evaluating the large-distance tail without cancellation."""
    delta = np.asarray(delta, dtype=float)
    if np.any(~np.isfinite(delta)) or np.any(delta <= 0):
        raise ValueError('Require positive separated invariant distance')
    w = 1+delta
    k, dk = np.zeros_like(w), np.zeros_like(w)
    close = w < 8
    log = np.log1p(2/delta[close])
    k[close] = w[close]*log/2-1
    dk[close] = log/2-w[close]/(delta[close]*(delta[close]+2))
    far = ~close
    for n in range(1, 20):
        term = w[far]**(-2*n)/(2*n+1)
        k[far] += term
        dk[far] -= 2*n*term/w[far]
    return k/(2*np.pi), dk/(2*np.pi)


def kernel(z, x, z0, x0):
    z, x = np.broadcast_arrays(z, x)
    if np.any(z <= 0) or z0 <= 0:
        raise ValueError('Require positive hyperbolic depths')
    delta = ((z-z0)**2+(x-x0)**2)/(2*z*z0)
    value, derivative = green(delta)
    dz = (z*z-z0*z0-(x-x0)**2)/(2*z0*z*z)
    return value, derivative*dz


def quadrature(order, z0, x0, epsilon):
    if order < 2 or not epsilon < z0 < 1.4 or not 0 < x0 < 3.7:
        raise ValueError('Require interior Duffy observation point and order>=2')
    nodes, weights = np.polynomial.legendre.leggauss(order)
    a, v = np.meshgrid((nodes+1)/2, (nodes+1)/2, indexing='ij')
    weight = weights[:, None]*weights[None, :]/4
    origin = np.array([z0, x0])
    corners = np.array([[epsilon, 0.], [1.4, 0.], [1.4, 3.7], [epsilon, 3.7]])
    coords, measures = [], []
    for i in range(4):
        p, q = corners[i]-origin, corners[(i+1) % 4]-origin
        points = origin+a[..., None]**2*((1-v[..., None])*p+v[..., None]*q)
        jac = 2*a**3*abs(p[0]*q[1]-p[1]*q[0])
        coords.append(points.reshape(-1, 2))
        measures.append((weight*jac).ravel())
    return np.concatenate(coords), np.concatenate(measures)


@lru_cache(maxsize=1)
def symbolic():
    w = sp.Symbol('w', positive=True)
    q1 = w*sp.log((w+1)/(w-1))/2-1
    ode = sp.simplify((w*w-1)*sp.diff(q1, w, 2)+2*w*sp.diff(q1, w)-2*q1)
    flux = sp.limit((w*w-1)*sp.diff(q1, w), w, 1, dir='+')
    tail = sp.limit(w*w*q1, w, sp.oo)
    return dict(radial_equation=str(ode), delta_flux=str(flux), scaled_boundary_tail=str(tail))


def case(args):
    rho, y, order, source_order, epsilon = args
    z0 = np.exp(y)/rho
    x0 = z0*np.sqrt(rho*rho-1)
    points, weights = quadrature(order, z0, x0, epsilon)
    integral = np.zeros(2)
    for start in range(0, len(points), 128):
        sl = slice(start, start+128)
        z, x = points[sl].T
        _, _, h = probe.plane_jet((np.zeros_like(z), z, x), source_order)
        for i, target in enumerate((x0, -x0)):
            k, _ = kernel(z, x, z0, target)
            integral[i] += np.dot(weights[sl], k*h[:, 0, 0])
    nodes, w = np.polynomial.legendre.leggauss(2*order)
    x, weights = 3.7*(nodes+1)/2, 3.7*w/2
    z = np.full_like(x, epsilon)
    value, gradient, _ = probe.plane_jet((np.zeros_like(z), z, x), source_order)
    boundary = np.zeros(2)
    for i, target in enumerate((x0, -x0)):
        k, kz = kernel(z, x, z0, target)
        boundary[i] = np.dot(weights, value*kz-k*gradient[:, 1])
    expected = float(probe.plane_jet((0., z0, x0), 768)[0])
    reconstructed = boundary-integral
    direct, reflected = reconstructed
    image = direct-reflected
    return dict(rho=rho, y=y, z=z0, x=x0, order=order, source_order=source_order,
        epsilon=epsilon, source_integrals=integral.tolist(), boundary=boundary.tolist(),
        reconstructed=reconstructed.tolist(), expected=expected, dirichlet=image,
        errors=dict(full=abs(direct/expected-1), image=abs(image/expected-1), reflected=abs(reflected)),
        omitted_boundary=dict(full_error=abs(-integral[0]/expected-1),
            reflected_error=abs(integral[1]), image_error=abs((-integral[0]+integral[1])/expected-1)))


def make_report(workers=10):
    if not 1 <= workers <= 10:
        raise ValueError('Require1to10 workers')
    args = [(rho, y, *grid) for rho, y in POINTS for grid in GRIDS]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(case, args))
    groups, refinements = [], []
    for point in POINTS:
        group = [r for r in rows if (r['rho'], r['y']) == point]
        groups.append(group)
        for name, i, j in (('quadrature', 1, 2), ('source', 2, 3), ('epsilon', 3, 4)):
            a, b = group[i], group[j]
            refinements.append(dict(point=list(point), kind=name,
                full=abs(a['reconstructed'][0]-b['reconstructed'][0])/abs(b['expected']),
                image=abs(a['dirichlet']-b['dirichlet'])/abs(b['expected']),
                reflected=abs(a['reconstructed'][1]-b['reconstructed'][1])))
    exact = symbolic()
    gates = dict(radial_equation=exact['radial_equation'] == '0',
        delta_normalization=exact['delta_flux'] == '-1', boundary_decay=exact['scaled_boundary_tail'] == '1/3',
        actual_full=all(g[-1]['errors']['full'] < 1e-6 for g in groups),
        original_wedge=all(g[-1]['errors']['image'] < 1e-6 for g in groups),
        reflected_zero=all(g[-1]['errors']['reflected'] < 1e-7 for g in groups),
        refinements=all(r['full'] < 1e-6 and r['image'] < 1e-6 and r['reflected'] < 1e-7 for r in refinements))
    paths = ['scripts/holographic_bulk_kernel_constraint.py', 'tests/test_holographic_bulk_kernel_constraint.py',
        'docs/holographic_bulk_kernel_constraint_protocol_20261004.md',
        'scripts/holographic_bulk_compact_pair.py', 'scripts/holographic_report_replay.py',
        'docs/holographic_bulk_unprojected_cut_review_20261004.md',
        'data/derived/holographic-bulk-unprojected-ward-v2/report.json',
        'data/derived/holographic-model-audit-v1/2512.11754v2.txt']
    return dict(schema='holographic-bulk-kernel-constraint-v1', symbolic=exact, rows=rows,
        refinements=refinements, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths}, scope=dict(initial_scalar_constraint_kernel=True,
            actual_unprojected_source=True, finite_bottom_boundary_retained=True,
            general_momentum_operator=False, paper_kernel_contact_matched=False,
            full_original_contour=False, selected_diagram_value=False, full_goal_complete=False))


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
        print('Full initial constraint kernel replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(serialized)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__ == '__main__':
    main()

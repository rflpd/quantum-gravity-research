#!/usr/bin/env python3
"""Exact compact advanced scalar and finite mixed-signature TT Stokes test."""

from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
import argparse
import json
import os

import mpmath as mp
import numpy as np
import sympy as sp

import holographic_bulk_fold as fold
from holographic_report_replay import verify as verify_compact_report

join, ward, kernel = fold.join, fold.ward, fold.kernel
OUT = join.ROOT/'data/derived/holographic-bulk-compact-pair-v3/report.json'
BOX = ((0., .12), (1.8, 2.1), (.4, .6))
CAP_POINTS = ((.7, 2.4, .35), (2.2, 1.7, -.2), (2*np.pi-.7, 2.4, .35))


@lru_cache(maxsize=1)
def bump_functions():
    u = sp.Symbol('u')
    log_derivative = -2*u/(1-u*u)**2
    polynomial = sp.Integer(1)
    result = []
    for _ in range(5):
        result.append(sp.lambdify(u, polynomial, 'numpy'))
        polynomial = sp.factor(sp.diff(polynomial, u)+log_derivative*polynomial)
    return result


def bump_jet(value, center, width):
    if not np.isfinite(width) or width <= 0:
        raise ValueError('Require positive finite bump width')
    u = (np.asarray(value, dtype=float)-center)/width
    output = np.zeros(u.shape+(5,))
    mask = np.abs(u) < 1
    v = u[mask]
    base = np.exp(1-1/(1-v*v))
    for n, function in enumerate(bump_functions()):
        output[..., n][mask] = base*function(v)/width**n
    return output


@lru_cache(maxsize=16)
def source_rule(order):
    if order < 2:
        raise ValueError('Require source order >=2')
    b, weights = ward.legendre(order, (1.7, 2.3))
    return b, weights*bump_jet(b, 2., .3)[..., 0]


def plane_jet(point, order=128):
    """Return q, ordinary gradient, covariant H[q] in (t,z,x) order."""
    t, z, x = np.broadcast_arrays(*map(np.asarray, point))
    if np.any(z <= 0) or any(np.any(~np.isfinite(v)) for v in (t, z, x)):
        raise ValueError('Require finite point at positive depth')
    b, weights = source_rule(order)
    d = x[..., None]-b
    radius = np.sqrt(z[..., None]**2+d*d)
    jets = bump_jet(t[..., None]+radius, 1., .3)

    def term(dt=0, dr=0):
        coefficients = {(2, 3): 1, (1, 4): -3, (0, 5): 3}
        for _ in range(dr):
            following = {}
            for (n, p), c in coefficients.items():
                following[n+1, p] = following.get((n+1, p), 0)+c
                following[n, p+1] = following.get((n, p+1), 0)-p*c
            coefficients = following
        return sum(c*jets[..., n+dt]/radius**p for (n, p), c in coefficients.items())

    value, lt, ltt = term(), term(1), term(2)
    lr, ltr, lrr = term(dr=1), term(1, 1), term(dr=2)
    zz = z[..., None]
    rz, rx = zz/radius, d/radius
    integrate = lambda v: -np.pi/8*np.sum(weights*v, axis=-1)
    q = integrate(zz**3*value)
    gradient = np.stack((integrate(zz**3*lt),
                         integrate(3*zz**2*value+zz**3*lr*rz),
                         integrate(zz**3*lr*rx)), axis=-1)
    hessian = np.zeros(q.shape+(3, 3))
    hessian[..., 0, 0] = integrate(zz**3*ltt)
    hessian[..., 0, 1] = hessian[..., 1, 0] = integrate(3*zz**2*lt+zz**3*ltr*rz)
    hessian[..., 0, 2] = hessian[..., 2, 0] = integrate(zz**3*ltr*rx)
    hessian[..., 1, 1] = integrate(6*zz*value+6*zz**2*lr*rz
                                  +zz**3*(lrr*rz*rz+lr*d*d/radius**3))
    hessian[..., 1, 2] = hessian[..., 2, 1] = integrate(3*zz**2*lr*rx
                                  +zz**3*(lrr*rz*rx-lr*zz*d/radius**3))
    hessian[..., 2, 2] = integrate(zz**3*(lrr*rx*rx+lr*zz**2/radius**3))
    eta = np.array([-1., 1., 1.])
    for i in range(3):
        hessian[..., i, 1] += gradient[..., i]/z
        hessian[..., 1, i] += gradient[..., i]/z
        hessian[..., i, i] -= eta[i]*gradient[..., 1]/z+eta[i]*q/z**2
    return q, gradient, hessian


def plane_coordinates(point):
    t, r, y = np.broadcast_arrays(*map(np.asarray, point))
    if np.any(r <= 1):
        raise ValueError('Require interior Rindler radius')
    scale, root = np.exp(y), np.sqrt(r*r-1)
    z = scale/r
    tp, xp = z*root*np.sinh(t), z*root*np.cosh(t)
    jacobian = np.zeros(t.shape+(3, 3))
    jacobian[..., 0, 0], jacobian[..., 0, 1], jacobian[..., 0, 2] = xp, scale*np.sinh(t)/(root*r*r), tp
    jacobian[..., 1, 1], jacobian[..., 1, 2] = -z/r, z
    jacobian[..., 2, 0], jacobian[..., 2, 1], jacobian[..., 2, 2] = tp, scale*np.cosh(t)/(root*r*r), xp
    return (tp, z, xp), jacobian


def rindler_jet(point, order=128):
    plane, jacobian = plane_coordinates(point)
    value, gradient, hessian = plane_jet(plane, order)
    return (value, np.einsum('...ai,...a->...i', jacobian, gradient),
            np.einsum('...ai,...ab,...bj->...ij', jacobian, hessian, jacobian))


def tensor_integral(points, weights, observation, source_order, axis=None):
    result = np.zeros(6, complex)
    tau, rx, yx = observation
    for start in range(0, len(points), 256):
        p = points[start:start+256]
        _, gradient, hessian = rindler_jet(p.T, source_order)
        tensor = hessian if axis is None else fold.face_tensor(gradient, axis)
        inverse = 1/ward.metric(p[:, 1])
        tensor *= ward.outer(inverse, inverse)
        geometry = join.invariant_geometry(tuple(p.T), 0, (-1j*tau, rx, yx), euclidean_cap=True)
        invariant = geometry[0]
        coefficients = kernel.raw_coefficients(invariant, *kernel.closed_derivatives((1+invariant)/2))
        measure = weights[start:start+256]*p[:, 1]
        for n, leg in enumerate(join.LEGS):
            raw = kernel.raw_tensor(coefficients, geometry, leg)
            result[n] += np.dot(measure, np.sum(raw*tensor, axis=(-2, -1)))
    return result


def pack(value):
    return np.stack((np.real(value), np.imag(value)), axis=-1).tolist()


def unpack(value):
    a = np.asarray(value)
    return a[..., 0]+1j*a[..., 1]


def report_metadata(configurations):
    return dict(configurations=[list(v) for v in configurations],
                box=[list(v) for v in BOX], cap_points=[list(v) for v in CAP_POINTS])


def run_case(task):
    order, source_order, observation_index = task
    observation = CAP_POINTS[observation_index]
    points, weights = fold.domain_nodes(BOX, order)
    volume = tensor_integral(points, weights, observation, source_order)
    faces = {}
    for axis in range(3):
        for side in (0, 1):
            points, weights = fold.domain_nodes(BOX, order, (axis, side))
            faces[f'{axis}:{side}'] = tensor_integral(points, weights, observation, source_order, axis)
    boundary = sum(faces.values())
    scale = max(np.linalg.norm(volume), 1e-14)
    return dict(order=order, source_order=source_order, observation_index=observation_index,
                volume=pack(volume), boundary=pack(boundary), faces={k: pack(v) for k, v in faces.items()},
                relative_error=float(np.linalg.norm(volume-boundary)/scale),
                component_relative_errors=(np.abs(volume-boundary)/np.maximum(np.abs(volume), 1e-12)).tolist(),
                omit_initial_relative_error=float(np.linalg.norm(volume-boundary+faces['0:0'])/scale))


def high_precision_scalar(point, order=128):
    """Differentiate the delta-root integral's integrand, not the jet formula."""
    t, z, x = map(mp.mpf, map(str, point))
    b, weights = source_rule(order)
    with mp.workdps(45):
        def root_integral(u, b):
            radius = mp.sqrt(u+(x-b)**2)
            s = (t+radius-1)/mp.mpf('.3')
            return mp.exp(1-1/(1-s*s))/(2*radius) if abs(s) < 1 else mp.mpf(0)
        return float(-mp.pi*z**3*sum(mp.mpf(str(w))*mp.diff(lambda u: root_integral(u, mp.mpf(str(bb))),
                                                         z*z, 2) for bb, w in zip(b, weights)))


def local_controls():
    rows = []
    for point in ((.05, .8, 1.6), (.1, .7, 1.7), (0., .9, 2.)):
        q, _, hessian = plane_jet(point, 256)
        precise = high_precision_scalar(point, 256)
        scale = max(abs(q), 1e-14)
        rows.append(dict(point=list(point), value=float(q), independent=float(precise),
                         relative_error=float(abs(q-precise)/scale),
                         normalized_trace=float(abs(np.dot([-1, 1, 1], np.diag(hessian)))
                                                /max(np.linalg.norm(hessian), 1e-14))))
    boundary = []
    t, x = 1.04, 2.07
    tj, xj = bump_jet(t, 1., .3), bump_jet(x, 2., .3)
    leading = -np.pi*tj[0]*xj[0]/2
    subleading = np.pi*(tj[2]*xj[0]-tj[0]*xj[2])/8
    for z in (.1, .05, .025, .0125):
        # The near-boundary spatial peak has width z, requiring a refined source rule.
        q = plane_jet((t, z, x), 1024)[0]
        check = plane_jet((t, z, x), 768)[0]
        boundary.append(dict(z=z, zq=float(z*q), leading=float(leading),
                             subleading=float(subleading),
                             source_refinement=float(abs(q-check)/max(abs(q), 1e-14)),
                             residual=float(z*q-leading-z*z*subleading)))
    return dict(independent_delta_root=rows, boundary=boundary)


def make_report(workers):
    configurations = [(8, 128, 0), (12, 128, 0), (20, 128, 0), (28, 128, 0),
                      (20, 256, 0), (28, 256, 0), (28, 256, 1), (28, 256, 2)]
    rows = []
    with ProcessPoolExecutor(max_workers=min(workers, len(configurations))) as pool:
        for row in pool.map(run_case, configurations):
            rows.append(row)
            print(f'order={row["order"]} source={row["source_order"]} '
                  f'cap={row["observation_index"]} error={row["relative_error"]:.6g}', flush=True)
    delta = lambda a, b, name: float(np.linalg.norm(unpack(a[name])-unpack(b[name]))
                                     /max(np.linalg.norm(unpack(b[name])), 1e-14))
    refinements = {name: dict(vertex=delta(rows[4], rows[5], name),
                              source=delta(rows[3], rows[5], name)) for name in ('volume', 'boundary')}
    reflection = float(np.linalg.norm(unpack(rows[7]['volume'])-unpack(rows[5]['volume']).conj())
                       /np.linalg.norm(unpack(rows[5]['volume'])))
    controls = local_controls()
    boundary_rows = controls['boundary']
    gates = dict(independent_delta_root=all(r['relative_error'] < 1e-8 for r in controls['independent_delta_root']),
                 nonzero_independent_controls=all(abs(r['value']) > 1e-5 for r in controls['independent_delta_root']),
                 scalar_trace=all(r['normalized_trace'] < 1e-12 for r in controls['independent_delta_root']),
                 scalar_boundary_refinement=max(r['source_refinement'] for r in boundary_rows) < 1e-8,
                 scalar_boundary_coefficient=abs(boundary_rows[-1]['zq']/boundary_rows[-1]['leading']-1) < 1e-3,
                 nonzero_subleading_control=abs(boundary_rows[-1]['subleading']) > 1e-2,
                 boundary_residual_decreases=all(abs(b['residual']) < abs(a['residual'])
                                                 for a, b in zip(boundary_rows, boundary_rows[1:])),
                 finite_stokes=all(r['relative_error'] < 1e-4 for r in rows[5:]),
                 all_tensor_components=all(max(r['component_relative_errors']) < 1e-4 for r in rows[5:]),
                 independent_refinements=all(v < 1e-4 for r in refinements.values() for v in r.values()),
                 six_directed_faces=all(len(r['faces']) == 6 for r in rows),
                 initial_face_required=rows[5]['omit_initial_relative_error'] > .01,
                 cap_reflection=reflection < 1e-10)
    paths = ['scripts/holographic_bulk_compact_pair.py', 'tests/test_holographic_bulk_compact_pair.py',
             'docs/holographic_bulk_compact_pair_protocol_20261004.md',
             'docs/holographic_bulk_compact_fold_next_20261004.md',
             'scripts/holographic_bulk_fold.py', 'scripts/holographic_bulk_global.py',
             'scripts/holographic_bulk_join.py', 'scripts/holographic_bulk_ward.py',
             'data/derived/holographic-bulk-compact-pair-v1/report.json',
             'data/derived/holographic-bulk-compact-pair-v1/source_snapshot.py',
             'data/derived/holographic-bulk-compact-pair-v2/report.json',
             'data/derived/holographic-bulk-compact-pair-v2/source_snapshot.py',
             'scripts/holographic_report_replay.py']
    return dict(schema='holographic-bulk-compact-pair-v3', **report_metadata(configurations),
                quadrature=rows, refinements=refinements,
                reflection_error=reflection, controls=controls, gates=gates, all_gates_pass=all(gates.values()),
                provenance={p: join.sha(join.ROOT/p) for p in paths}, primary_sources=join.exchange.sources(),
                scope=dict(exact_advanced_compact_external_probe=True, finite_lorentzian_box=True,
                           fixed_cap_observations=True, cap_integrated=False, spatial_exhaustion=False,
                           cap_width_removed=False, full_modular_integral=False, selected_diagram=False,
                           full_order_G=False, new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--order', type=int, default=12)
    parser.add_argument('--source-order', type=int, default=128)
    parser.add_argument('--observation', type=int, choices=range(3), default=0)
    parser.add_argument('--controls', action='store_true')
    parser.add_argument('--workers', type=int, default=min(32, os.cpu_count() or 1))
    parser.add_argument('--report', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.order < 2 or args.source_order < 2 or not 1 <= args.workers <= 32:
        parser.error('Require quadrature orders >=2 and workers in [1,32]')
    if args.report or args.verify:
        result = make_report(args.workers)
        if args.verify:
            verify_compact_report(json.loads(OUT.read_text()), result)
            print('Exact compact probe report replay passed')
        else:
            payload = json.dumps(result, indent=2, sort_keys=True)+'\n'
            OUT.parent.mkdir(parents=True, exist_ok=True)
            with OUT.open('x') as handle:
                handle.write(payload)
            print(OUT)
        print(json.dumps(result['gates'], indent=2))
        if not result['all_gates_pass']:
            raise SystemExit('Compact probe gate failed; report retained')
        return
    result = local_controls() if args.controls else run_case((args.order, args.source_order, args.observation))
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()

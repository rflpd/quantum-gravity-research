#!/usr/bin/env python3
"""Finite original-Rindler double-volume versus all-pairs boundary control."""

from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
import argparse
import json
import os

import mpmath as mp
import numpy as np

import holographic_bulk_global as kernel

join, ward = kernel.join, kernel.ward
CAP = ((.35, 2*np.pi-.35), (1.4, 2.2), (-.5, .5))
FOLD = ((0., .4), (1.3, 1.9), (-.4, .45))
PANELS = (.35, .6, 1., np.pi/2, np.pi, 3*np.pi/2, 2*np.pi-1, 2*np.pi-.6, 2*np.pi-.35)
OUT = join.ROOT/'data/derived/holographic-bulk-fold-v1/report.json'


def domain_nodes(bounds, order, face=None, cap_order=None):
    axes = [j for j in range(3) if face is None or j != face[0]]
    rules = [join.composite_nodes(cap_order, PANELS) if j == 0 and cap_order is not None
             else join.surface.quadrature(order, bounds[j]) for j in axes]
    grids = np.meshgrid(*(r[0] for r in rules), indexing='ij')
    weights = np.prod(np.array(np.meshgrid(*(r[1] for r in rules), indexing='ij')), axis=0).ravel()
    points, pos = [], 0
    for j in range(3):
        if j in axes:
            points.append(grids[pos].ravel())
            pos += 1
        else:
            points.append(np.full_like(weights, bounds[j][face[1]]))
    if face is not None:
        weights *= 2*face[1]-1
    return np.stack(points, axis=-1), weights


def face_tensor(gradient, axis):
    result = np.zeros(gradient.shape[:-1]+(3, 3), complex)
    result[..., axis, :] += gradient/2
    result[..., :, axis] += gradient/2
    return result


@lru_cache(maxsize=16)
def field_nodes(order, cap_order, cap, axis=-1, side=0):
    face = None if axis < 0 else (axis, side)
    points, weights = domain_nodes(CAP if cap else FOLD, order, face,
                                    cap_order if cap else None)
    t, r, y = points.T
    if cap:
        _, gradient, hessian = join.source_hessian(-1j*t, r, y)
    else:
        _, gradient, hessian = ward.causal_jet((t, r, y), .3)
    tensor = hessian if face is None else face_tensor(gradient, axis)
    inverse = 1/ward.metric(r)
    tensor = tensor*ward.outer(inverse, inverse)
    if cap and axis == 0:
        tensor *= 1j
    return points, weights*r, tensor


def contract(coefficients, geometry, a, b):
    """Contract the raw bitensor with symmetric contravariant tensors."""
    _, p, q, mixed, gx, gy = geometry
    trace_a = np.sum(np.diagonal(a, axis1=-2, axis2=-1)*gx, axis=-1)
    trace_b = np.sum(np.diagonal(b, axis1=-2, axis2=-1)*gy, axis=-1)
    ap, bq = np.einsum('...ij,...j->...i', a, p), np.einsum('...ij,...j->...i', b, q)
    pap, qbq = np.sum(p*ap, axis=-1), np.sum(q*bq, axis=-1)
    cross = np.einsum('...ij,...ia,...jb,...ab->...', a, mixed, mixed, b, optimize=True)
    structures = (trace_a*trace_b, pap*qbq, 2*cross,
                  trace_a*qbq+trace_b*pap,
                  4*np.einsum('...i,...ia,...a->...', ap, mixed, bq))
    return sum(c*s for c, s in zip(coefficients, structures))


def pair_chunk(task):
    order, cap_order, outer_face, inner_face, start, stop = task
    ax, sx = outer_face
    ay, sy = inner_face
    xp, xw, a = field_nodes(order, cap_order, False, ax, sx)
    yp, yw, b = field_nodes(order, cap_order, True, ay, sy)
    result = 0j
    cap_points = (-1j*yp[:, 0], yp[:, 1], yp[:, 2])
    for index in range(start, min(stop, len(xp))):
        geometry = join.invariant_geometry(cap_points, 0, tuple(xp[index]), euclidean_cap=True)
        z = geometry[0]
        coefficients = kernel.raw_coefficients(z, *kernel.closed_derivatives((1+z)/2))
        result += xw[index]*np.dot(yw, contract(coefficients, geometry, a[index], b))
    return outer_face, inner_face, result


def run_case(order, cap_order, workers=32):
    faces = [(axis, side) for axis in range(3) for side in range(2)]
    pairs = [((-1, 0), (-1, 0))]+[(a, b) for a in faces for b in faces]
    tasks = []
    for a, b in pairs:
        size = len(field_nodes(order, cap_order, False, *a)[0])
        chunk = max(1, (size+31)//32)
        tasks.extend((order, cap_order, a, b, start, start+chunk) for start in range(0, size, chunk))
    values = {pair: 0j for pair in pairs}
    with ProcessPoolExecutor(max_workers=min(workers, len(tasks))) as pool:
        for a, b, result in pool.map(pair_chunk, tasks):
            values[a, b] += result
    volume = values.pop(((-1, 0), (-1, 0)))
    boundary = sum(values.values())
    cap_time = sum(v for (a, b), v in values.items() if b[0] == 0)
    fold_time = sum(v for (a, b), v in values.items() if a[0] == 0)
    scale = max(abs(volume), 1e-12)
    pair = lambda v: [float(v.real), float(v.imag)]
    return dict(order=order, cap_order=cap_order, volume=pair(volume), boundary=pair(boundary),
                face_pairs={f'{a[0]}:{a[1]}|{b[0]}:{b[1]}': pair(v) for (a, b), v in values.items()},
                relative_error=float(abs(volume-boundary)/scale),
                omit_cap_time_error=float(abs(volume-(boundary-cap_time))/scale),
                omit_fold_time_error=float(abs(volume-(boundary-fold_time))/scale),
                wrong_cap_wick_error=float(abs(volume-(boundary-cap_time+cap_time/1j))/scale))


def local_controls():
    rows = []
    a = np.array([[.3, .1, -.4], [.1, .7, .2], [-.4, .2, -.6]])
    b = np.array([[.4, -.2, .6], [-.2, -.1, .3], [.6, .3, .5]])
    for tau, r, y in ((.6, 1.5, -.2), (1.2, 1.8, .3), (4.9, 2., .1)):
        geometry = join.invariant_geometry((np.array(-1j*tau), np.array(r), np.array(y)),
                                            0, (.2, 1.6, .1), euclidean_cap=True)
        z = geometry[0]
        coefficients = kernel.raw_coefficients(z, *kernel.closed_derivatives((1+z)/2))
        explicit = sum((1 if i == j else 2)*a[i, j]*np.sum(kernel.raw_tensor(coefficients, geometry, (i, j))*b)
                       for i, j in join.LEGS)
        collapsed = contract(coefficients, geometry, a, b)
        rows.append(dict(point=[tau, r, y], relative_error=float(abs(collapsed-explicit)/max(abs(explicit), 1e-12))))
    contacts = []
    with mp.workdps(40):
        for kappa in ('.5', '1', '2'):
            k = mp.mpf(kappa)
            beta = k/mp.sqrt(1+k*k)
            expected = 1-3*beta/2+beta**3/2
            # The transverse scalar integral is exact; integrate positive time independently.
            actual = mp.quad(lambda v: -mp.mpf('1.5')*mp.im((1-(v-1j*k)**2)**(-mp.mpf('2.5'))),
                             [0, .5, 1, 2, 4, 8, mp.inf])
            contacts.append(dict(kappa=float(k), analytic=float(expected), integrated=float(actual),
                                 absolute_error=float(abs(actual-expected))))
    return dict(contractions=rows, diagonal_regulator_contacts=contacts)


def make_report(workers):
    configurations = [(4, 6), (6, 10), (8, 14), (10, 18), (8, 18), (10, 14)]
    rows = []
    for order, cap_order in configurations:
        row = run_case(order, cap_order, workers)
        rows.append(row)
        print(f'order={order} cap_order={cap_order} Ward error={row["relative_error"]:.6g}', flush=True)
    controls = local_controls()
    value = lambda row, name: complex(*row[name])
    delta = lambda a, b, name: abs(value(a, name)-value(b, name))/max(abs(value(b, name)), 1e-12)
    refinements = {name: dict(combined=delta(rows[2], rows[3], name),
                              spatial=delta(rows[4], rows[3], name),
                              cap_time=delta(rows[5], rows[3], name)) for name in ('volume', 'boundary')}
    gates = dict(raw_contraction=all(r['relative_error'] < 1e-12 for r in controls['contractions']),
                 scalar_regulator_counterexample=all(r['absolute_error'] < 1e-12 and r['analytic'] < .5
                                                    for r in controls['diagonal_regulator_contacts']),
                 coarse_failures_retained=all(r['relative_error'] > 1e-4 for r in rows[:2]),
                 double_volume_boundary=rows[3]['relative_error'] < 1e-4,
                 independent_refinements=all(v < 1e-4 for r in refinements.values() for v in r.values()),
                 nonzero_value=abs(value(rows[3], 'volume')) > 1e-5,
                 all_36_faces=len(rows[3]['face_pairs']) == 36,
                 missing_cap_faces_detected=rows[3]['omit_cap_time_error'] > .01,
                 missing_fold_faces_detected=rows[3]['omit_fold_time_error'] > .01,
                 wrong_wick_detected=rows[3]['wrong_cap_wick_error'] > .01)
    paths = ['scripts/holographic_bulk_fold.py', 'tests/test_holographic_bulk_fold.py',
             'docs/holographic_bulk_fold_protocol_20261004.md',
             'docs/holographic_bulk_fold_argument_20261004.md',
             'docs/holographic_bulk_boundary_challenge_20261004.md',
             'scripts/holographic_bulk_global.py', 'scripts/holographic_bulk_join.py',
             'scripts/holographic_bulk_ward.py', 'data/derived/holographic-bulk-boundary-v1/report.json']
    return dict(schema='holographic-bulk-fold-v1', configurations=[list(v) for v in configurations],
                cap=[list(v) for v in CAP], fold=[list(v) for v in FOLD], scalar_regulator=.3,
                scalar_boundary_source=list(ward.SOURCE), quadrature=rows, controls=controls,
                refinements=refinements, gates=gates, all_gates_pass=all(gates.values()),
                provenance={p: join.sha(join.ROOT/p) for p in paths},
                primary_sources=join.exchange.sources(),
                scope=dict(actual_prepared_source=True, original_rindler_coordinates=True,
                           finite_cutoff_subdomains=True, direct_six_dimensional_volume=True,
                           full_cap_spatial_exhaustion=False, regulator_removed=False,
                           full_modular_integral=False, selected_diagram=False,
                           renormalized_entropy=False, full_order_G=False, new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--order', type=int, default=4)
    parser.add_argument('--cap-order', type=int, default=6)
    parser.add_argument('--workers', type=int, default=min(32, os.cpu_count() or 1))
    parser.add_argument('--report', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.order < 2 or args.cap_order < 2 or not 1 <= args.workers <= 32:
        parser.error('Require orders >=2 and workers in[1,32]')
    if args.report or args.verify:
        report = make_report(args.workers)
        if args.verify:
            join.verify_report(json.loads(OUT.read_text()), report)
            print('Finite fold report replay passed')
        else:
            OUT.parent.mkdir(parents=True, exist_ok=True)
            with OUT.open('x') as handle:
                json.dump(report, handle, indent=2, sort_keys=True)
                handle.write('\n')
            print(OUT)
        print(json.dumps(report['gates'], indent=2))
        if not report['all_gates_pass']:
            raise SystemExit('Frozen finite-fold gate failed; report retained')
    else:
        print(json.dumps(run_case(args.order, args.cap_order, args.workers), indent=2))


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Actual-probe causal projector tensor and finite six-face Ward identity."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json

import mpmath as mp
import numpy as np
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
import holographic_bulk_compact_pair as probe
import holographic_bulk_join as join
import holographic_bulk_ward as ward
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-causal-projector-v1/report.json'
BOX = ((.06, .12), (1.93, 1.97), (.49, .51))
OBSERVATION = (0., 1.95, .5)
LEGS = ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2))
GRIDS = ((12, 384), (20, 384), (28, 384), (28, 512))


@lru_cache(maxsize=1)
def scalar_functions():
    z = sp.Symbol('Z', real=True)
    f = -(2*z*z-1)/(2*sp.pi*sp.sqrt(1-z*z))
    derivatives = [sp.diff(f, z, n) for n in range(5)]
    residual = sp.simplify((z*z-1)*derivatives[2]+3*z*derivatives[1]-3*f)
    return str(residual), sp.lambdify(z, derivatives, 'numpy', cse=True)


def geometry(point, observation=OBSERVATION):
    values = tuple(np.asarray(v).real for v in join.invariant_geometry(
        point, 0., observation, euclidean_cap=True))
    if np.any(values[0] <= -1) or np.any(values[0] >= 1):
        raise ValueError('Require separated first-branch timelike points')
    if np.any(np.asarray(point[0]) <= observation[0]):
        raise ValueError('This branch convention requires the observation to be earlier')
    return values


def tensor_and_face(geo, leg):
    z, dx, dy, mixed, gx, gy = geo
    c0, c1, c2, c3, c4 = scalar_functions()[1](z)
    a, b = leg
    xa, xb = dx[..., a], dx[..., b]
    ma, mb = mixed[..., a, :], mixed[..., b, :]
    gab = gx[a] if a == b else 0.
    gyy = gy[..., :, None]*np.eye(3)
    yy = ward.outer(dy, dy)
    tensor = (c4*xa*xb)[..., None, None]*yy
    tensor += c3[..., None, None]*(xa[..., None, None]*(ward.outer(mb, dy)+ward.outer(dy, mb))
        +xb[..., None, None]*(ward.outer(ma, dy)+ward.outer(dy, ma)))
    tensor += c2[..., None, None]*(ward.outer(ma, mb)+ward.outer(mb, ma))
    tensor += (gab*(z*c3+c2))[..., None, None]*yy
    tensor += ((z*c3+c2)*xa*xb)[..., None, None]*gyy
    tensor += (gab*(z*z*c2-z*c1+c0))[..., None, None]*gyy
    face = ((c3*xa*xb+gab*z*c2)[..., None]*dy
            +c2[..., None]*(ma*xb[..., None]+xa[..., None]*mb))
    return tensor, face


def quadrature(order, axis=None, side=None):
    x, w = np.polynomial.legendre.leggauss(order)
    nodes, weights = [], []
    for i, (lo, hi) in enumerate(BOX):
        if i == axis:
            nodes.append(np.array([BOX[i][side]]))
            weights.append(np.array([-1. if side == 0 else 1.]))
        else:
            nodes.append((lo+hi)/2+(hi-lo)*x/2)
            weights.append((hi-lo)*w/2)
    points = np.stack(np.meshgrid(*nodes, indexing='ij'), axis=-1).reshape(-1, 3)
    measure = np.prod(np.stack(np.meshgrid(*weights, indexing='ij'), axis=-1), axis=-1).ravel()
    return points, measure


def integral(order, source_order, axis=None, side=None):
    points, weights = quadrature(order, axis, side)
    total = np.zeros(6)
    minimum, maximum = 1., -1.
    for start in range(0, len(points), 128):
        sl = slice(start, start+128)
        p = points[sl]
        geo = geometry(p.T)
        minimum, maximum = min(minimum, float(np.min(geo[0]))), max(maximum, float(np.max(geo[0])))
        _, _, h = probe.rindler_jet(p.T, source_order)
        inv = 1/ward.metric(p[:, 1])
        raised = h*ward.outer(inv, inv)
        for n, leg in enumerate(LEGS):
            tensor, face = tensor_and_face(geo, leg)
            value = (np.sum(raised*tensor, axis=(-2, -1)) if axis is None
                     else np.sum(raised[:, axis, :]*face, axis=-1))
            total[n] += np.dot(weights[sl]*p[:, 1], value)
    return total, (minimum, maximum)


def relative(a, b):
    return float(np.linalg.norm(np.asarray(a)-b)/max(1e-20, np.linalg.norm(b)))


def case(grid):
    order, source_order = grid
    bulk, interval = integral(order, source_order)
    faces = [integral(order, source_order, axis, side)[0] for axis in range(3) for side in range(2)]
    total = np.sum(faces, axis=0)
    inv = 1/ward.metric(np.asarray(OBSERVATION[1]))
    trace = inv[0]*bulk[0]+inv[1]*bulk[3]+inv[2]*bulk[5]
    alpha = 3/(16*np.pi*np.sqrt(2))
    return dict(order=order, source_order=source_order, invariant_range=list(interval),
        bulk=bulk.tolist(), faces=[f.tolist() for f in faces], boundary_sum=total.tolist(),
        relative_error=relative(total, bulk), normalized_trace=float(abs(trace)/np.linalg.norm(bulk)),
        einstein_projector_paired=(alpha*bulk/4).tolist(),
        double_einstein_inverse_paired=(alpha*bulk/8).tolist(),
        negative_controls=dict(no_initial_face=relative(total-faces[0], bulk),
            no_spatial_faces=relative(faces[0]+faces[1], bulk)))


def coordinate_control(leg_x, leg_y):
    a, b = leg_x
    c, d = leg_y
    point = (.09, 1.952, .503)
    tensor = tensor_and_face(geometry(point), leg_x)[0]
    actual = float(tensor[c, d])
    with mp.workdps(55):
        args = tuple(mp.mpf(str(v)) for v in OBSERVATION+point)
        def scalar(*p):
            tx, rx, yx, ty, ry, yy = p
            z = rx*ry*mp.cosh(yx-yy)-mp.sqrt(rx*rx-1)*mp.sqrt(ry*ry-1)*mp.cosh(tx-ty)
            return -(2*z*z-1)/(2*mp.pi*mp.sqrt(1-z*z))
        @lru_cache(maxsize=None)
        def derivative(indices):
            orders = tuple(indices.count(i) for i in range(6))
            return mp.diff(scalar, args, orders)
        cx, cy = ward.connection(args[1]), ward.connection(args[4])
        gx = (-(args[1]**2-1), 1/(args[1]**2-1), args[1]**2)
        gy = (-(args[4]**2-1), 1/(args[4]**2-1), args[4]**2)
        def hy(prefix):
            answer = derivative(tuple(sorted(prefix+(c+3, d+3))))
            for e in range(3):
                answer -= cy.get((e, c, d), 0)*derivative(tuple(sorted(prefix+(e+3,))))
            if c == d:
                answer -= gy[c]*derivative(tuple(sorted(prefix)))
            return answer
        expected = hy((a, b))-sum(cx.get((e, a, b), 0)*hy((e,)) for e in range(3))
        if a == b:
            expected -= gx[a]*hy(())
    return dict(leg_x=list(leg_x), leg_y=list(leg_y), actual=actual,
                expected=float(expected), relative_error=float(abs(actual/expected-1)))


def bank_controls():
    rows = []
    with mp.workdps(45):
        for z in (.2, .6, .99):
            theta = mp.acos(mp.mpf(str(z)))
            values = []
            for epsilon in ('1e-8', '1e-10'):
                d = mp.mpf(epsilon)-1j*theta
                g = mp.exp(-2*d)/(4*mp.pi*mp.sinh(d))
                values.append(float((1j*(g-mp.conj(g))).real))
            target = float(scalar_functions()[1](np.asarray(z))[0])
            rows.append(dict(z=z, values=values, target=target, relative_error=abs(values[-1]/target-1)))
    return rows


def make_report(workers=4):
    if not 1 <= workers <= 4:
        raise ValueError('Require1to4 workers')
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(case, GRIDS))
    controls = [coordinate_control(x, y) for x, y in
                (((0, 0), (1, 2)), ((0, 1), (0, 2)), ((2, 2), (1, 1)), ((1, 1), (0, 0)))]
    banks = bank_controls()
    refinements = dict(quadrature=relative(rows[1]['bulk'], rows[2]['bulk']),
                       source=relative(rows[2]['bulk'], rows[3]['bulk']))
    gates = dict(scalar_equation=scalar_functions()[0] == '0',
        coordinate_tensor=all(r['relative_error'] < 1e-10 for r in controls),
        causal_bank=all(r['relative_error'] < 1e-7 for r in banks),
        six_face_identity=all(r['relative_error'] < 1e-7 for r in rows),
        refinements=max(refinements.values()) < 1e-7,
        observation_trace=all(r['normalized_trace'] < 1e-9 for r in rows),
        separated_branch=all(-1 < r['invariant_range'][0] < r['invariant_range'][1] < 1 for r in rows),
        nonzero_constraint_row=bool(np.linalg.norm(rows[-1]['einstein_projector_paired'][:3]) > 1e-8))
    paths = ['scripts/holographic_bulk_causal_projector.py', 'tests/test_holographic_bulk_causal_projector.py',
        'docs/holographic_bulk_causal_projector_protocol_20261004.md',
        'scripts/holographic_bulk_compact_pair.py', 'scripts/holographic_bulk_join.py',
        'scripts/holographic_bulk_ward.py', 'scripts/holographic_report_replay.py',
        'docs/holographic_bulk_covariance_review_20261004.md',
        'data/derived/holographic-bulk-inverse-v1/hep-th-9902042v1.txt',
        'data/derived/holographic-model-audit-v1/2512.11754v2.txt']
    return dict(schema='holographic-bulk-causal-projector-v1', box=[list(b) for b in BOX], observation=list(OBSERVATION),
        coordinate_order='T,rho,Y', leg_order=[list(leg) for leg in LEGS], face_order=['Tlo','Thi','rholo','rhohi','Ylo','Yhi'],
        rows=rows, coordinate_controls=controls, bank_controls=banks, refinements=refinements,
        gates=gates, all_gates_pass=all(gates.values()), provenance={p:sha(ROOT/p) for p in paths},
        scope=dict(actual_unprojected_source=True, actual_original_fold_subregion=True,
            separated_causal_projector_einstein_projection=True, initial_endpoint_contact=False,
            full_time_window=False, full_mixed_response=False, physical_cut=False,
            selected_diagram_value=False, full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=4)
    args = parser.parse_args()
    report = make_report(args.workers)
    serialized = json.dumps(report, indent=2, sort_keys=True)+'\n'
    verify(report, json.loads(serialized))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full causal projector face replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(serialized)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__ == '__main__':
    main()

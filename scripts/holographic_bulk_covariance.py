#!/usr/bin/env python3
"""Audit whether the frozen TT inverse is a homogeneous Einstein bisolution."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import mpmath as mp

import holographic_bulk_inverse as inverse
from holographic_report_replay import verify

ROOT = inverse.ROOT
OUT = ROOT/'data/derived/holographic-bulk-covariance-v1/report.json'
PROTOCOL = ROOT/'docs/holographic_bulk_covariance_protocol_20261004.md'
LEGS = ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2))
SOURCE_DEPTH = '.6'


def point_values(point):
    p = tuple(map(mp.mpf, point))
    if len(p) != 3 or not all(mp.isfinite(v) for v in p) or p[0] <= 0:
        raise ValueError('Require a finite Poincare point with z>0')
    return p


def connections(z):
    matrices = []
    for i in range(3):
        matrices.append(mp.matrix(3, 3))
        for c in range(3):
            for a in range(3):
                matrices[i][c, a] = (
                    -int(c == i and a == 0)-int(c == a and i == 0)
                    +int(i == a and c == 0))/z
    return matrices


def jets(field, point):
    p = point_values(point)
    first, second = [], []
    for i in range(3):
        def along(v, axis=i):
            q = list(p)
            q[axis] = v
            return field(tuple(q))
        first.append(mp.diff(along, p[i]))
        second.append(mp.diff(along, p[i], 2))
    return field(p), first, second


def laplacian_connection(point, value, first, second):
    z = point_values(point)[0]
    gamma = connections(z)
    covariant = [first[i]-gamma[i].T*value-value*gamma[i] for i in range(3)]
    result = mp.zeros(3)
    for i in range(3):
        dgamma = -gamma[i]/z if i == 0 else mp.zeros(3)
        term = (second[i]-dgamma.T*value-value*dgamma
                -gamma[i].T*first[i]-first[i]*gamma[i]
                -gamma[i].T*covariant[i]-covariant[i]*gamma[i])
        for m in range(3):
            term -= gamma[i][m, i]*covariant[m]
        result += term
    return z*z*result


def laplacian_reduced(point, value, first, second):
    z = point_values(point)[0]
    result = z*z*sum(second, mp.zeros(3))+3*z*first[0]
    # C_i generates rotation in the radial/tangential coordinate plane.
    for i in (1, 2):
        c = mp.zeros(3)
        c[0, i], c[i, 0] = 1, -1
        result += (2*z*(c*first[i]-first[i]*c)
                   +c*c*value-2*c*value*c+value*c*c)
    return result


def divergence(point, value, first):
    z = point_values(point)[0]
    gamma = connections(z)
    result = mp.zeros(3, 1)
    for i in range(3):
        derivative = first[i]-gamma[i].T*value-value*gamma[i]
        for b in range(3):
            result[b] += z*z*derivative[i, b]
    return result


def norm(value):
    return inverse.frobenius(value)


def packed(value):
    return [[float(value[i, j]) for j in range(value.cols)]
            for i in range(value.rows)]


def scalar_hessian(point):
    z, x, y = point_values(point)
    r2 = z*z+x*x+y*y
    f = (z/r2)**3
    n = mp.matrix([1/z-2*z/r2, -2*x/r2, -2*y/r2])
    return 4*f*(3*n*n.T-mp.eye(3)/z**2)


def controls():
    p = tuple(map(mp.mpf, ('.8', '.3', '-.2')))
    fields = (
        ('metric', lambda q: mp.eye(3)/q[0]**2, lambda h: mp.zeros(3)),
        ('homogeneous_TT', lambda q: mp.diag([0, 1, -1]), lambda h: -2*h),
        ('normalizable_H', lambda q: mp.diag([8*q[0], -4*q[0], -4*q[0]]),
         lambda h: -3*h),
        ('offaxis_H', scalar_hessian, lambda h: -3*h),
        ('generic', lambda q: mp.matrix([
            [q[0]*q[1], mp.exp(q[2]), q[1]**2],
            [mp.exp(q[2]), q[0]**3+q[2], q[0]*q[1]*q[2]],
            [q[1]**2, q[0]*q[1]*q[2], mp.sin(q[0]+q[1])]]), None),
    )
    rows = []
    for name, field, target in fields:
        h, dh, ddh = jets(field, p)
        a, b = laplacian_connection(p, h, dh, ddh), laplacian_reduced(p, h, dh, ddh)
        scale = max(norm(h), norm(a))
        row = dict(name=name, operator_form_relative_error=float(norm(a-b)/scale))
        if target is not None:
            row['analytic_relative_error'] = float(norm(a-target(h))/scale)
        rows.append(row)
    return rows


def evaluate(point, leg, digits):
    with mp.workdps(digits):
        p = point_values(point)
        field = lambda q: inverse.kernel_radial_leg(q, SOURCE_DEPTH, leg=leg)
        h, dh, ddh = jets(field, p)
        box = laplacian_connection(p, h, dh, ddh)
        alternative = laplacian_reduced(p, h, dh, ddh)
        residual = -box-2*h
        scale = norm(h)
        return dict(value=h, residual=residual,
                    operator_form_error=norm(box-alternative)/max(scale, norm(box)),
                    trace_error=abs(sum(h[i, i] for i in range(3)))/scale,
                    divergence_error=norm(divergence(p, h, dh))/(p[0]*scale))


def case(task):
    point, leg = task
    low = evaluate(point, leg, 55)
    high = evaluate(point, leg, 80)
    with mp.workdps(80):
        scale = max(norm(high['value']), norm(high['residual']))
        ratio = norm(high['residual'])/norm(high['value'])
        return dict(point=list(point), source_depth=SOURCE_DEPTH, source_leg=list(leg),
                    value=packed(high['value']), residual=packed(high['residual']),
                    residual_to_kernel_norm=float(ratio),
                    nonzero_resolved=bool(ratio > mp.mpf('1e-20')),
                    precision_relative_error=float(max(norm(low['value']-high['value']),
                        norm(low['residual']-high['residual']))/scale),
                    operator_form_relative_error=float(high['operator_form_error']),
                    trace_relative_error=float(high['trace_error']),
                    divergence_relative_error=float(high['divergence_error']))


def make_report(workers=8):
    if not 1 <= workers <= 32:
        raise ValueError('Require 1 to 32 workers')
    for path, digest in inverse.RECEIPTS.items():
        if inverse.sha(ROOT/path) != digest:
            raise ValueError('Primary receipt mismatch: '+path)
    tasks = [(p, leg) for p in inverse.POINTS for leg in LEGS]
    if workers == 1:
        rows = list(map(case, tasks))
    else:
        with ProcessPoolExecutor(max_workers=min(workers, len(tasks))) as pool:
            rows = list(pool.map(case, tasks))
    with mp.workdps(60):
        checked = controls()
    gates = dict(
        analytic_controls=all(r.get('analytic_relative_error', 0) < 1e-30 for r in checked),
        operator_controls=all(r['operator_form_relative_error'] < 1e-30 for r in checked),
        tensor_operator_forms=all(r['operator_form_relative_error'] < 1e-30 for r in rows),
        precision=all(r['precision_relative_error'] < 1e-30 for r in rows),
        trace=all(r['trace_relative_error'] < 1e-30 for r in rows),
        transverse=all(r['divergence_relative_error'] < 1e-30 for r in rows),
    )
    inputs = (PROTOCOL, ROOT/'scripts/holographic_bulk_covariance.py',
              ROOT/'tests/test_holographic_bulk_covariance.py',
              ROOT/'scripts/holographic_bulk_inverse.py',
              ROOT/'scripts/holographic_report_replay.py',
              ROOT/'docs/holographic_bulk_inverse_projector_review_20261004.md',
              ROOT/'data/derived/holographic-bulk-inverse-v1/report.json',
              ROOT/'data/derived/holographic-model-audit-v1/2512.11754v2.txt')
    return dict(schema='holographic-bulk-covariance-v1',
                provenance={str(p.relative_to(ROOT)): inverse.sha(p) for p in inputs},
                primary_receipts=inverse.RECEIPTS,
                conventions=dict(metric='delta_ab/z^2', L='-Box-2', kernel='complete TT inverse',
                                 source='(0.6,0,0)', precision_digits=[55, 80]),
                controls=checked, cases=rows, gates=gates, all_gates_pass=all(gates.values()),
                literal_homogeneous_identification_rejected=all(gates.values())
                    and any(r['nonzero_resolved'] for r in rows),
                scope=dict(separated_euclidean_tensor=True, certified_rounding=False,
                           lorentzian_projector_discontinuity=False, physical_quotient=False,
                           completed_cut=False, selected_diagram=False, full_order_G=False,
                           paper_refuted=False, new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=str, default=str(OUT))
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=8)
    args = parser.parse_args()
    from pathlib import Path
    path = Path(args.report)
    report = make_report(args.workers)
    serialized = json.dumps(report, indent=2, sort_keys=True, allow_nan=False)+'\n'
    verify(report, json.loads(serialized))
    if args.verify:
        verify(json.loads(path.read_text()), report)
        print('Covariance report replay passed')
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('x') as handle:
            handle.write(serialized)
        print(path)
    print(json.dumps(report['gates'], indent=2))
    print('Literal homogeneous identification rejected:',
          report['literal_homogeneous_identification_rejected'])
    if not report['all_gates_pass']:
        raise SystemExit('Covariance qualification failed; report retained')


if __name__ == '__main__':
    main()

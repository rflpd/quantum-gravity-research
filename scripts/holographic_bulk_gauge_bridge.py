#!/usr/bin/env python3
"""Conserved graviton kernel, its AdS3 limit, and finite boundary gauge terms."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp

import holographic_bulk_boundary as boundary
import holographic_bulk_compact_pair as compact
import holographic_bulk_covariance as covariance
import holographic_bulk_fold as fold
import holographic_bulk_global as kernel
from holographic_report_replay import verify

join, ward = kernel.join, kernel.ward
ROOT = join.ROOT
OUT = ROOT/'data/derived/holographic-bulk-gauge-bridge-v1/report.json'
CAP = ((.6, .8), (2.3, 2.5), (.2, .4))
FOLD = compact.BOX
CONFIGURATIONS = ((12, 4, 128, 64), (20, 6, 128, 64), (28, 8, 128, 64),
                  (20, 8, 256, 64), (28, 6, 256, 64), (28, 8, 256, 64),
                  (28, 8, 256, 96))
POINTS = ('1.2', '2', '5', '.3+.2j', '-1.4+.2j')


def parse_complex(value):
    if isinstance(value, str) and 'j' in value:
        return mp.mpc(complex(value))
    return mp.mpf(value)


def raw_mp(z):
    x = (1+z)/2
    return kernel.raw_coefficients(z, *(mp.diff(boundary.closed_mp, x, k) for k in range(3)))


def scalars_mp(z):
    x = (1+z)/2
    s = 2*mp.sqrt(x)*mp.sqrt(x-1)
    g0 = (z/s-1)/(4*mp.pi)
    g3 = (z-s)**2/(4*mp.pi*s)
    return g0, g3, -z*z*g0


def a_mp(z):
    return raw_mp(z)[2]-scalars_mp(z)[0]/2


def potential_mp(z):
    raw = raw_mp(z)
    g0, g3, h = scalars_mp(z)
    return a_mp(z), raw[4]-mp.diff(a_mp, z)/2, (raw[0]-g3/2-h)/(2*z)


@lru_cache(maxsize=1)
def functions():
    z, s, ell = sp.symbols('Z S ell')
    x, v, small_s = (1+z)/2, (z*z-1)/4, s/2
    g = (3*(2*x-3)/(32*sp.pi*x*x*small_s)-3*(4*v+3)/(64*sp.pi*v*v)
         +9*z*ell/(64*sp.pi*small_s**5))
    derivative = lambda f: sp.diff(f, z)+z/s*sp.diff(f, s)+sp.diff(f, ell)/(2*s)
    raw = kernel.raw_coefficients(z, g, 2*derivative(g), 4*derivative(derivative(g)))
    g0, g3 = (z/s-1)/(4*sp.pi), (z-s)**2/(4*sp.pi*s)
    h = -z*z*g0
    a = raw[2]-g0/2
    b = raw[4]-derivative(a)/2
    c = (raw[0]-g3/2-h)/(2*z)
    return sp.lambdify((z, s, ell), (*raw, g0, g3, h, a, b, c), 'numpy', cse=True)


def values(z):
    z = np.asarray(z, complex)
    x = (1+z)/2
    first, second = np.sqrt(x), np.sqrt(x-1)
    return functions()(z, 2*first*second, np.log(first+second))


def geometry_mp(x, y):
    z, u, v = x
    e, b, c = y
    du, dv = u-b, v-c
    rr = du*du+dv*dv
    zz = (z*z+e*e+rr)/(2*z*e)
    p = mp.matrix([(z*z-e*e-rr)/(2*z*z*e), du/(z*e), dv/(z*e)])
    q = mp.matrix([(e*e-z*z-rr)/(2*z*e*e), -du/(z*e), -dv/(z*e)])
    mixed = mp.matrix([[-(z*z+e*e-rr)/(2*z*z*e*e), du/(z*z*e), dv/(z*z*e)],
                       [-du/(z*e*e), -1/(z*e), 0], [-dv/(z*e*e), 0, -1/(z*e)]])
    return zz, p, q, mixed, mp.eye(3)/z**2, mp.eye(3)/e**2


def gauge_vector_mp(x, y, leg):
    z, p, q, mixed, _, gy = geometry_mp(x, y)
    a, b, c = potential_mp(z)
    i, j = leg
    return a*(mixed[:, i]*q[j]+mixed[:, j]*q[i])/2+b*p*q[i]*q[j]+c*p*gy[i, j]


def gauge_component_mp(x, y, ab, cd):
    def derivative_leg(first, second, own, other):
        def along(v, axis):
            p = list(first)
            p[axis] = v
            return gauge_vector_mp(p, second, other)
        i, j = own
        ordinary = (mp.diff(lambda v: along(v, i)[j], first[i])
                    +mp.diff(lambda v: along(v, j)[i], first[j]))/2
        gamma = covariance.connections(first[0])
        vector = gauge_vector_mp(first, second, other)
        return ordinary-sum(gamma[i][k, j]*vector[k] for k in range(3))
    return derivative_leg(x, y, ab, cd)+derivative_leg(y, x, cd, ab)


def raw_component(coefficients, geometry, ab, cd):
    _, p, q, mixed, gx, gy = geometry
    a, b = ab
    c, d = cd
    structures = (gx[a, b]*gy[c, d], p[a]*p[b]*q[c]*q[d],
                  mixed[a, c]*mixed[b, d]+mixed[a, d]*mixed[b, c],
                  gx[a, b]*q[c]*q[d]+p[a]*p[b]*gy[c, d],
                  p[b]*(mixed[a, c]*q[d]+mixed[a, d]*q[c])
                  +p[a]*(mixed[b, c]*q[d]+mixed[b, d]*q[c]))
    return sum(u*v for u, v in zip(coefficients, structures))


def local_controls():
    rows = []
    with mp.workdps(55):
        for label in POINTS:
            z = parse_complex(label)
            raw = raw_mp(z)
            g0, g3, h = scalars_mp(z)
            a, b, c = potential_mp(z)
            expected = (raw[0]-g3/2-h, raw[1], raw[2]-g0/2, raw[3], raw[4])
            actual = (2*z*c, 2*mp.diff(lambda v: potential_mp(v)[1], z), a,
                      a+z*b+mp.diff(lambda v: potential_mp(v)[2], z), mp.diff(a_mp, z)/2+b)
            scale = max(map(abs, expected))
            numeric = values(complex(z))
            truth = (*raw, g0, g3, h, a, b, c)
            vector_error = max(abs(mp.mpc(complex(n))-t)/max(abs(t), mp.mpf('1e-20'))
                               for n, t in zip(numeric, truth))
            naive_defect = 1/(8*mp.pi*z*z)
            naive_c = lambda v: potential_mp(v)[2]-1/(8*mp.pi*v)
            computed_defect = a+z*b+mp.diff(naive_c, z)-raw[3]
            rows.append(dict(point=label, relative_error=float(max(abs(a-b) for a, b in zip(actual, expected))/scale),
                             vectorized_relative_error=float(vector_error),
                             naive_defect=compact.pack(complex(naive_defect)),
                             naive_defect_relative_error=float(abs(computed_defect/naive_defect-1))))
        x, y = tuple(map(mp.mpf, ('.8', '.3', '-.2'))), tuple(map(mp.mpf, ('.6', '0', '0')))
        geometry = geometry_mp(x, y)
        raw, (g0, g3, h) = raw_mp(geometry[0]), scalars_mp(geometry[0])
        difference = (raw[0]-g3/2-h, raw[1], raw[2]-g0/2, raw[3], raw[4])
        components = []
        for ab, cd in (((0, 0), (0, 0)), ((0, 1), (0, 2)), ((1, 2), (1, 1)), ((2, 2), (1, 2))):
            target = raw_component(difference, geometry, ab, cd)
            actual = gauge_component_mp(x, y, ab, cd)
            components.append(dict(ab=list(ab), cd=list(cd), value=float(target),
                                   relative_error=float(abs(actual-target)/max(abs(target), mp.mpf('1e-20')))))
    return dict(coefficients=rows, coordinate_components=components)


def dimension_control():
    rows = []
    with mp.workdps(60):
        for z in map(mp.mpf, ('1.2', '2', '5')):
            _, _, target = scalars_mp(z)
            series = []
            for eps in map(mp.mpf, ('.1', '.01', '.001', '.0001')):
                d = 2+eps
                normalization = mp.gamma((d+1)/2)/(2*mp.pi**((d+1)/2))
                integrals = [mp.betainc((d-k)/2, (1-d)/2, 0, 1/z**2)/2 for k in range(3)]
                g, first = normalization*integrals[0], normalization*(integrals[1]-z*integrals[0])
                second = normalization*(integrals[2]-2*z*integrals[1]+z*z*integrals[0])/2
                retained = -2*(d-2)*second/(d-1)
                h = (z*first-g)/(d-1)+retained
                series.append(dict(epsilon=str(eps), core=float(h), retained_constant=float(retained),
                                   relative_error=float(abs(h/target-1))))
            rows.append(dict(z=float(z), target=float(target), series=series,
                             missed_constant=-1/(4*np.pi)))
    return rows


@lru_cache(maxsize=128)
def field_nodes(config, cap, face=(-1, 0)):
    order, cap_order, source_order, prepared_order = config
    points, weights = fold.domain_nodes(CAP if cap else FOLD, cap_order if cap else order,
                                       None if face[0] < 0 else face)
    fields = []
    for start in range(0, len(points), 128):
        t, r, y = points[start:start+128].T
        hessian = (join.source_hessian(-1j*t, r, y, prepared_order)[2] if cap
                   else compact.rindler_jet((t, r, y), source_order)[2])
        inverse = 1/ward.metric(r)
        fields.append(hessian*ward.outer(inverse, inverse))
    return points, weights*points[:, 1], np.concatenate(fields)


def flux(geometry, outer, inner, potential, axis, on_cap):
    _, p, q, mixed, gx, gy = geometry
    a, b, c = potential
    if on_cap:
        bq = np.einsum('...ij,...j->...i', inner, q)
        trace = np.sum(np.diagonal(inner, axis1=-2, axis2=-1)*gy, axis=-1)
        vector = a[..., None]*np.einsum('...ij,...j->...i', mixed, bq)
        vector += p*(b*np.sum(q*bq, axis=-1)+c*trace)[..., None]
        return np.sum(outer[axis, :]*vector, axis=-1)*(1j if axis == 0 else 1)
    ap = np.einsum('ij,...j->...i', outer, p)
    trace = np.sum(np.diag(outer)*gx)
    vector = a[..., None]*np.einsum('...ij,...i->...j', mixed, ap)
    vector += q*(b*np.sum(p*ap, axis=-1)+c*trace)[..., None]
    return np.sum(inner[..., axis, :]*vector, axis=-1)


def chunk(task):
    config, cap_face, fold_face, start, stop = task
    xp, xw, a = field_nodes(config, True, cap_face)
    yp, yw, b = field_nodes(config, False, fold_face)
    volume = cap_face[0] < 0 and fold_face[0] < 0
    result = np.zeros(2 if volume else 1, complex)
    for index in range(start, min(stop, len(xp))):
        tau, rx, yx = xp[index]
        geometry = join.invariant_geometry(tuple(yp.T), 0, (-1j*tau, rx, yx), euclidean_cap=True)
        data = values(geometry[0])
        if volume:
            raw = (data[0]-data[6]/2, *data[1:5])
            core = (data[7], 0, data[5]/2, 0, 0)
            result[0] += xw[index]*np.dot(yw, fold.contract(raw, geometry, a[index], b))
            result[1] += xw[index]*np.dot(yw, fold.contract(core, geometry, a[index], b))
        else:
            axis = cap_face[0] if cap_face[0] >= 0 else fold_face[0]
            density = flux(geometry, a[index], b, data[8:11], axis, cap_face[0] >= 0)
            result[0] += xw[index]*np.dot(yw, density)
    return cap_face, fold_face, result


def run_case(config, workers=28):
    if not 1 <= workers <= 28:
        raise ValueError('Require 1 to 28 parent workers')
    functions()
    interior = (-1, 0)
    faces = [(a, s) for a in range(3) for s in range(2)]
    regions = [(interior, interior)]+[(f, interior) for f in faces]+[(interior, f) for f in faces]
    tasks = []
    for ca, fo in regions:
        size = len(field_nodes(config, True, ca)[0])
        field_nodes(config, False, fo)
        stride = max(1, (size+workers-1)//workers)
        tasks.extend((config, ca, fo, start, start+stride) for start in range(0, size, stride))
    totals = {p: np.zeros(2 if p == (interior, interior) else 1, complex) for p in regions}
    if workers == 1:
        results = map(chunk, tasks)
        for a, b, value in results:
            totals[a, b] += value
    else:
        with ProcessPoolExecutor(max_workers=workers) as pool:
            for a, b, value in pool.map(chunk, tasks):
                totals[a, b] += value
    full, core = totals.pop((interior, interior))
    difference = full-core
    boundary_sum = sum(v[0] for v in totals.values())
    cap_time = sum(v[0] for (a, b), v in totals.items() if a[0] == 0)
    fold_time = sum(v[0] for (a, b), v in totals.items() if b[0] == 0)
    scale = max(abs(difference), 1e-14)
    return dict(config=list(config), full=compact.pack(full), core=compact.pack(core),
                difference=compact.pack(difference), boundary=compact.pack(boundary_sum),
                faces={f'{a[0]}:{a[1]}|{b[0]}:{b[1]}': compact.pack(v[0]) for (a, b), v in totals.items()},
                relative_error=float(abs(difference-boundary_sum)/scale),
                omit_cap_time_relative_error=float(abs(difference-boundary_sum+cap_time)/scale),
                omit_fold_time_relative_error=float(abs(difference-boundary_sum+fold_time)/scale),
                wrong_cap_wick_relative_error=float(abs(difference-boundary_sum+cap_time-cap_time/1j)/scale),
                relative_change_on_dropping_gauge=float(abs(difference)/max(abs(full), 1e-14)))


def make_report(workers=28):
    receipt_path = ROOT/'data/raw/holographic-exchange-audit-v1/1404.5625v1.receipt.json'
    receipt = json.loads(receipt_path.read_text())
    primary = {'data/raw/holographic-exchange-audit-v1/1404.5625v1.pdf': receipt['sha256'],
               'data/derived/holographic-exchange-audit-v1/1404.5625v1.txt': receipt['text_sha256']}
    primary.update(covariance.inverse.RECEIPTS)
    for path, digest in primary.items():
        if join.sha(ROOT/path) != digest:
            raise ValueError('Primary receipt mismatch: '+path)
    local, dimensional = local_controls(), dimension_control()
    rows = []
    for config in CONFIGURATIONS:
        row = run_case(config, workers)
        rows.append(row)
        print(f'config={config} bridge error={row["relative_error"]:.6g}', flush=True)
    value = lambda r, k: complex(*r[k])
    change = lambda a, b, k: abs(value(rows[a], k)-value(rows[b], k))/max(abs(value(rows[b], k)), 1e-14)
    refinements = {k: dict(fold=change(3, 5, k), cap=change(4, 5, k),
                          advanced_source=change(2, 5, k), prepared_source=change(5, 6, k))
                   for k in ('full', 'core', 'difference', 'boundary')}
    gates = dict(
        coefficient_bridge=all(r['relative_error'] < 1e-35 for r in local['coefficients']),
        coordinate_bridge=all(r['relative_error'] < 1e-35 for r in local['coordinate_components']),
        vectorized_kernel=all(r['vectorized_relative_error'] < 1e-9 for r in local['coefficients']),
        naive_dimension_failure_identified=all(r['naive_defect_relative_error'] < 1e-35 for r in local['coefficients']),
        regulated_dimension_limit=all(r['series'][-1]['relative_error'] < 1e-3 for r in dimensional),
        finite_boundary_identity=rows[-1]['relative_error'] < 1e-4,
        independent_refinements=all(v < 1e-4 for group in refinements.values() for v in group.values()),
    )
    paths = [ROOT/'docs/holographic_bulk_gauge_bridge_protocol_20261004.md',
             ROOT/'scripts/holographic_bulk_gauge_bridge.py', ROOT/'tests/test_holographic_bulk_gauge_bridge.py',
             ROOT/'scripts/holographic_bulk_boundary.py', ROOT/'scripts/holographic_bulk_global.py',
             ROOT/'scripts/holographic_bulk_compact_pair.py', ROOT/'scripts/holographic_bulk_covariance.py',
             ROOT/'scripts/holographic_bulk_fold.py', ROOT/'scripts/holographic_bulk_join.py',
             ROOT/'scripts/holographic_bulk_ward.py', ROOT/'scripts/holographic_report_replay.py', receipt_path,
             ROOT/'data/derived/holographic-model-audit-v1/2512.11754v2.txt']
    return dict(schema='holographic-bulk-gauge-bridge-v1', primary_receipts=primary,
                provenance={str(p.relative_to(ROOT)): join.sha(p) for p in paths},
                cap=[list(v) for v in CAP], fold=[list(v) for v in FOLD],
                local_controls=local, dimension_limit=dimensional, cases=rows, refinements=refinements,
                gates=gates, all_gates_pass=all(gates.values()),
                scope=dict(explicit_separated_gauge_bridge=True, actual_source_finite_regions=True,
                           homogeneous_mode_cut=False, physical_field_identified=False,
                           infinite_contour=False, source_counterterms=False, physical_surface_term=False,
                           full_order_G=False, new_physics=False, certified_rounding=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, default=28)
    parser.add_argument('--report', type=Path, default=OUT)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report(args.workers)
    serialized = json.dumps(report, indent=2, sort_keys=True, allow_nan=False)+'\n'
    verify(report, json.loads(serialized))
    if args.verify:
        verify(json.loads(args.report.read_text()), report)
        print('Gauge bridge replay passed')
    else:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        with args.report.open('x') as handle:
            handle.write(serialized)
        print(args.report)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gauge bridge qualification failed; report retained')


if __name__ == '__main__':
    main()

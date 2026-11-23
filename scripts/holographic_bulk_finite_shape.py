#!/usr/bin/env python3
"""Actual quadratic surface ledger and full metric-pullback checks."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json

import numpy as np
from scipy.integrate import solve_ivp
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
import holographic_bulk_metric as prepared
import holographic_bulk_surface as surface

OUT = ROOT/'data/derived/holographic-bulk-finite-shape-v1/report.json'
K = -3/np.sqrt(2)


def symbolic_metric(p, m):
    a = 1+p*m
    return sp.Matrix([[-m*m/(4*a), (2+p*m)/(4*a), 0],
                      [(2+p*m)/(4*a), -p*p/(4*a), 0], [0, 0, a]])


@lru_cache(maxsize=1)
def geometry_functions():
    p, m, y = coords = sp.symbols('p m y', real=True)
    g = symbolic_metric(p, m)
    inv = g.inv().applyfunc(sp.cancel)
    gamma = [sp.cancel(sum(inv[a, d]*(sp.diff(g[d, c], coords[b])
        + sp.diff(g[d, b], coords[c])-sp.diff(g[b, c], coords[d]))
        for d in range(3))/2) for a in range(3) for b in range(3) for c in range(3)]
    return sp.lambdify((p, m), [g, inv]+[inv.diff(c) for c in coords]+[sp.Matrix(gamma)], 'numpy', cse=True)


def geometry(p, m):
    if not np.isfinite(p+m) or 1+p*m <= 0:
        raise ValueError('Require finite coordinates in the regular chart')
    values = geometry_functions()(p, m)
    return values[0], values[1], np.stack(values[2:5]), np.asarray(values[5]).reshape(3, 3, 3)


@lru_cache(maxsize=1)
def symbolic_controls():
    p, m, y, lam = sp.symbols('p m y lam', real=True)
    coords = (p, m, y)
    g = symbolic_metric(p, m)
    h = sp.Matrix([[y+p, 1+m*y, p+y*y], [1+m*y, 1+m*m, m+2*y],
                   [p+y*y, m+2*y, p*y+m*(1+y)+y*y]])
    q = sp.diag(0, 0, 3+y)
    v = sp.Matrix([1+y+p*m, 2-y+m*y, y*y+p-2*m])
    at = {p: 0, m: 0}

    def lie(tensor):
        return sp.Matrix(3, 3, lambda a, b: sum(v[c]*sp.diff(tensor[a, b], coords[c])
            + tensor[c, b]*sp.diff(v[c], coords[a])+tensor[a, c]*sp.diff(v[c], coords[b])
            for c in range(3)))

    lg = lie(g)
    gamma = (h+lg).subs(at)
    second = (q+2*lie(h)+lie(lg))[2, 2].subs(at)
    pullback = sp.cancel(second/2-gamma[2, 2]**2/4)
    vx = v.subs(at)
    acc = sp.Matrix([sum(v[c]*sp.diff(v[a], coords[c]) for c in range(3))
                     for a in range(3)]).subs(at)
    path = sp.Matrix([0, 0, y])+lam*vx+lam*lam*acc/2
    substitutions = dict(zip(coords, path))
    tangent = path.diff(y)
    moving_metric = (g+lam*h+lam*lam*q/2).subs(substitutions, simultaneous=True)
    length2 = (tangent.T*moving_metric*tangent)[0]
    l1 = sp.diff(length2, lam).subs(lam, 0)
    l2 = sp.diff(length2, lam, 2).subs(lam, 0)
    moving = sp.cancel(l2/2-l1*l1/4)
    base = (q[2, 2]/2-h[2, 2]**2/4).subs(at)
    mixed2 = sum(vx[a]*sp.diff(h[2, 2], coords[a]).subs(at)
        +2*h[2, a].subs(at)*sp.diff(vx[a], y) for a in (0, 1))
    jacobi = vx[0]*vx[1]+sp.diff(vx[0], y)*sp.diff(vx[1], y)
    boundary = sp.diff(vx[2]*h[2, 2].subs(at)+acc[2], y)
    normal = sp.Matrix([lam*(1+y), lam*(2-y*y), y])
    normal_tangent = normal.diff(y)
    ng = g.subs(dict(zip(coords, normal)), simultaneous=True)
    normal_l2 = (normal_tangent.T*ng*normal_tangent)[0]
    actual_hessian = sp.cancel(sp.diff(normal_l2, lam, 2).subs(lam, 0)/2)
    expected_hessian = (1+y)*(2-y*y)-2*y
    return dict(full_flow_residual=str(sp.cancel(moving-pullback)),
        normal_plus_endpoint_residual=str(sp.cancel(moving-base-mixed2-jacobi-boundary)),
        normal_jacobi_residual=str(sp.cancel(actual_hessian-expected_hessian)),
        curvature_omission=str(sp.cancel(actual_hessian+2*y)),
        omitted_second_metric=str(sp.cancel(moving+gamma[2, 2]**2/4-q[2, 2].subs(at)/2)),
        manufactured_second_derivative=str(moving), boundary_derivative=str(sp.cancel(boundary)))


def scalar_jet(p, m, y, ns=40, nphi=80):
    if 1+p*m <= 0:
        raise ValueError('Source jet outside regular chart')
    aa, ay, c, weight = surface.source_data(y, ns, nphi)
    r = np.sqrt(1+p*m)
    d = r*aa+p*c+m*np.conj(c)
    di = np.array([aa*m/(2*r)+c, aa*p/(2*r)+np.conj(c), r*ay])
    dij = np.array([[-aa*m*m/(4*r**3), aa*(2+p*m)/(4*r**3), ay*m/(2*r)],
                    [aa*(2+p*m)/(4*r**3), -aa*p*p/(4*r**3), ay*p/(2*r)],
                    [ay*m/(2*r), ay*p/(2*r), r*aa]])
    factor = 2*prepared.BALL**3
    f = factor*np.sum(weight*(d**-3).real)
    df = -3*factor*np.sum(weight*(di/d**4).real, axis=-1)
    ddf = factor*np.sum(weight*(12*di[:, None]*di[None, :]/d**5-3*dij/d**4).real, axis=-1)
    return float(f), df, ddf


def ambient(p, m, y, ns=40, nphi=80):
    g, inv, dinv, connection = geometry(p, m)
    f, df, ddf = scalar_jet(p, m, y, ns, nphi)
    h = K*(ddf-np.einsum('cab,c->ab', connection, df)-g*f)
    vector = -K/2*(inv@df)
    derivative = np.stack([-K/2*(dinv[i]@df+inv@ddf[:, i]) for i in range(3)], axis=1)
    return g, h, vector, derivative


def surface_jets(y, ns=64, nphi=128):
    aa, ay, c, weight = surface.source_data(y, ns, nphi)
    factor = 2*prepared.BALL**3

    def integral(value):
        return factor*np.sum(weight*value, axis=-1)

    return dict(f=integral(aa**-3), fy=integral(-3*ay/aa**4),
        fyy=integral(12*ay*ay/aa**5-3/aa**3),
        fyyy=integral(-60*ay**3/aa**6+33*ay/aa**4),
        fp=integral(-3*c.real/aa**4),
        fpy=integral(12*c.real*ay/aa**5),
        fpyy=integral(12*c.real/aa**4-60*c.real*ay*ay/aa**6))


def local_ledger(y, ns=64, nphi=128):
    j = surface_jets(y, ns, nphi)
    f, fy, fyy, fyyy, fp, fpy, fpyy = (j[k] for k in ('f', 'fy', 'fyy', 'fyyy', 'fp', 'fpy', 'fpyy'))
    vn, vny, vt, vty = -K*fp, -K*fpy, -K*fy/2, -K*fyy/2
    hyy, hy_normal = K*(fyy-f), K*fpy
    dhyy_normal, dhyy_y = K*fpyy, K*(fyyy-fy)
    lv_h_yy = 2*vn*dhyy_normal+vt*dhyy_y+4*hy_normal*vny+2*hyy*vty
    lv_gamma_yy = -K*(2*vn*fp+vt*fy)-2*K*f*vty
    second_metric = lv_h_yy+lv_gamma_yy
    pulled_second = second_metric/2-K*K*f*f/4
    fixed_second = -hyy*hyy/4
    mixed2 = 2*vn*dhyy_normal+4*hy_normal*vny
    jacobi = vn*vn+vny*vny
    acc_tangent = -K/2*(2*vn*fpy+vt*fyy)
    boundary = vt*hyy+acc_tangent
    acc_tangent_y = -K/2*(2*vny*fpy+vty*fyy+2*vn*fpyy+vt*fyyy)
    boundary_y = vty*hyy+vt*dhyy_y+acc_tangent_y
    matter = 2*vn*(K*fp/8)
    normal_force = -K*fpyy/8+K*fp/8
    jacobi_force = (vn+K*fpyy)/8
    return dict(fixed_area_second=fixed_second, pulled_area_second=pulled_second,
        mixed_area_second=mixed2, background_area_second=jacobi,
        endpoint=boundary, endpoint_derivative=boundary_y,
        second_metric_yy=second_metric,
        gauge_residual=pulled_second-fixed_second-mixed2-jacobi-boundary_y,
        linear_qes_residual=normal_force+jacobi_force,
        curvature_force=vn/8, matter_shape=matter,
        generalized_shape_second=mixed2/4+jacobi/4+2*matter,
        stationary_shape_second=-jacobi/4,
        normal_integration_boundary=-K*K*fp*fpy/2)


def flow_case(y):
    target = local_ledger(y, 40, 80)

    def rhs(_, state):
        _, _, v, dv = ambient(*state[:3])
        return np.concatenate((v, dv@state[3:]))

    def density(lam):
        initial = np.array([0., 0., y, 0., 0., 1.])
        sol = solve_ivp(rhs, (0, lam), initial, method='DOP853', rtol=2e-13, atol=2e-15)
        if not sol.success:
            raise RuntimeError(sol.message)
        final = sol.y[:, -1]
        g, h, _, _ = ambient(*final[:3])
        norm = final[3:]@(g+lam*h)@final[3:]
        if norm <= 0:
            raise ValueError('Flowed curve is not spacelike')
        return float(np.sqrt(norm)), sol.nfev

    expected = float(target['pulled_area_second'])
    rows = []
    for step in (1., .5, .25):
        pos, pn = density(step)
        neg, nn = density(-step)
        actual = (pos+neg-2)/(step*step)
        rows.append(dict(step=step, second_derivative=actual, nfev=pn+nn,
                         relative_error=abs(actual-expected)/max(abs(expected), 1e-14)))
    wrong = -K*K*float(surface_jets(y, 40, 80)['f'])**2/4
    return dict(y=y, source=[40, 80], target=expected, differences=rows,
        omitted_second_pullback_relative_error=abs(wrong-expected)/max(abs(expected), 1e-14))


def integral_case(config):
    ns, nphi, ny, limit = config
    y, weights = surface.quadrature(ny, (-limit, limit))
    data = local_ledger(y, ns, nphi)
    fields = ('fixed_area_second', 'pulled_area_second', 'mixed_area_second',
              'background_area_second', 'matter_shape', 'generalized_shape_second', 'stationary_shape_second')
    values = {k: float(np.dot(weights, data[k])) for k in fields}
    edge = local_ledger(np.array([-limit, limit]), ns, nphi)
    boundary = float(edge['endpoint'][1]-edge['endpoint'][0])
    normal_boundary = float(edge['normal_integration_boundary'][1]-edge['normal_integration_boundary'][0])
    lhs = values['pulled_area_second']-values['fixed_area_second']
    rhs = values['mixed_area_second']+values['background_area_second']+boundary
    shape_target = values['stationary_shape_second']+normal_boundary
    shape_actual = values['generalized_shape_second']
    return dict(configuration=list(config), integrals=values, endpoint_difference=boundary,
        normal_stationarity_endpoint=normal_boundary,
        relative_error=dict(gauge=abs(lhs-rhs)/max(abs(lhs), 1e-14),
            stationary_shape=abs(shape_actual-shape_target)/max(abs(shape_target), 1e-14)),
        local_gauge_absolute_error=float(np.max(np.abs(data['gauge_residual']))),
        linear_qes_absolute_error=float(np.max(np.abs(data['linear_qes_residual']))),
        negative_controls=dict(omitted_curvature=float(abs(np.dot(weights, data['curvature_force']))),
            omitted_matter_shape=abs(2*values['matter_shape']/shape_actual),
            double_counted_second_charge=abs(values['matter_shape']/shape_actual),
            omitted_tangential_endpoint=abs(boundary)/max(abs(lhs), 1e-14)))


def make_report(workers=12):
    if not 1 <= workers <= 28:
        raise ValueError('Require1to28independentworkers')
    symbolic = symbolic_controls()
    geometry_functions()
    configs = ((64, 128, 128, 2), (40, 80, 128, 8), (64, 128, 128, 8),
               (64, 128, 192, 8), (64, 128, 192, 6), (64, 128, 192, 10))
    with ProcessPoolExecutor(max_workers=workers) as pool:
        flows = list(pool.map(flow_case, (0., .4, .9, 2.)))
        integrals = list(pool.map(integral_case, configs))
    reference = integrals[2]['integrals']
    refinements = {name: {k: abs(integrals[i]['integrals'][k]/value-1) for k, value in reference.items()}
                   for name, i in (('source', 1), ('transverse', 3), ('tail', 5))}
    gates = dict(symbolic_flow=symbolic['full_flow_residual'] == '0',
        symbolic_endpoint=symbolic['normal_plus_endpoint_residual'] == '0',
        symbolic_jacobi=symbolic['normal_jacobi_residual'] == '0',
        negative_symbolic=symbolic['curvature_omission'] != '0' and symbolic['omitted_second_metric'] != '0',
        independent_flow=all(row['differences'][-1]['relative_error'] < 1e-5 for row in flows),
        second_pullback_required=all(row['omitted_second_pullback_relative_error'] > 1e-3 for row in flows),
        finite_area_balance=all(row['relative_error']['gauge'] < 1e-8 for row in integrals),
        finite_shape_balance=all(row['relative_error']['stationary_shape'] < 1e-8 for row in integrals),
        linear_qes=all(row['linear_qes_absolute_error'] < 1e-14 for row in integrals),
        source_and_transverse=max(v for row in refinements.values() for v in row.values()) < 1e-6,
        finite_endpoint_required=integrals[0]['negative_controls']['omitted_tangential_endpoint'] > 1e-6,
        matter_and_counting=all(row['negative_controls']['omitted_matter_shape'] > 1e-2
            and row['negative_controls']['double_counted_second_charge'] > 1e-2 for row in integrals))
    paths = ['docs/holographic_bulk_finite_shape_protocol_20261004.md',
        'scripts/holographic_bulk_finite_shape.py', 'tests/test_holographic_bulk_finite_shape.py',
        'scripts/holographic_bulk_metric.py', 'scripts/holographic_bulk_surface.py',
        'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-entropy-shape-v1/report.json',
        'data/derived/holographic-bulk-gauge-source-v1/report.json']
    return dict(schema='holographic-bulk-finite-shape-v1', symbolic=symbolic, flows=flows,
        integrals=integrals, refinements=refinements, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        conventions=dict(expansion='g=g0+lambda h+lambda² g2/2; outputs are second derivatives',
            geometry_normalization='G=1,k=-3/sqrt2; geometric second variations scale as G²',
            entropy_normalization='Shape entropy second variations divided by G',
            g2='common unknown physical g2 cancels in difference; auxiliary flow test sets g2=0'),
        scope=dict(full_area_pullback=True, leading_generalized_shape_difference=True,
            full_fixed_surface_entropy=False, cocycle_matter_form=False,
            selected_modular_diagram=False, complete_order_G=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, default=12)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report(args.workers)
    serialized = json.dumps(report, indent=2, sort_keys=True, allow_nan=False)+'\n'
    verify(report, json.loads(serialized))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full finite generalized-shape replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(serialized)
        print(OUT)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Finite-shape gate failed; report retained')


if __name__ == '__main__':
    main()

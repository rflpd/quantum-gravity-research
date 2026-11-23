#!/usr/bin/env python3
"""Actual compact-source support and finite-width cap spatial faces."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import os

import mpmath as mp
import numpy as np

import holographic_bulk_boundary as boundary
import holographic_bulk_global as kernel

join, ward = kernel.join, kernel.ward
ETA = .35
OBSERVATION = (.6, 2.4, .35)
OUT = join.ROOT/'data/derived/holographic-bulk-cap-exhaustion-v1/report.json'


def support_bounds():
    a = join.prepared.BALL
    center = (a*a-1)/(a*a+1)-1j*2*a/(1+a*a)/np.tanh(.5)
    radius = 2*a/(1+a*a)/np.sinh(.5)
    lower, upper = np.angle(center)-np.arctan(radius), np.angle(center)+np.arctan(radius)
    return dict(center=[float(center.real), float(center.imag)], radius=float(radius),
                spatial_limit=float(np.arcsinh(radius)), ket_tau=[float(lower+2*np.pi), float(upper+2*np.pi)],
                bra_tau=[float(-upper), float(-lower)], cut_gap=float(-upper),
                circle_identity_error=float(abs(abs(center)**2-radius**2-1)))


def support_controls():
    a = join.prepared.BALL
    bounds = support_bounds()
    b, eta, _ = join.prepared.source_grid(48, 96)
    w = b+1j*eta
    q = (a+w)/(a-w)
    y, tau = np.log(np.abs(q)), np.mod(np.angle(q), 2*np.pi)
    reconstructed = a*np.tanh((y+1j*tau)/2)
    center = complex(*bounds['center'])
    zc = (1j+w)/(1j-w)
    s = -np.log(np.abs(zc))-.5
    omega_cyl = 2*np.abs(zc)/np.abs(1+zc)**2
    omega_r = a/(np.cosh(y)+np.cos(tau))
    j_cyl = np.exp(-s-1/s-1/(2-s))/(2*np.pi)
    j_r = omega_cyl*j_cyl/omega_r
    derivative = 4j*a*zc/((a*a-w*w)*(1+zc)**2)
    return dict(bounds=bounds, map_error=float(np.max(np.abs(reconstructed-w))),
                disk_margin=float(bounds['radius']-np.max(np.abs(q-center))),
                spatial_margin=float(bounds['spatial_limit']-np.max(abs(y))),
                cut_margin=float(np.min(np.minimum(tau, 2*np.pi-tau))-bounds['cut_gap']),
                source_weight_error=float(np.max(abs(omega_r*j_r-omega_cyl*j_cyl))),
                independent_conformal_error=float(np.max(abs(abs(derivative)/(omega_cyl/omega_r)-1))),
                cap_contains_source=bool(ETA < bounds['cut_gap']))


def time_rule(order):
    bounds = support_bounds()
    panels = sorted(set([ETA, np.pi, 2*np.pi-ETA]+bounds['bra_tau']+bounds['ket_tau']))
    return join.composite_nodes(order, panels)


def source_gradient(t, r, y, order):
    t, r, y = np.broadcast_arrays(np.asarray(t, complex), r, y)
    root = np.sqrt(r*r-1)
    a = join.prepared.BALL
    alpha, beta = (1+a*a)/(2*a), (1-a*a)/(2*a)
    u = alpha*r*np.cosh(y)+beta*root*np.cosh(t)
    v = root*np.sinh(t)
    du = np.stack((beta*root*np.sinh(t), alpha*np.cosh(y)+beta*r/root*np.cosh(t), alpha*r*np.sinh(y)), axis=-1)
    dv = np.stack((root*np.cosh(t), r/root*np.sinh(t), np.zeros_like(t)), axis=-1)
    spatial = u*u+v*v-1
    ds = 2*u[..., None]*du+2*v[..., None]*dv
    ch, sh, weights = join.source_nodes(order)
    gradient = np.zeros_like(du)
    for sign in (-1, 1):
        aa = u[..., None]*ch+sign*1j*v[..., None]*sh
        da = du[..., None, :]*ch[:, None]+sign*1j*dv[..., None, :]*sh[:, None]
        d, n = aa*aa-spatial[..., None], 2*aa*aa+spatial[..., None]
        dn, dd = 4*aa[..., None]*da+ds[..., None, :], 2*aa[..., None]*da-ds[..., None, :]
        # Integer powers times the same principal square root preserve the original branch.
        factor = weights/(16*d*d*d*np.sqrt(d))
        gradient += np.sum(factor[..., None]*(dn*d[..., None]-2.5*n[..., None]*dd), axis=-2)
    return gradient


def flux(tau, r, y, axis, source_order=64, observation=OBSERVATION):
    tau, r, y = np.broadcast_arrays(np.asarray(tau, np.longdouble),
                                     np.asarray(r, np.longdouble), np.asarray(y, np.longdouble))
    cap = (-1j*tau, r, y)
    geometry = join.invariant_geometry(cap, 0, tuple(np.longdouble(v) for v in observation), euclidean_cap=True)
    z = geometry[0]
    x = (1+z)/2
    root, other = np.sqrt(x), np.sqrt(x-1)
    coefficients = kernel.raw_coefficients(z, *kernel.closed_functions()(x, root*other, np.log(root+other)))
    gradient = source_gradient(-1j*tau, r, y, source_order)
    inverse = 1/ward.metric(r)
    values = []
    for leg in join.LEGS:
        tensor = kernel.raw_tensor(coefficients, geometry, leg)
        values.append(r*np.sum(tensor[..., axis, :]*inverse[..., axis, None]*inverse*gradient, axis=-1))
    return np.stack(values, axis=-1)*(1j if axis == 0 else 1)


def radial_face(radius, order=48, source_order=64, limit=3.):
    join.prepared.radius_check(radius)
    join.prepared.order_check(order)
    join.prepared.order_check(source_order)
    if radius <= 1 or not np.isfinite(limit) or limit <= 1.2:
        raise ValueError('Require interior radius and transverse limit>1.2')
    tn, tw = time_rule(order)
    yn, yw = join.composite_nodes(order, (-limit, -1.2, -.6, 0., .6, 1.2, limit))
    total = np.zeros(6, np.clongdouble)
    for tau, weight in zip(tn, tw):
        total += weight*np.einsum('i,ij->j', yw, flux(tau, radius, yn, 1, source_order))
    target = np.array([join.source_hessian(*OBSERVATION)[2][i, j] for i, j in join.LEGS])
    ginv = 1/ward.metric(np.array(OBSERVATION[1]))
    trace = total[0]*ginv[0]+total[3]*ginv[1]+total[5]*ginv[2]
    pair = lambda a: [[float(v.real), float(v.imag)] for v in a]
    return dict(radius=radius, order=order, source_order=source_order, limit=limit,
                components=pair(total), target=pair(target),
                relative_error=float(np.linalg.norm(total-target)/np.linalg.norm(target)),
                trace_relative_error=float(abs(trace)/np.linalg.norm(total)))


def radial_rule(order, inner, outer):
    lo, hi = np.arccosh(inner), np.arccosh(outer)
    panels = [lo]+[v for v in (.1, .2, .5, 1., 2., 3., 4.) if lo < v < hi]+[hi]
    chi, weights = join.composite_nodes(order, panels)
    return np.cosh(chi), weights*np.sinh(chi)


def other_faces(limit=3., inner=1.01, outer=32., order=48, source_order=128):
    tn, tw = time_rule(order)
    rn, rw = radial_rule(order, inner, outer)
    yn, yw = join.composite_nodes(order, (-limit, -1.2, -.6, 0., .6, 1.2, limit))
    transverse = [np.zeros(6, np.clongdouble), np.zeros(6, np.clongdouble)]
    for tau, weight in zip(tn, tw):
        for side, y in enumerate((-limit, limit)):
            transverse[side] += (2*side-1)*weight*np.einsum('i,ij->j', rw, flux(tau, rn, y, 2, source_order))
    time = [np.zeros(6, np.clongdouble), np.zeros(6, np.clongdouble)]
    for r, weight in zip(rn, rw):
        for side, tau in enumerate((ETA, 2*np.pi-ETA)):
            time[side] += (2*side-1)*weight*np.einsum('i,ij->j', yw, flux(tau, r, yn, 0, source_order))
    pair = lambda a: [[float(v.real), float(v.imag)] for v in a]
    return dict(limit=limit, inner=inner, outer=outer, order=order, source_order=source_order,
                transverse_lower=pair(transverse[0]), transverse_upper=pair(transverse[1]),
                time_lower=pair(time[0]), time_upper=pair(time[1]))


def precise_point(radius, tau=2.2, y=.3):
    actual = flux(tau, radius, y, 1, 64)
    with mp.workdps(50):
        tx, rx, yx = [mp.mpf(str(v)) for v in OBSERVATION]
        t, r, yy = -1j*mp.mpf(str(tau)), mp.mpf(str(radius)), mp.mpf(str(y))
        coords = [tx, rx, yx, t, r, yy]
        def invariant(*v):
            return v[1]*v[4]*mp.cosh(v[2]-v[5])-mp.sqrt(v[1]**2-1)*mp.sqrt(v[4]**2-1)*mp.cosh(v[0]-v[3])
        derivative = lambda orders: mp.diff(invariant, tuple(coords), tuple(orders))
        p, q = [], []
        for index in range(6):
            orders = [int(i == index) for i in range(6)]
            (p if index < 3 else q).append(derivative(orders))
        mixed = [[derivative([int(k == i or k == j+3) for k in range(6)]) for j in range(3)] for i in range(3)]
        z = invariant(*coords)
        gx, gy = [-(rx*rx-1), 1/(rx*rx-1), rx*rx], [-(r*r-1), 1/(r*r-1), r*r]
        geometry = (np.array([z], object), np.array([p], object), np.array([q], object),
                    np.array([mixed], object), np.array(gx, object), np.array([gy], object))
        coefficients = kernel.raw_coefficients(z, *[mp.diff(boundary.closed_mp, (1+z)/2, n) for n in range(3)])
        ch, sh, weights = join.source_nodes(64)
        a = mp.mpf(str(join.prepared.BALL))
        alpha, beta = (1+a*a)/(2*a), (1-a*a)/(2*a)
        def source(tt, rr, yyy):
            u = alpha*rr*mp.cosh(yyy)+beta*mp.sqrt(rr*rr-1)*mp.cosh(tt)
            v = mp.sqrt(rr*rr-1)*mp.sinh(tt)
            spatial = u*u+v*v-1
            return sum(mp.mpf(float(w))*(2*(u*mp.mpf(float(c))+sign*1j*v*mp.mpf(float(ss)))**2+spatial)
                       /((u*mp.mpf(float(c))+sign*1j*v*mp.mpf(float(ss)))**2-spatial)**mp.mpf('2.5')/16
                       for c, ss, w in zip(ch, sh, weights) for sign in (-1, 1))
        gradient = [mp.diff(source, (t, r, yy), tuple(int(k == j) for k in range(3))) for j in range(3)]
        expected = []
        for leg in join.LEGS:
            tensor = kernel.raw_tensor(coefficients, geometry, leg)
            expected.append(r*sum(tensor[0, 1, j]*gradient[j]/(gy[1]*gy[j]) for j in range(3)))
        error = mp.sqrt(sum(abs(mp.mpc(complex(x))-v)**2 for x, v in zip(actual, expected)))/mp.norm(expected)
        return dict(radius=radius, tau=tau, y=y, relative_error=float(error))


def run_task(task):
    group, name, args = task
    return group, {'radial': radial_face, 'other': other_faces}[name](*args)


def unpack(values):
    return np.array([complex(*v) for v in values])


def make_report(workers):
    tasks = [('outer', 'radial', (r, 48, 128)) for r in (4., 8., 16., 32.)]
    tasks += [('coarse', 'radial', (32., 72, 128)), ('coarse', 'radial', (32., 48, 256))]
    tasks += [('qualified', 'radial', (32., n, ns)) for n, ns in ((72, 256), (96, 256), (72, 512))]
    tasks += [('horizon', 'radial', (r, 48, 128)) for r in (1.04, 1.01, 1.0025)]
    tasks += [('horizon_check', 'radial', (1.0025, 72, 256))]
    tasks += [('other', 'other', (l, 1.01, 32., 48, 128)) for l in (2., 3., 4.)]
    tasks += [('other_check', 'other', (3., 1.01, 32., n, ns)) for n, ns in ((72, 128), (48, 256))]
    tasks += [('other_tails', 'other', (3., 1.0025, 64., 48, 128)),
              ('other_tails', 'other', (4., 1.000625, 64., 48, 128))]
    groups = {name: [] for name in ('outer', 'coarse', 'qualified', 'horizon', 'horizon_check', 'other', 'other_check', 'other_tails')}
    with ProcessPoolExecutor(max_workers=min(workers, len(tasks))) as pool:
        for group, row in pool.map(run_task, tasks):
            groups[group].append(row)
            print(group, row.get('radius', row.get('limit')), 'done', flush=True)
    controls = dict(support=support_controls(), precise=[precise_point(16., .8), precise_point(32., 2.2), precise_point(32., 4.4)])
    yy = np.linspace(-3, 3, 128, dtype=np.longdouble)
    reference = join.source_jet(-2.2j, np.longdouble(32), yy, 128)[1]
    factored = source_gradient(-2.2j, np.longdouble(32), yy, 128)
    controls['factored_gradient_error'] = float(np.linalg.norm(factored-reference)/np.linalg.norm(reference))
    norm = lambda row: float(np.linalg.norm(unpack(row['components'])))
    difference = lambda a, b, key='components': float(np.linalg.norm(unpack(a[key])-unpack(b[key]))/max(np.linalg.norm(unpack(b[key])), 1e-12))
    qualified = groups['qualified']
    refinement = dict(outer_quadrature=difference(qualified[0], qualified[1]),
                      outer_source=difference(qualified[0], qualified[2]),
                      horizon=difference(groups['horizon'][-1], groups['horizon_check'][0]),
                      other={key: [difference(groups['other'][1], r, key) for r in groups['other_check']]
                             for key in ('transverse_lower', 'transverse_upper', 'time_lower', 'time_upper')})
    trans_norms = [float(np.linalg.norm(unpack(r['transverse_lower'])+unpack(r['transverse_upper']))) for r in groups['other']]
    support = controls['support']
    gates = dict(source_map=support['map_error'] < 1e-12,
                 conformal_weight=support['independent_conformal_error'] < 1e-12 and support['source_weight_error'] < 1e-12,
                 support_bounds=all(support[k] > 0 for k in ('disk_margin', 'spatial_margin', 'cut_margin')),
                 cap_contains_source=support['cap_contains_source'],
                 complete_precise_flux=all(r['relative_error'] < 1e-10 for r in controls['precise']),
                 factored_gradient=controls['factored_gradient_error'] < 1e-12,
                 coarse_source_failure_retained=difference(groups['coarse'][0], qualified[0]) > 1e-4,
                 outer_refinements=max(refinement['outer_quadrature'], refinement['outer_source']) < 1e-4,
                 horizon_refinement=refinement['horizon'] < 1e-4,
                 other_refinements=all(v < 1e-4 for rows in refinement['other'].values() for v in rows),
                 trace=all(r['trace_relative_error'] < 1e-7 for name in ('outer', 'qualified', 'horizon', 'horizon_check') for r in groups[name]),
                 outer_approaches_target=all(a['relative_error'] > b['relative_error'] for a, b in zip(groups['outer'][:3], groups['outer'][1:3]+[qualified[0]])),
                 horizon_shrinks=all(norm(a) > norm(b) for a, b in zip(groups['horizon'], groups['horizon'][1:])),
                 transverse_shrinks=all(a > b for a, b in zip(trans_norms, trans_norms[1:])),
                 nonzero_join=float(np.linalg.norm(unpack(groups['other'][1]['time_lower'])+unpack(groups['other'][1]['time_upper']))) > 1e-6)
    root = join.ROOT
    paths = ['scripts/holographic_bulk_cap_exhaustion.py', 'tests/test_holographic_bulk_cap_exhaustion.py',
             'docs/holographic_bulk_cap_exhaustion_protocol_20261004.md',
             'docs/holographic_bulk_cap_exhaustion_argument_20261004.md',
             'scripts/holographic_bulk_global.py', 'scripts/holographic_bulk_join.py',
             'scripts/holographic_bulk_boundary.py', 'scripts/holographic_bulk_metric.py',
             'data/derived/holographic-bulk-fold-v1/report.json']
    return dict(schema='holographic-bulk-cap-exhaustion-v1', observation=list(OBSERVATION), eta=ETA,
                controls=controls, quadrature=groups, refinements=refinement, transverse_norms=trans_norms,
                gates=gates, all_gates_pass=all(gates.values()),
                provenance={p: join.sha(root/p) for p in paths}, primary_sources=join.exchange.sources(),
                scope=dict(actual_prepared_source=True, fixed_cap_width=True, all_spatial_face_types=True,
                           exact_complex_join_retained=True, extrapolation_fit=False,
                           analytic_exhaustion_from_numerics=False, certified_error_bounds=False,
                           observation_boundary_uniformity=False, selected_diagram=False,
                           full_order_G=False, new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--radius', type=float, default=8.)
    parser.add_argument('--order', type=int, default=48)
    parser.add_argument('--source-order', type=int, default=64)
    parser.add_argument('--support', action='store_true')
    parser.add_argument('--report', action='store_true')
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--workers', type=int, default=min(32, os.cpu_count() or 1))
    args = parser.parse_args()
    if args.radius <= 1 or args.order < 2 or args.source_order < 2 or not 1 <= args.workers <= 32:
        parser.error('Require radius>1 and orders>=2')
    if args.report or args.verify:
        report = make_report(args.workers)
        if args.verify:
            join.verify_report(json.loads(OUT.read_text()), report)
            print('Cap spatial report replay passed')
        else:
            OUT.parent.mkdir(parents=True, exist_ok=True)
            with OUT.open('x') as handle:
                json.dump(report, handle, indent=2, sort_keys=True)
                handle.write('\n')
            print(OUT)
        print(json.dumps(report['gates'], indent=2))
        if not report['all_gates_pass']:
            raise SystemExit('Frozen cap gate failed; report retained')
    else:
        print(json.dumps(support_controls() if args.support else radial_face(args.radius, args.order, args.source_order), indent=2))


if __name__ == '__main__':
    main()

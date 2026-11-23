#!/usr/bin/env python3
"""Actual compact-source response in global AdS3 areal gauge, not an entropy."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json
from pathlib import Path

import numpy as np
from scipy.special import roots_jacobi
import sympy as sp

import holographic_bulk_join as join
import holographic_bulk_graviton_sources as primary_sources
from holographic_report_replay import verify
import sgb_linear_metric_operator as curvature

ROOT = join.ROOT
OUT = ROOT/'data/derived/holographic-bulk-constraints-v1/report.json'
KAPPA = -3/np.sqrt(2)
POINTS = tuple((t, r) for t in (0., .17, .3) for r in (.2, .8, 2., 5.))
KEYS = tuple((a, b) for a in range(5) for b in range(min(3, 4-a)+1))


@lru_cache(maxsize=1)
def jet_functions():
    w, b, c = sp.symbols('w b c')
    base = w**sp.Rational(3, 2)*(2*b*b+1-w)/(16*(b*b-1+w)**sp.Rational(5, 2))
    time = [base]
    for _ in range(4):
        time.append(c*sp.diff(time[-1], b)-b*sp.diff(time[-1], c))
    return sp.lambdify((w, b, c), [sp.diff(time[a], w, n) for a, n in KEYS],
                       'numpy', cse=True)


def source_wjet(t, w, order=96):
    w = np.asarray(w, dtype=float)
    if not np.isfinite(t) or abs(t) > .3 or np.any(~np.isfinite(w)) or np.any((w <= 0) | (w > 1)):
        raise ValueError('Require |t|<=.3 and finite 0<w<=1 on the preparation sheet')
    ch, sh, weights = join.source_nodes(order)
    result = {key: np.zeros_like(w) for key in KEYS}
    # Reflected preparation terms are conjugates on this real Lorentzian collar.
    b = ch*np.cos(t)+1j*sh*np.sin(t)
    c = -ch*np.sin(t)+1j*sh*np.cos(t)
    for key, value in zip(KEYS, jet_functions()(w[..., None], b, c)):
        result[key] = 2*np.sum(weights*np.asarray(value).real, axis=-1)
    return result


def source_jet(t, r, order=96):
    r = np.asarray(r, dtype=float)
    if np.any(~np.isfinite(r)) or np.any(r < 0):
        raise ValueError('Require finite nonnegative global radius')
    w = 1/(1+r*r)
    j = source_wjet(t, w, order)
    wr, wrr = -2*r*w*w, -2*w*w+8*r*r*w**3
    wrrr = 24*r*w**3-48*r**3*w**4
    out = {}
    for a in range(5):
        out[a, 0] = j[a, 0]
        if (a, 1) in j:
            out[a, 1] = wr*j[a, 1]
        if (a, 2) in j:
            out[a, 2] = wr*wr*j[a, 2]+wrr*j[a, 1]
        if (a, 3) in j:
            out[a, 3] = wr**3*j[a, 3]+3*wr*wrr*j[a, 2]+wrrr*j[a, 1]
    return out


def lapse_integrals(t, r, source_order=96, radial_order=96):
    if not np.isfinite(r) or r < 0:
        raise ValueError('Require finite nonnegative global radius')
    w = 1/(1+r*r)
    x, weights = roots_jacobi(radial_order, 0, 1.5)
    z = w*(x+1)/2
    j = source_wjet(t, z, source_order)
    # I=.5 integral_0^w f(z) dz; factor out the known z^(3/2) endpoint.
    return np.array([.5*(w/2)**2.5*np.dot(weights, j[a, 0]/z**1.5) for a in range(5)])


def source_hessian(r, j):
    a = 1+r*r
    h = np.zeros((3, 3))  # Coordinate order phi,t,r matches the curvature helper.
    h[0, 0] = r*a*j[0, 1]-r*r*j[0, 0]
    h[1, 1] = j[2, 0]-r*a*j[0, 1]+a*j[0, 0]
    h[2, 2] = j[0, 2]+r/a*j[0, 1]-j[0, 0]/a
    h[1, 2] = h[2, 1] = j[1, 1]-r/a*j[1, 0]
    return h


def pack_metric(g, dt, dr, dtt, dtr, drr):
    return np.concatenate([x.ravel() for x in (g, dt, dr, dtt, dtr, dtr, drr)])


def background(r):
    a = 1+r*r
    g = np.diag([r*r, -a, 1/a, 1.])
    dr = np.diag([2*r, -2*r, -2*r/a**2, 0.])
    drr = np.diag([2., -2., -2/a**2+8*r*r/a**3, 0.])
    zero = np.zeros((4, 4))
    return pack_metric(g, zero, dr, zero, zero, drr)


def areal_jets(r, j, integral):
    a = 1+r*r
    p, q = r/a, -r*r/a**2
    pr, qr = (1-r*r)/a**2, -2*r/a**2+4*r**3/a**3
    prr = -2*r/a**2-4*r*(1-r*r)/a**3
    qrr = -2/a**2+20*r*r/a**3-24*r**4/a**4
    rr = [p*j[0, 1]+q*j[0, 0], p*j[1, 1]+q*j[1, 0],
          pr*j[0, 1]+p*j[0, 2]+qr*j[0, 0]+q*j[0, 1],
          p*j[2, 1]+q*j[2, 0],
          pr*j[1, 1]+p*j[1, 2]+qr*j[1, 0]+q*j[1, 1],
          prr*j[0, 1]+2*pr*j[0, 2]+p*j[0, 3]+qrr*j[0, 0]+2*qr*j[0, 1]+q*j[0, 2]]
    tt = [j[0, 0]+a*integral[2], j[1, 0]+a*integral[3],
          j[0, 1]+2*r*integral[2]-p*j[2, 0],
          j[2, 0]+a*integral[4],
          j[1, 1]+2*r*integral[3]-p*j[3, 0],
          j[0, 2]+2*integral[2]-j[2, 0]/a-p*j[2, 1]]
    entries = [KAPPA*np.diag([0., x, y, 0.]) for x, y in zip(tt, rr)]
    return pack_metric(*entries)


def gauge_metric(r, j, integral):
    a, k = 1+r*r, KAPPA
    vr = k*(r*j[0, 0]-a*j[0, 1])/2
    vrt = k*(r*j[1, 0]-a*j[1, 1])/2
    vrr = k*(j[0, 0]-r*j[0, 1]-a*j[0, 2])/2
    vtt = k*j[2, 0]/(2*a)-k*integral[2]/2
    vtr = k*j[1, 1]/(2*a)-k*r*j[1, 0]/(2*a*a)
    lie = np.diag([2*r*vr, -2*r*vr-2*a*vtt, -2*r*vr/a**2+2*vrr/a])
    lie[1, 2] = lie[2, 1] = -a*vtr+vrt/a
    return k*source_hessian(r, j)+lie


def potentials(r, j, integral):
    a = KAPPA*(r*r*j[0, 0]-r*(1+r*r)*j[0, 1])
    b = -KAPPA*(j[0, 0]-r*j[0, 1]+integral[2])/2
    return np.array([a, b], dtype=float)


def radial_constraints(t, r, order=96):
    x, weights = np.polynomial.legendre.leggauss(order)
    s = r*(x+1)/2
    j = source_jet(t, s)
    a = 1+s*s
    htt = j[2, 0]-s*a*j[0, 1]+a*j[0, 0]
    mass = -KAPPA*r/2*np.dot(weights, s*htt/a)
    y0 = r/(1+r)
    y = y0+(1-y0)*(x+1)/2
    s = y/(1-y)
    j = source_jet(t, s)
    lapse = -KAPPA*(1-y0)/4*np.dot(weights,
        s*(j[0, 2]+j[2, 0]/(1+s*s)**2)/(1-y)**2)
    return np.array([mass, lapse])


def relative(actual, target):
    return float(np.linalg.norm(np.asarray(actual)-target)/max(1e-12, np.linalg.norm(target)))


def einstein(action):
    return action[:3, :3]-np.eye(3)*np.trace(action)/2


def angular_control(t, r, order=256):
    ch, sh, weights = join.source_nodes(96)
    phi = 2*np.pi*(np.arange(order)+.5)/order
    a = np.sqrt(1+r*r)*(ch*np.cos(t)+1j*sh*np.sin(t))
    return float(2*np.dot(weights, np.mean(1/(8*(a[:, None]-r*np.cos(phi))**3), axis=1)).real)


def case(point):
    t, r = point
    j = source_jet(t, r)
    integ = lapse_integrals(t, r)
    metric = areal_jets(r, j, integ)
    base = background(r)
    a = 1+r*r
    h = source_hessian(r, j)
    target = KAPPA/2*h@np.diag([1/r**2, -1/a, a])
    action = einstein(curvature.linear_action(base, metric))
    step = einstein(curvature.linear_action(base, metric, 1e-20))
    eps = 1e-3
    finite = einstein((curvature.mixed_ricci(base+eps*metric)
                     -curvature.mixed_ricci(base-eps*metric))/(2*eps))
    kg = a*j[0, 2]+(1/r+3*r)*j[0, 1]-j[2, 0]/a
    local_a = KAPPA*(2*r*j[0, 0]-(1+2*r*r)*j[0, 1]-r*a*j[0, 2])
    local_at = KAPPA*(r*r*j[1, 0]-r*a*j[1, 1])
    expected = np.array([-KAPPA*r*h[1, 1]/a, -KAPPA*r*a*h[1, 2]])
    actual = potentials(r, j, integ)
    radial64, radial96 = radial_constraints(t, r, 64), radial_constraints(t, r, 96)
    low_source = areal_jets(r, source_jet(t, r, 64), lapse_integrals(t, r, 64, 96))
    low_lapse = areal_jets(r, j, lapse_integrals(t, r, 96, 64))
    return dict(t=t, r=r, scalar=float(j[0, 0]), metric=metric[:16].reshape(4, 4)[:3, :3].tolist(),
        einstein=action.tolist(), source=target.tolist(), potentials=actual.tolist(),
        radial_potentials=radial96.tolist(),
        relative_error=dict(einstein=relative(action, target), complex_step=relative(step, action),
            finite_difference=relative(finite, action), klein_gordon=relative(kg, 3*j[0, 0]),
            gauge=relative(gauge_metric(r, j, integ), metric[:16].reshape(4, 4)[:3, :3]),
            local_constraints=relative([local_a, local_at], expected),
            mass_integral=relative(radial96[0], actual[0]), lapse_integral=relative(radial96[1], actual[1]),
            angular_source=relative(angular_control(t, r), j[0, 0]), zero_metric=relative(np.zeros((3, 3)), target)),
        refinements=dict(source=relative(low_source, metric), lapse=relative(low_lapse, metric),
                         radial=relative(radial64, radial96)))


def asymptotics(t):
    rows = []
    for r in (.0001, .0002, 8., 16., 32., 64.):
        j = source_jet(t, r)
        integral = lapse_integrals(t, r)
        mass, lapse = potentials(r, j, integral)
        vr = KAPPA*(r*j[0, 0]-(1+r*r)*j[0, 1])/2
        vt = KAPPA*j[1, 0]/(2*(1+r*r))-KAPPA*integral[1]/2
        rows.append(dict(r=r, scalar=float(j[0, 0]), mass=float(mass), lapse=float(lapse),
                         vr=float(vr), vt=float(vt), scaled_mass=float(r*mass)))
    ch, sh, weights = join.source_nodes(96)
    b = ch*np.cos(t)+1j*sh*np.sin(t)
    u = float(2*np.dot(weights, (2*b*b+1)/(16*(b*b-1)**2.5)).real)
    return dict(t=t, leading_scalar=u, leading_scaled_mass=4*KAPPA*u, rows=rows)


def make_report(workers=28):
    if not 1 <= workers <= 28:
        raise ValueError('Use between 1 and 28 independent workers')
    jet_functions()
    with ProcessPoolExecutor(max_workers=min(workers, len(POINTS))) as pool:
        rows = list(pool.map(case, POINTS))
    paths = ['scripts/holographic_bulk_constraints.py', 'tests/test_holographic_bulk_constraints.py',
        'scripts/holographic_bulk_join.py', 'scripts/holographic_bulk_metric.py',
        'scripts/sgb_linear_metric_operator.py', 'scripts/holographic_report_replay.py',
        'scripts/holographic_bulk_graviton_sources.py', 'scripts/holographic_citation_sources.py',
        'docs/holographic_bulk_constraints_protocol_20261004.md',
        'docs/holographic_bulk_graviton_sector_review_20261004.md',
        'data/derived/holographic-bulk-source-v1/report.json',
        'data/derived/holographic-model-audit-v1/2512.11754v2.txt',
        'data/derived/holographic-binding-audit-v1/2404.03252v2.txt',
        'data/derived/holographic-relative-entropy-v1/1805.08782v3.txt',
        'data/derived/holographic-bulk-gauge-bridge-v2/report.json']
    gates = dict(
        scalar_and_gauge=all(max(row['relative_error'][k] for k in ('klein_gordon', 'gauge', 'angular_source')) < 1e-8 for row in rows),
        all_einstein_components=all(row['relative_error']['einstein'] < 1e-8 for row in rows),
        operator_controls=all(max(row['relative_error'][k] for k in ('complex_step', 'finite_difference')) < 1e-8 for row in rows),
        local_constraints=all(row['relative_error']['local_constraints'] < 1e-8 for row in rows),
        independent_radial_constraints=all(max(row['relative_error'][k] for k in ('mass_integral', 'lapse_integral')) < 1e-7 for row in rows),
        independent_refinements=all(max(row['refinements'].values()) < 1e-7 for row in rows),
        nonzero_response=all(np.linalg.norm(row['source']) > 1e-8 and row['relative_error']['zero_metric'] > .999 for row in rows))
    return dict(schema='holographic-bulk-constraints-v1', rows=rows, asymptotics=[asymptotics(t) for t in (0., .17, .3)],
        gates=gates, all_gates_pass=all(gates.values()), provenance={p: join.sha(ROOT/p) for p in paths},
        primary_receipts=primary_sources.sources(),
        scope='Actual first-order prepared matter response in a source-free Lorentzian collar; not a free graviton projector, entropy or order-G state dictionary',
        conventions=dict(coordinates=['phi', 't', 'r'], metric='h1/G', kappa=KAPPA,
                         source_order=96, lapse_order=96, quadrature_controls=[64, 96]))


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
        print('Actual-source constraint replay passed')
    else:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        with args.report.open('x') as handle:
            handle.write(serialized)
        print(args.report)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Actual-source constraint check failed; report retained')


if __name__ == '__main__':
    main()

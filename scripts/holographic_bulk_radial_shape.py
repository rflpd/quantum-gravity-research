#!/usr/bin/env python3
"""Curved normal-smearing contact and actual cap-source transport."""

import argparse
import json
import numpy as np
from scipy.integrate import quad
from scipy.interpolate import PchipInterpolator

import holographic_bulk_nonuniform_trace as source
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-radial-shape-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_radial_shape_protocol_20261012.md'


def smear(u, kind):
    if kind == 'exponential':
        return np.exp(-u)
    if kind == 'gamma2':
        return u*np.exp(-u)
    raise ValueError('Unknown normal smear')


def constants(kind):
    return {'exponential': (.5, .25), 'gamma2': (.25, .375)}[kind]


def sphere(radius, delta, kind):
    c0, m1 = constants(kind)
    contact = quad(lambda u: smear(u, kind)**2/(1+delta*u/radius)**2,
                   0, np.inf, epsabs=1e-12, epsrel=1e-12)[0]/delta
    leg = quad(lambda u: smear(u, kind)/(1+delta*u/radius)**2,
               0, np.inf, epsabs=1e-12, epsrel=1e-12)[0]
    finite = -leg*leg/radius
    raw = contact+finite
    expected = -1/radius
    curvature = -2*m1/radius
    asymptotic = raw-c0/delta-curvature
    return dict(delta=delta, raw=float(raw), contact=float(contact),
        exact_subtracted=float(finite), first_order_subtracted=float(asymptotic),
        wrong_subtracted=float(raw-c0/delta), expected=expected,
        wrong_limit=expected+curvature, curvature_contact=curvature,
        exact_error=float(abs(finite/expected-1)),
        first_order_error=float(abs(asymptotic/expected-1)),
        curvature_error=float(abs((contact-c0/delta)/curvature-1)))


def heat_constants(ell, p, order):
    nodes, weights = np.polynomial.legendre.leggauss(order)
    edges = sorted(set([0., ell*p/2, ell*p, 4., 10.]))
    u = np.concatenate([(a+b)/2+(b-a)*nodes/2 for a, b in zip(edges[:-1], edges[1:])])
    w = np.concatenate([(b-a)*weights/(2*np.pi*ell) for a, b in zip(edges[:-1], edges[1:])])
    plus, minus = (u+ell*p)**2, (u-ell*p)**2
    ep, em = source.divided(u*u, plus, ell), source.divided(u*u, minus, ell)
    a = ((u*u+plus)*ep+(u*u+minus)*em)/(2*ell*ell)
    b = ep+em
    gaussian = np.exp(-u*u/2)
    return np.array([np.dot(w, 2*gaussian*a), np.dot(w, 2*gaussian*b/ell**2)])


def profiles(ell, centers, p=1., order=96):
    nodes, weights = np.polynomial.legendre.leggauss(order)
    ca, cb = heat_constants(ell, p, order)
    rows = []
    for distance in centers:
        edges = sorted(set([-10., 0., 10.]+[float(np.clip((distance-edge)/ell, -10, 10))
                                           for edge in (source.source.GAP, source.source.GAP/2)]))
        u = np.concatenate([(a+b)/2+(b-a)*nodes/2 for a, b in zip(edges[:-1], edges[1:])])
        w = np.concatenate([(b-a)*weights/2 for a, b in zip(edges[:-1], edges[1:])])
        density = np.exp(-u*u)*source.source.cap_filter(ell*u-distance)**2/(2*np.pi*ell)
        q2 = np.dot(w, density)
        qdot = np.dot(w, density*(1-u*u))
        plain = q2/(2*np.sqrt(np.pi)*ell)
        rows.append([ca*q2+cb*qdot, np.exp(-ell*ell*p*p/4)*plain, plain])
    return np.asarray(rows)


def integrate(centers, values, ns=128, nphi=256, p=1.):
    x, eta, weights = source.source.prepared.source_grid(ns, nphi)
    sampled = PchipInterpolator(centers, values, axis=0, extrapolate=False)(abs(eta))
    result = 2*np.einsum('n,nj->j', weights*np.cos(p*x), sampled)
    if not np.all(np.isfinite(result)):
        raise ValueError('Nonfinite source interpolation')
    return result


def make_report():
    sphere_rows = []
    for radius in (1., 2.):
        for kind in ('exponential', 'gamma2'):
            rows = [sphere(radius, d, kind) for d in (.04, .02, .01, .005, .0025, .00125, .000625)]
            sphere_rows.append(dict(radius=radius, kind=kind, rows=rows))
    centers = source.source.distances(513)
    actual = []
    for ell in (.16, .08, .04):
        table = profiles(ell, centers)
        fine = integrate(centers, table)
        low_quad = integrate(centers, profiles(ell, centers, order=64))
        low_source = integrate(centers, table, 96, 192)
        low_position = integrate(centers[::2], table[::2])
        uniform = integrate(centers, profiles(ell, centers, p=0.), p=0.)
        controls = []
        for step in (1e-4, 5e-5):
            minus = integrate(centers, profiles(ell*np.exp(step), centers, p=0.), p=0.)[2]
            plus = integrate(centers, profiles(ell*np.exp(-step), centers, p=0.), p=0.)[2]
            finite = (plus-minus)/(2*step)
            controls.append(dict(step=step, derivative=float(finite), error=float(abs(finite/uniform[0]-1))))
        contact = []
        for kind in ('exponential', 'gamma2'):
            c0, m1 = constants(kind)
            contact.append(dict(kind=kind,
                inverse_width_coefficient=float(c0*(fine[0]-fine[1])),
                finite_curvature_coefficient=float(m1*.04*fine[1]),
                omitted_curvature_logZ_response=float(-np.sqrt(2)*np.pi*m1*.04*fine[1])))
        actual.append(dict(ell=ell, fine=fine.tolist(), uniform=uniform.tolist(), controls=controls,
            quadrature_errors=source.source.relative(low_quad[:2], fine[:2]),
            position_errors=source.source.relative(low_position[:2], fine[:2]),
            source_errors=source.source.relative(low_source[:2], fine[:2]), contact=contact))
    gates = dict(sphere_limits=all(g['rows'][-1]['exact_error'] < .01 and g['rows'][-1]['first_order_error'] < .01
        and all(g['rows'][i+1][key] < g['rows'][i][key] for key in ('exact_error', 'first_order_error') for i in range(6))
        for g in sphere_rows),
        curvature_contact=all(g['rows'][-1]['curvature_error'] < .005 and g['rows'][-1]['curvature_contact'] != 0 for g in sphere_rows),
        source_quadrature=max(max(r['source_errors']) for r in actual) < 1e-6,
        position_table=max(max(r['position_errors']) for r in actual) < 1e-5,
        profile_quadrature=max(max(r['quadrature_errors']) for r in actual) < 1e-6,
        uniform_heat_trace=max(r['controls'][1]['error'] for r in actual) < 1e-5)
    paths = [PROTOCOL, 'scripts/holographic_bulk_radial_shape.py',
        'tests/test_holographic_bulk_radial_shape.py', 'scripts/holographic_bulk_nonuniform_trace.py',
        'scripts/holographic_bulk_cap_source.py', 'scripts/holographic_bulk_heat_preparation.py',
        'scripts/holographic_bulk_metric.py', 'scripts/entropy_remainder_bounds.py',
        'scripts/holographic_report_replay.py', 'data/derived/holographic-bulk-nonuniform-trace-v1/report.json']
    return dict(sphere=sphere_rows, actual=actual, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        scope='Declared Euclidean-normal regulator at first shape order, exact sphere and actual contact coefficients, not nonlinear/replica renormalization.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full radial-shape contact replay matches')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report, handle, indent=2, sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__ == '__main__':
    main()

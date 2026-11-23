#!/usr/bin/env python3
"""Unfitted geometric UV subtraction and independent plane integral checks."""

import argparse
import json
import numpy as np
from scipy.special import iv, ive, kve

import holographic_bulk_nonuniform_trace as original
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-nonuniform-uv-v1/report.json'


def shape_exact(ell, p):
    if p == 0:
        return 0.
    a = ell*ell*p*p/8
    return float(p**4*np.exp(-2*a)/(128*np.pi)*(
        kve(1, a)*(ive(0, a)+ive(1, a))
        +kve(0, a)*(ive(1, a)+(ive(0, a)+ive(2, a))/2)))


def independent_plane(ell, p, wall=.04, order=144):
    nodes, weights = np.polynomial.legendre.leggauss(order)
    u, uw = 5*(nodes+1), 5*weights
    v, vw = (nodes+1)/4, weights/4
    argument = 2*v[:, None]*ell*p*u[None, :]
    integrand = np.exp(-v[:, None]*ell*ell*p*p-u[None, :]**2)*u[None, :]**2*(
        (2*u[None, :]**2+ell*ell*p*p)*iv(0, argument)-2*ell*p*u[None, :]*iv(1, argument))
    heat = float(vw@integrand@uw/(np.pi*ell**3))
    conformal = -np.exp(-ell*ell*p*p/2)/(2*np.pi*ell**3)*np.dot(uw, u*u*np.exp(-u*u)*iv(0, ell*p*u))
    return np.array([heat, conformal, -wall*shape_exact(ell, p)])


def direct_plane(ell, p, wall=.04, order=144):
    nodes, weights = np.polynomial.legendre.leggauss(order)
    edges = sorted(set([0., ell*p/2, ell*p, 4., 10.]))
    u = np.concatenate([(a+b)/2+(b-a)*nodes/2 for a, b in zip(edges[:-1], edges[1:])])
    w = np.concatenate([(b-a)*weights/(2*np.pi*ell) for a, b in zip(edges[:-1], edges[1:])])*np.exp(-u*u)
    kernels = original.transverse(u/ell, ell, p, wall, order)
    return np.array([np.dot(w, kernels[0]+u*u*kernels[1]), np.dot(w, kernels[2]), np.dot(w, kernels[3])])


def divergence(ell, p, wall=.04, mu=1.):
    return (1/(4*np.sqrt(np.pi)*ell**3)-wall*p*p/(16*np.pi*ell**2)
            +p*p/(32*np.sqrt(np.pi)*ell)-wall*p**4*np.log(1/(mu*ell))/(128*np.pi))


def finite_limit(p, wall=.04, mu=1.):
    return -wall*p**4/(256*np.pi)*(np.log(16*mu*mu/(p*p))-np.euler_gamma-3)


def make_report():
    rows = []
    for p in (.5, 1., 2.):
        for ell in (.16, .08, .04, .02):
            independent = independent_plane(ell, p)
            low = independent_plane(ell, p, order=96)
            direct = direct_plane(ell, p)
            direct_low = direct_plane(ell, p, order=96)
            shift = divergence(ell, p, mu=1.)-divergence(ell, p, mu=2.)
            expected_shift = -.04*p**4*np.log(2)/(128*np.pi)
            rows.append(dict(ell=ell, p=p, independent=independent.tolist(), direct=direct.tolist(),
                cross_errors=original.source.relative(direct, independent),
                independent_errors=original.source.relative(low, independent),
                direct_errors=original.source.relative(direct_low, direct),
                subtracted=float(np.sum(independent)-divergence(ell, p)),
                predicted_limit=float(finite_limit(p)), scale_shift=float(shift),
                scale_shift_error=float(abs(shift-expected_shift))))
    previous = json.loads(original.OUT.read_text())
    actual = []
    for row in previous['rows']:
        ell, jomega = row['ell'], row['jomega']
        subtraction = jomega*divergence(ell, 1.)
        values = [float(np.sqrt(2)*np.pi*(np.sum(row[key])-subtraction)) for key in ('fine', 'domain_coarse')]
        actual.append(dict(ell=ell, jomega=jomega, subtracted=values[0], domain_coarse=values[1],
            domain_change=abs(values[1]-values[0]),
            predicted_plane_limit=float(np.sqrt(2)*np.pi*jomega*finite_limit(1.))))
    gates = dict(heat_conformal_cross=max(max(r['cross_errors'][:2]) for r in rows) < 1e-8,
        shape_cross=max(r['cross_errors'][2] for r in rows) < 1e-5,
        radial_refinement=max(max(r['independent_errors']) for r in rows) < 1e-8,
        direct_refinement=max(max(r['direct_errors']) for r in rows) < 1e-5,
        local_scale_shift=max(r['scale_shift_error'] for r in rows) < 1e-8)
    paths = ['docs/holographic_bulk_nonuniform_uv_protocol_20261012.md',
        'scripts/holographic_bulk_nonuniform_uv.py', 'tests/test_holographic_bulk_nonuniform_uv.py',
        'scripts/holographic_bulk_nonuniform_trace.py', 'scripts/holographic_bulk_cap_source.py',
        'scripts/holographic_bulk_cap_wall.py', 'scripts/holographic_bulk_heat_preparation.py',
        'scripts/holographic_bulk_metric.py', 'scripts/entropy_remainder_bounds.py',
        'scripts/holographic_report_replay.py', 'data/derived/holographic-bulk-nonuniform-trace-v1/report.json']
    return dict(rows=rows, actual=actual, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        scope='Independent plane formulas and unfitted linearized geometric UV terms, not full contact-inclusive or nonlinear renormalization.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full nonuniform UV replay matches')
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

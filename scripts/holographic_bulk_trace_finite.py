#!/usr/bin/env python3
"""Nonuniform trace-minus-uniform finite boundary contact."""

import argparse
import json
import numpy as np
from scipy.integrate import quad
from scipy.special import exp1, roots_laguerre
import holographic_bulk_normal_anisotropic as angular_source
import holographic_bulk_normal_jet as uniform
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-trace-finite-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_trace_finite_protocol_20261013.md'
LAG_X, LAG_W = roots_laguerre(64)


def e1_difference(x, dx):
    dx = np.asarray(dx)
    if x < 5:
        return np.exp(x+dx)*exp1(x+dx)-np.exp(x)*exp1(x)
    return -dx*np.sum(LAG_W/((x+LAG_X)*(x+dx[..., None]+LAG_X)), axis=-1)


def angular_difference(radius, p, beta, wall, cutoff=0., order=96):
    if p == 0:
        return 0.
    cosine, _, weights = angular_source.angles(order)
    rp = np.sqrt(radius*radius+p*p/4+radius*p*cosine)
    rm = np.sqrt(radius*radius+p*p/4-radius*p*cosine)
    total = rp+rm
    shape = p*p*(1-(2*radius*cosine/total)**2)/2
    product_shift = shape-p*p/4
    dq = 2*shape/(total+2*radius)
    q0 = 2*radius+beta
    q = q0+dq
    log_ratio = (-cutoff*dq+np.log1p(cutoff*dq/(1+cutoff*q0))-2*np.log1p(dq/q0))
    f0 = np.exp(-cutoff*q0)*(1+cutoff*q0)/(q0*q0)
    kinetic = 2*product_shift*f0*np.exp(log_ratio)+2*radius*radius*f0*np.expm1(log_ratio)
    x = q0*(wall+cutoff)
    de = e1_difference(x, dq*(wall+cutoff))
    e0 = uniform.scaled_e1(x)
    de_cut = np.exp(-cutoff*q0)*(np.expm1(-cutoff*dq)*e0+np.exp(-cutoff*dq)*de)
    inverse_cut = np.exp(-cutoff*q0)*(np.expm1(-cutoff*dq)/q0
                                    -np.exp(-cutoff*dq)*dq/(q0*q))
    result = kinetic-(1+beta*wall)*de_cut+beta*inverse_cut
    return float(np.dot(weights, result))


def finite_value(cutoff, p, beta, wall, kind, order=96):
    if kind not in ('heat', 'radial'):
        raise ValueError('Unknown regulator')
    endpoint = 10. if kind == 'heat' else 40.
    edges = sorted(set([0., cutoff*p/2, cutoff*p, cutoff*beta,
                        cutoff/wall, .1, 1., 5., endpoint]))
    if edges[-1] != endpoint:
        raise ValueError('Cutoff outside frozen domain')
    if kind == 'heat':
        function = lambda u: u*np.exp(-u*u)*angular_difference(u/cutoff, p, beta, wall, order=order)
    else:
        function = lambda u: u*angular_difference(u/cutoff, p, beta, wall, cutoff, order)
    value = sum(quad(function, lo, hi, epsabs=1e-12*cutoff*cutoff, epsrel=1e-10)[0]
                for lo, hi in zip(edges[:-1], edges[1:]))/(2*np.pi*cutoff*cutoff)
    if kind == 'heat':
        exponent = -cutoff*cutoff*p*p/4
        f0 = 1/(8*np.pi*cutoff*cutoff)+uniform.trace_residual(cutoff, wall, beta)
        value = np.exp(exponent)*value+np.expm1(exponent)*f0
    return float(value+p*p*np.log(1/cutoff)/(32*np.pi))


def prediction(p):
    return float((1-2*(np.log(2)+np.euler_gamma/2))*p*p/(64*np.pi))


def make_report():
    rows = []
    for p, beta, wall in ((.5, 3., .04), (1., 3., .04), (2., 3., .04), (1., 1., .08)):
        expected = prediction(p)
        samples = []
        for cutoff in (3e-5, 1e-5, 3e-6, 1e-6, 3e-7):
            heat = finite_value(cutoff, p, beta, wall, 'heat')
            radial = finite_value(cutoff, p, beta, wall, 'radial')
            difference = heat-radial
            samples.append(dict(cutoff=cutoff, heat=heat, radial=radial,
                difference=difference, error=abs(difference-expected)/(p*p)))
        low = [finite_value(3e-7, p, beta, wall, kind, order=64) for kind in ('heat', 'radial')]
        last = samples[-1]
        rows.append(dict(p=p, beta=beta, wall=wall, prediction=expected, samples=samples,
            angular_error=max(abs(low[0]-last['heat']), abs(low[1]-last['radial']))/(p*p),
            last_step_change=abs(last['difference']-samples[-2]['difference'])/(p*p)))
    gates = dict(finite_trace_contact=max(r['samples'][-1]['error'] for r in rows) < 3e-6,
        angular_refinement=max(r['angular_error'] for r in rows) < 1e-7,
        cutoff_refinement=max(r['last_step_change'] for r in rows) < 3e-6)
    paths = [PROTOCOL, 'scripts/holographic_bulk_trace_finite.py',
        'tests/test_holographic_bulk_trace_finite.py', 'scripts/holographic_bulk_normal_anisotropic.py',
        'scripts/holographic_bulk_normal_jet.py', 'scripts/entropy_remainder_bounds.py',
        'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-normal-finite-v1/report.json']
    return dict(rows=rows, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        scope='Nonuniform trace-minus-uniform heat/radial finite conversion, not full coupled action stationarity.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full nonuniform trace finite-contact replay matches')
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

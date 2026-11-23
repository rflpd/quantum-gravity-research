#!/usr/bin/env python3
"""Independent radial-cutoff test of a nonuniform finite local contact."""

import argparse
import json
import numpy as np
from scipy.integrate import quad
import holographic_bulk_normal_anisotropic as original
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-anisotropic-finite-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_anisotropic_finite_protocol_20261013.md'


def radial_angular(radius, p, beta, cutoff, order=96, stable=True):
    if p == 0:
        return 0.
    cosine, harmonic, weights = original.angles(order)
    rp = np.sqrt(radius*radius+p*p/4+radius*p*cosine)
    rm = np.sqrt(radius*radius+p*p/4-radius*p*cosine)
    total = rp+rm
    q0 = 2*radius+beta
    difference = p*p*(1-(2*radius*cosine/total)**2)/(total+2*radius)
    q = q0+difference
    if not stable:
        f = np.exp(-cutoff*q)*(1+cutoff*q)/(q*q)
        return float(np.dot(weights, -2*(radius*radius*harmonic-p*p/4)*f))
    f0 = np.exp(-cutoff*q0)*(1+cutoff*q0)/(q0*q0)
    log_ratio = (-cutoff*difference+np.log1p(cutoff*difference/(1+cutoff*q0))
                 -2*np.log1p(difference/q0))
    value = (2*radius*radius*harmonic*f0*(-np.expm1(log_ratio))
             +p*p*f0*np.exp(log_ratio)/2)
    return float(np.dot(weights, value))


def finite_value(cutoff, p, beta, kind, order=96):
    if kind not in ('heat', 'radial'):
        raise ValueError('Unknown regulator')
    end = 10. if kind == 'heat' else 40.
    edges = sorted(set([0., cutoff*p/2, cutoff*p, cutoff*beta, .1, 1., 5., end]))
    if edges[-1] != end:
        raise ValueError('Cutoff exceeds the frozen quadrature domain')
    if kind == 'heat':
        integrand = lambda u: u*np.exp(-u*u)*original.angular(u/cutoff, p, beta, order)
        prefactor = np.exp(-cutoff*cutoff*p*p/4)
    else:
        integrand = lambda u: u*radial_angular(u/cutoff, p, beta, cutoff, order)
        prefactor = 1.
    value = sum(quad(integrand, lo, hi, epsabs=1e-12*cutoff*cutoff, epsrel=1e-10)[0]
                for lo, hi in zip(edges[:-1], edges[1:]))
    return float(prefactor*value/(2*np.pi*cutoff*cutoff)-3*p*p*np.log(1/cutoff)/(64*np.pi))


def prediction(p):
    return float((6*(np.log(2)+np.euler_gamma/2)-5)*p*p/(128*np.pi))


def make_report():
    rows = []
    for p in (.5, 1., 2.):
        for beta in (1., 3., 5.):
            samples = []
            expected = prediction(p)
            for cutoff in (1e-4, 3e-5, 1e-5, 3e-6, 1e-6, 3e-7):
                heat = finite_value(cutoff, p, beta, 'heat')
                radial = finite_value(cutoff, p, beta, 'radial')
                difference = heat-radial
                samples.append(dict(cutoff=cutoff, heat=heat, radial=radial,
                    difference=difference, prediction_error=abs(difference-expected)/(p*p)))
            low = [finite_value(3e-7, p, beta, kind, order=64) for kind in ('heat', 'radial')]
            fine = samples[-1]
            rows.append(dict(p=p, beta=beta, prediction=expected, samples=samples,
                angular_error=max(abs(low[0]-fine['heat']), abs(low[1]-fine['radial']))/(p*p),
                last_step_change=abs(fine['difference']-samples[-2]['difference'])/(p*p)))
    spreads = [max(r['samples'][-1]['difference'] for r in rows if r['p'] == p)
               -min(r['samples'][-1]['difference'] for r in rows if r['p'] == p)
               for p in (.5, 1., 2.)]
    gates = dict(finite_contact=max(r['samples'][-1]['prediction_error'] for r in rows) < 1e-6,
        angular_refinement=max(r['angular_error'] for r in rows) < 1e-8,
        cutoff_refinement=max(r['last_step_change'] for r in rows) < 1e-6,
        unchanged_local_jet=bool(max(s/(p*p) for s, p in zip(spreads, (.5, 1., 2.))) < 1e-6))
    paths = [PROTOCOL, 'scripts/holographic_bulk_anisotropic_finite.py',
        'tests/test_holographic_bulk_anisotropic_finite.py', 'scripts/holographic_bulk_normal_anisotropic.py',
        'scripts/entropy_remainder_bounds.py', 'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-normal-anisotropic-v1/report.json']
    return dict(rows=rows, beta_spreads=spreads, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        scope='Trace-free nonuniform finite heat/radial contact test; not complete tensor action or coupled stationarity.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full anisotropic finite-contact replay matches')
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

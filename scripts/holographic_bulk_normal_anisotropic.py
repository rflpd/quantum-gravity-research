#!/usr/bin/env python3
"""Nonuniform trace-free normal-jet logarithm in the scalar DN trace."""

import argparse
from functools import lru_cache
import json
import numpy as np
from scipy.integrate import quad
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-normal-anisotropic-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_normal_anisotropic_protocol_20261013.md'


@lru_cache(maxsize=None)
def angles(order):
    x, w = np.polynomial.legendre.leggauss(order)
    theta = (x+1)*np.pi/4
    return np.cos(theta), np.cos(2*theta), w/2


def angular(radius, p, beta=3., order=96, stable=True):
    if p == 0:
        return 0.
    cosine, harmonic, weights = angles(order)
    rp = np.sqrt(radius*radius+p*p/4+radius*p*cosine)
    rm = np.sqrt(radius*radius+p*p/4-radius*p*cosine)
    total = rp+rm
    if not stable:
        return float(np.dot(weights, -2*(radius*radius*harmonic-p*p/4)/(total+beta)**2))
    q0 = 2*radius+beta
    difference = p*p*(1-(2*radius*cosine/total)**2)/(total+2*radius)
    q = q0+difference
    # The omitted -2*u^2*cos(2theta)/q0^2 has exactly zero angular mean.
    integrand = p*p/(2*q*q)+2*radius*radius*harmonic*difference*(2*q0+difference)/(q0*q0*q*q)
    return float(np.dot(weights, integrand))


def trace(ell, p, order=96):
    edges = sorted(set([0., ell*p, ell*3, .1, 1., 10.]))
    value = sum(quad(lambda u: u*np.exp(-u*u)*angular(u/ell, p, order=order),
        lo, hi, epsabs=1e-13*ell*ell, epsrel=1e-10)[0]
        for lo, hi in zip(edges[:-1], edges[1:]))
    return float(np.exp(-ell*ell*p*p/4)*value/(2*np.pi*ell*ell))


def make_report():
    rows = []
    for p in (.5, 1., 2.):
        samples = []
        for ell in (.01, .003, .001, .0003, .0001):
            value, low = trace(ell, p), trace(ell, p, order=64)
            samples.append(dict(ell=ell, value=value, angular_error=abs(value-low)))
        slopes = [float((b['value']-a['value'])/np.log(a['ell']/b['ell']))
                  for a, b in zip(samples[:-1], samples[1:])]
        expected = 3*p*p/(64*np.pi)
        rows.append(dict(p=p, samples=samples, slopes=slopes,
            expected_log_coefficient=expected,
            finest_slope_error=abs(slopes[-1]/expected-1)))
    gates = dict(angular_refinement=max(s['angular_error'] for r in rows for s in r['samples']) < 1e-7,
                 nonuniform_log=bool(max(r['finest_slope_error'] for r in rows) < .01))
    paths = [PROTOCOL, 'scripts/holographic_bulk_normal_anisotropic.py',
        'tests/test_holographic_bulk_normal_anisotropic.py', 'scripts/entropy_remainder_bounds.py',
        'scripts/holographic_report_replay.py']
    return dict(rows=rows, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        scope='Independent trace-free nonuniform normal-jet logarithm, not a full boundary completion or entropy result.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full anisotropic normal-jet replay matches')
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

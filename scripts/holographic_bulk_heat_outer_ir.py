"""Stable small-momentum outer metric coefficients; no fitted constants."""

import argparse
import json

import numpy as np
from scipy.integrate import quad_vec

import holographic_bulk_heat_outer as outer
from holographic_bulk_normal_anisotropic import angles
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-heat-outer-ir-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_heat_outer_ir_protocol_20261013.md'
PREDICTION = np.pi**2/(16*np.sqrt(2))*np.array([3., 9.])


def subtracted_modes(radius, p, cosine, wall):
    ux = radius*cosine
    r = np.sqrt(radius**2+p*p/4+radius*p*cosine)
    s = np.sqrt(radius**2+p*p/4-radius*p*cosine)
    q, q0 = r+s, 2*radius
    difference = p*p*(.5-2*ux*ux/q**2)
    dq = 2*difference/(q+q0)
    inverse2 = -dq*(q+q0)/(q*q*q0*q0)
    inverse3 = -dq*(q*q+q*q0+q0*q0)/(q**3*q0**3)
    sigma = wall*cosine*cosine*difference/q**2-2*ux*ux*inverse3
    bzero = -2*radius*radius*(2*cosine*cosine-1)
    delta = (-wall**3*difference+2*wall*wall*p*p*ux*ux/q**3
             +p*p*(wall/q**2+1/q**3)+bzero*(2*wall*inverse2+2*inverse3))
    return np.array([sigma, delta])


def slopes(p, wall, ell, order=96):
    if not np.all(np.isfinite([p, wall, ell])) or min(p, wall, ell) <= 0:
        raise ValueError('Require positive finite p, wall and ell')
    cosine, _, weights = angles(order)

    def integrand(t):
        return t*np.exp(-t*t)*(subtracted_modes(t/ell, p, cosine, wall)@weights)

    edges = sorted(set([0., ell*p/2, ell*p, .1, 1., 5., 10.]))
    value, error = np.zeros(2), 0.
    for lo, hi in zip(edges[:-1], edges[1:]):
        result, estimate = quad_vec(integrand, lo, hi, epsabs=1e-12*ell*ell*p, epsrel=1e-10)
        value += result
        error += estimate
    exponent = -ell*ell*p*p/4
    factor = 8*np.pi/np.sqrt(2)*np.exp(exponent)/(ell*ell)
    value *= factor
    sigma0 = np.pi/np.sqrt(2)*(wall/ell**2-np.sqrt(np.pi)/(2*ell))
    value[0] += np.expm1(exponent)*sigma0
    return value/p, float(error*factor/p)


def make_report():
    rows = []
    for wall, ell in ((.04, .08), (.08, .16), (.02, .08)):
        samples = []
        for p in (.03, .01, .003, .001, .0003):
            value, estimate = slopes(p, wall, ell)
            samples.append(dict(p=p, slopes=value.tolist(), quadrature_estimate=estimate,
                relative_errors=np.abs(value/PREDICTION-1).tolist()))
        low, _ = slopes(.0003, wall, ell, order=64)
        angular = np.max(np.abs((low-np.array(samples[-1]['slopes']))/PREDICTION))
        rows.append(dict(wall=wall, ell=ell, samples=samples, angular_error=float(angular)))
    cross = []
    for p in (.1, .3):
        value, _ = slopes(p, .04, .08)
        old, _ = outer.coefficients(p, .04, .08)
        zero = np.pi/np.sqrt(2)*(.04/.08**2-np.sqrt(np.pi)/.16)
        expected = np.array([old[4]-zero, old[2]-old[3]])/p
        cross.append(dict(p=p, stable=value.tolist(), direct=expected.tolist(),
                          relative_error=float(np.max(np.abs(value/expected-1)))))
    gates = dict(nonanalytic_coefficients=max(max(r['samples'][-1]['relative_errors']) for r in rows)<5e-4,
        infrared_refinement=all(all(b<a for a,b in zip(errors[:-1],errors[1:])) for r in rows
            for errors in zip(*(s['relative_errors'] for s in r['samples']))),
        angular_refinement=max(r['angular_error'] for r in rows)<1e-7,
        direct_crosscheck=max(r['relative_error'] for r in cross)<1e-9)
    paths = [PROTOCOL, 'scripts/holographic_bulk_heat_outer_ir.py',
             'tests/test_holographic_bulk_heat_outer_ir.py',
             'scripts/holographic_bulk_heat_outer.py', 'scripts/holographic_bulk_normal_anisotropic.py',
             'data/derived/holographic-bulk-heat-outer-v1/report.json',
             'scripts/entropy_remainder_bounds.py', 'scripts/holographic_report_replay.py']
    return dict(prediction=PREDICTION.tolist(), rows=rows, crosscheck=cross, gates=gates,
                all_gates_pass=all(gates.values()), provenance={p:sha(ROOT/p) for p in paths},
                scope='Nonanalytic small-momentum tail; not global gauge regularity, physical response or entropy.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full outer infrared coefficient replay matches')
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

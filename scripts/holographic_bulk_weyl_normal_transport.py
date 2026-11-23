"""Boundary Weyl normal-field transport with a declared formal radial extension."""
import argparse
import json
import numpy as np
from scipy.integrate import quad

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
from holographic_bulk_radial_source_contraction import covariance

OUT = ROOT/'data/derived/holographic-bulk-weyl-normal-transport-v1/report.json'


def amplitudes(p, epsilon):
    t2 = (epsilon*p)**2
    B = 2*p/(1+t2)
    A = B*(-1.5+2*t2/(1+t2))
    D = 2*epsilon**2*p*(3-t2)/(1+t2)**3
    return B, A, D


def gradient_integral(k, epsilon):
    a = epsilon*k
    return np.pi*epsilon*(a*a+4*a+7)/(4*(1+a)**4)


def analytic(k, Q, epsilon):
    k, Q = np.asarray(k), np.asarray(Q)
    other = k+Q
    p, r = np.linalg.norm(k), np.linalg.norm(other)
    radial = np.pi*(p/(1+epsilon*p)**3+r/(1+epsilon*r)**3)
    gradient = np.dot(Q, other)*gradient_integral(r, epsilon)-np.dot(Q, k)*gradient_integral(p, epsilon)
    return float(radial+gradient), float(radial), float(gradient)


def spectral(k, Q, epsilon):
    k, Q = np.asarray(k), np.asarray(Q)
    other = k+Q
    p2, r2 = k@k, other@other
    def integrand(t):
        p = t/epsilon
        B, A, D = amplitudes(p, epsilon)
        return B*((A-np.dot(Q, k)*D)/(p*p+p2)+
                  (A+np.dot(Q, other)*D)/(p*p+r2))/epsilon
    scalar = quad(integrand, 0., np.inf, epsabs=1e-9, epsrel=1e-11, limit=200)[0]
    return float(scalar+covariance(np.sqrt(p2), epsilon)+covariance(np.sqrt(r2), epsilon))


def make_report():
    rows = []
    for k, Q in (((.7, .2), (-.3, .5)), ((1.2, -.4), (.6, .3))):
        limit = np.pi*(np.linalg.norm(k)+np.linalg.norm(np.array(k)+Q))
        samples = []
        for epsilon in (.08, .04, .02, .01):
            value, radial, gradient = analytic(k, Q, epsilon)
            direct = spectral(k, Q, epsilon)
            samples.append(dict(epsilon=epsilon, value=value, radial=radial, gradient=gradient,
                                spectral=direct, spectral_relative=abs(direct/value-1),
                                primary_only_relative=abs(value/limit-1)))
        rows.append(dict(k=list(k), Q=list(Q), limit=limit, samples=samples))
    gates = dict(spectral=max(s['spectral_relative'] for r in rows for s in r['samples'])<1e-8,
                 ordered_limit=all(r['samples'][-1]['primary_only_relative']<r['samples'][0]['primary_only_relative'] for r in rows),
                 finite_smear_not_primary=min(r['samples'][0]['primary_only_relative'] for r in rows)>.01,
                 gradient_nonzero=min(abs(r['samples'][0]['gradient']) for r in rows)>1e-3)
    gates = {key: bool(value) for key, value in gates.items()}
    paths = ['scripts/holographic_bulk_weyl_normal_transport.py',
             'scripts/holographic_bulk_radial_source_contraction.py',
             'tests/test_holographic_bulk_weyl_normal_transport.py',
             'docs/holographic_bulk_weyl_normal_transport_protocol_20261014.md']
    return dict(rows=rows, gates=gates, all_gates_pass=all(gates.values()),
                provenance={p: sha(ROOT/p) for p in paths},
                scope='Formal uncut PBH radial extension; collar/global-smear completion not established.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
    else:
        payload = json.dumps(report, indent=2, sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report, indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Normal transport gates failed; report retained')

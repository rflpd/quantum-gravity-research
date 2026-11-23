"""Independent spatial-first weak angular boundary-value calculation."""
import argparse
import json

import numpy as np
from scipy.integrate import quad
from scipy.special import exp1

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

C = 3 / np.sqrt(2)
OUT = ROOT / 'data/derived/holographic-bulk-weak-angular-v1/report.json'


def pair(z):
    return [float(np.real(z)), float(np.imag(z))]


def integral(fn, lo, hi, order):
    x, w = np.polynomial.legendre.leggauss(order)
    return (hi-lo)/2 * np.dot(w, fn(lo+(x+1)*(hi-lo)/2))


def primitive(c, alpha):
    return -np.exp(-alpha*c)*exp1(-alpha*c)


def angular(A, b, alpha, rho, order):
    def fn(theta):
        q = rho*np.exp(1j*theta)
        return q*b/(q*b-1)**2*q**3*primitive(A*q, alpha)
    target = -6*np.pi*C*b/A**4
    return target + C*alpha**4/2*integral(fn, 0, 2*np.pi, order)


def spatial(A, b, alpha, rho, order=96):
    target = -6*np.pi*C*b/A**4
    def g(p):
        return -2*np.pi*b*p**3/(A*A*(A-b*p)**2)
    return target-C*alpha**4/2*integral(
        lambda p: g(p)*np.exp(-alpha*p), 0, A*rho, order)


def first_extension(A, b, alpha, rho):
    target = -6*np.pi*C*b/A**4
    return target-C*alpha**2*integral(
        lambda p: -6*np.pi*b*p/(A-b*p)**4*np.exp(-alpha*p),
        0, A*rho, 96)


def make_report():
    branch_rows = []
    for alpha in [.4, 1.3]:
        for c in [.2+.3j, .2-.3j, -.4+.2j]:
            def fn(p):
                return np.exp(-alpha*p)/(c-p)
            re, er = quad(lambda p: fn(p).real, 0, np.inf, epsabs=1e-12, epsrel=1e-12)
            im, ei = quad(lambda p: fn(p).imag, 0, np.inf, epsabs=1e-12, epsrel=1e-12)
            value = primitive(c, alpha)
            branch_rows.append(dict(alpha=alpha, c=pair(c), analytic=pair(value),
                                    direct=pair(re+1j*im), error=float(abs(value-re-1j*im)),
                                    quad_error=float(er+ei)))
    rows = []
    for A in [2., 3.5]:
        for alpha in [.4, 1.3]:
            for phase in [.3, 1.1]:
                b = np.exp(1j*phase)
                target = -6*np.pi*C*b/A**4
                for rho in [.1, .4]:
                    fine = angular(A, b, alpha, rho, 256)
                    coarse = angular(A, b, alpha, rho, 128)
                    prediction = spatial(A, b, alpha, rho)
                    first = first_extension(A, b, alpha, rho)
                    rows.append(dict(A=A, alpha=alpha, phase=phase, rho=rho,
                        angular=pair(fine), spatial=pair(prediction), target=pair(target),
                        relative_error=float(abs(fine-prediction)/abs(target)),
                        refinement=float(abs(fine-coarse)/abs(target)),
                        first_difference=float(abs(fine-first)/abs(target)),
                        boundary_omission_error=float(abs(fine-target-prediction)/abs(target))))
    gates = dict(branches=max(r['error'] for r in branch_rows)<1e-10,
        independent_routes=max(r['relative_error'] for r in rows)<1e-9,
        refinement=max(r['refinement'] for r in rows)<1e-9,
        boundary_negative_control=min(r['boundary_omission_error'] for r in rows)>.9,
        distinguishes_first=max(r['first_difference'] for r in rows)>1e-5)
    paths = ['docs/holographic_bulk_weak_angular_protocol_20261013.md',
             'scripts/holographic_bulk_weak_angular.py',
             'tests/test_holographic_bulk_weak_angular.py']
    return dict(branch_rows=branch_rows, rows=rows, gates=gates,
                all_gates_pass=all(gates.values()),
                provenance={p: sha(ROOT/p) for p in paths},
                scope='Particular correlator, specified spatial-first weak prescription only.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full weak angular replay matches')
    else:
        payload = json.dumps(report, indent=2, sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gate failure; report retained')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Off-shell fixed-wall scalar response to a normal metric jet."""

import argparse
import json
import numpy as np
from scipy.integrate import quad, solve_bvp
from scipy.special import exp1, roots_laguerre
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-normal-jet-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_normal_jet_protocol_20261013.md'
LAG_X, LAG_W = roots_laguerre(64)


def scaled_e1(x):
    if x <= 0:
        raise ValueError('Positive E1 argument required')
    if x <= 50:
        return float(np.exp(x)*exp1(x))
    return float(np.dot(LAG_W, 1/(x+LAG_X)))


def born(r, wall=.04, beta=3., kappa=1.):
    q = 2*r+beta
    return kappa*(2*r*r/(q*q)-(1+beta*wall)*scaled_e1(q*wall)+beta/q)


def radial_quadrature(r, wall=.04, beta=3., kappa=1.):
    q = 2*r+beta
    return kappa*quad(lambda t: np.exp(-t)*(
        2*t*r*r/q-(1-beta*t/q)/(wall+t/q))/q,
        0, np.inf, epsabs=1e-12, epsrel=1e-12)[0]


def warped_dn(r, epsilon, wall=.04, beta=3., kappa=1.):
    length = max(12., 20/r)
    grid = np.unique(np.r_[np.linspace(0, min(length, 2.), 300),
                           np.linspace(0, length, 400)])

    def ode(s, y):
        a = kappa*s*np.exp(-beta*s)
        ap = kappa*(1-beta*s)*np.exp(-beta*s)
        return np.vstack((y[1], -2*epsilon*ap*y[1]
                          +(r*r*np.exp(-2*epsilon*a)-epsilon*ap/(wall+s))*y[0]))

    def boundary(left, right):
        return np.array([left[0]-1, right[1]+r*right[0]])

    guess = np.vstack((np.exp(-r*grid), -r*np.exp(-r*grid)))
    solution = solve_bvp(ode, boundary, grid, guess, tol=1e-10, max_nodes=20000)
    if not solution.success:
        raise RuntimeError(solution.message)
    return float(-solution.y[1, 0]), int(solution.x.size)


def trace_residual(ell, wall=.04, beta=3., kappa=1.):
    edges = sorted(set([0., min(1., ell/wall), 1., 10.]))
    value = sum(quad(lambda u: u*np.exp(-u*u)*(born(u/ell, wall, beta, kappa)-kappa/2),
                     lo, hi, epsabs=1e-13, epsrel=1e-10)[0]
                for lo, hi in zip(edges[:-1], edges[1:]))
    return value/(2*np.pi*ell*ell)


def make_report():
    quadrature = []
    for r in (1., 3., 10., 100.):
        expected, direct = born(r), radial_quadrature(r)
        quadrature.append(dict(momentum=r, born=expected, direct=direct,
                               error=abs(expected-direct)/max(1., abs(expected))))
    controls = []
    for r in (1., 3., 10.):
        expected = born(r)
        samples = []
        for step in (.001, .0005):
            low, nl = warped_dn(r, -step)
            high, nh = warped_dn(r, step)
            derivative = (high-low)/(2*step)
            samples.append(dict(step=step, derivative=derivative,
                error=abs(derivative-expected)/max(1., abs(expected)),
                nodes=[nl, nh], solver_success=True))
        controls.append(dict(momentum=r, born=expected, samples=samples))
    coefficient = -(3+1/.04)/(8*np.sqrt(np.pi))
    rows = []
    for ell in (.001, .0003, .0001, .00003, .00001):
        residual = trace_residual(ell)
        rows.append(dict(ell=ell, leading_subtracted=residual,
            scaled_coefficient=ell*residual,
            coefficient_relative_error=abs(ell*residual/coefficient-1)))
    gates = dict(radial_born_cross=max(r['error'] for r in quadrature) < 1e-9,
        finite_metric_derivative=max(r['samples'][-1]['error'] for r in controls) < 1e-5,
        missing_inverse_heat_term=rows[-1]['coefficient_relative_error'] < .01
            and all(b['coefficient_relative_error'] < a['coefficient_relative_error']
                    for a, b in zip(rows[:-1], rows[1:])))
    paths = [PROTOCOL, 'scripts/holographic_bulk_normal_jet.py',
        'tests/test_holographic_bulk_normal_jet.py', 'scripts/entropy_remainder_bounds.py',
        'scripts/holographic_report_replay.py',
        'docs/holographic_bulk_nonuniform_trace_argument_20261012.md']
    return dict(quadrature=quadrature, controls=controls, rows=rows,
        expected_coefficient=coefficient, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        scope='Off-shell fixed-induced-metric extension falsifies completeness of the old graph-only counterterm set; not a physical anomaly or a completed replacement action.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full normal-jet replay matches')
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

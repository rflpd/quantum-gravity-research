#!/usr/bin/env python3
"""Physical free pair realization and scale covariance of source transport."""

import argparse
import json
import math

import numpy as np
from scipy.special import gammaln
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
from holographic_bulk_source_transport import log_moment

OUT = ROOT/'data/derived/holographic-bulk-source-pair-transport-v1/report.json'


def check_cutoff(last):
    if isinstance(last, bool) or not isinstance(last, int) or not 0 <= last <= 64:
        raise ValueError('Require an integer cutoff0to64')


def tail_bound(last):
    check_cutoff(last)
    low = np.log(2)-2.5-2*np.log1p(np.exp(-2.5))
    high = np.log(2)-.5-2*np.log1p(-np.exp(-.5))
    bound = max(abs(low), abs(high))
    n = last+1
    ratio = np.exp(-1)*(last+7)/(last+2)
    if ratio >= 1:
        raise ValueError('Tail ratio must be below1')
    value = bound**2*math.comb(n+5, 5)*np.exp(-(3+n))/(4+n)**2/(1-ratio)
    return dict(log_bound=float(bound), ratio=float(ratio), bound=float(value))


def pair_norm(last):
    check_cutoff(last)
    n = np.arange(last+1)
    c2_1d = np.exp(gammaln(1.5+n)-gammaln(1.5)-gammaln(n+1))
    c2 = c2_1d[:, None]*c2_1d[None, :]
    physical, primary, spin_zero = 0., 0., 0.
    max_convolution = 0.
    for p in range(last+1):
        for q in range(last+1):
            block = c2[:p+1, :q+1]
            convolution = float(np.sum(block*block[::-1, ::-1]))
            expected = (p+1)*(p+2)*(q+1)*(q+2)/4
            max_convolution = max(max_convolution, abs(convolution/expected-1))
            value = log_moment(3+p+q, p-q)**2
            physical += convolution*value
            primary += expected*value
            if p == q:
                spin_zero += expected*value
    return dict(last=last, physical_norm=float(physical), primary_norm=float(primary),
        spin_zero_norm=float(spin_zero), nonzero_spin_fraction=float(1-spin_zero/primary),
        norm_relative_error=float(abs(physical/primary-1)),
        maximum_convolution_error=float(max_convolution), tail=tail_bound(last))


def scale_controls():
    g, k, a1 = sp.symbols('g k a1', real=True)
    omega, mu = sp.symbols('omega mu', positive=True)
    c = 1+g*a1/4
    plane = c*mu**(-g*k)*omega**(-3-g*k)
    transported = omega**-3*c*(omega*mu)**(-g*k)
    mismatch = sp.simplify(plane-transported)
    effective = c*mu**(-g*k)*omega**(-g*k)
    derivative = sp.simplify(sp.diff(effective, g).subs(g, 0))
    required = a1/4-k*sp.log(mu)-k*sp.log(omega)
    running = sp.simplify(mu**(g*k)*effective)
    return dict(weyl_residual=str(mismatch), tangent_residual=str(sp.simplify(derivative-required)),
        scale_residual=str(sp.simplify(mu*sp.diff(running, mu))),
        omitted_logomega=str(sp.simplify(derivative-(a1/4-k*sp.log(mu)))))


def make_report():
    rows = [pair_norm(last) for last in (8, 16, 24, 32, 48)]
    controls = scale_controls()
    reference = rows[-1]['physical_norm']
    tail_controls = [dict(last=r['last'], observed_difference=abs(reference-r['physical_norm']),
        analytic_bound=r['tail']['bound']) for r in rows[:-1]]
    gates = dict(physical_primary_norm=all(r['norm_relative_error'] < 1e-10 for r in rows),
        ordered_pair_convolution=all(r['maximum_convolution_error'] < 1e-10 for r in rows),
        norm_tail=all(r['observed_difference'] <= r['analytic_bound'] for r in tail_controls),
        nonzero_spins=rows[-1]['nonzero_spin_fraction'] > .01,
        source_scale=all(controls[key] == '0' for key in ('weyl_residual', 'tangent_residual', 'scale_residual')),
        omitted_transport=controls['omitted_logomega'] != '0')
    paths = ['scripts/holographic_bulk_source_pair_transport.py',
        'tests/test_holographic_bulk_source_pair_transport.py',
        'docs/holographic_bulk_source_pair_transport_protocol_20261004.md',
        'scripts/holographic_bulk_source_transport.py', 'scripts/holographic_bulk_fock_constraints.py',
        'scripts/holographic_bulk_surface.py', 'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-source-transport-v1/report.json']
    return dict(schema='holographic-bulk-source-pair-transport-v1', norms=rows, tail_controls=tail_controls,
        scale_controls=controls, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths}, scope=dict(actual_free_pair_source_correction=True,
        interacting_state_complete=False, missing_diagrams_complete=False, physical_selected_diagram=False,
        paper_finite_scheme_matched=False, numerical_tail_outward_rounded=False, full_goal_complete=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    serialized = json.dumps(report, indent=2, sort_keys=True)+'\n'
    verify(report, json.loads(serialized))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full source pair transport replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(serialized)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Conditional boundary entropy target, not a computed physical bulk remainder."""

import argparse
from fractions import Fraction
import json

import numpy as np
from scipy.special import digamma, gammaln

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
from holographic_bulk_surface import quadrature
from holographic_bulk_primary_source import BALL, validate

OUT = ROOT/'data/derived/holographic-bulk-primary-ledger-v1/report.json'
SOURCE = ROOT/'data/derived/holographic-bulk-primary-source-v1/report.json'
BINDING = ROOT/'data/derived/holographic-radial-binding-v1/report.json'
SHAPE = ROOT/'data/derived/holographic-bulk-finite-shape-v1/report.json'


def energy(dimension=3., last=32, order=96):
    validate(dimension)
    if isinstance(last, bool) or not isinstance(last, int) or not 0 <= last <= 64:
        raise ValueError('Require integer shell cutoff0to64')
    s, weights = quadrature(order, (0, 2))
    k = np.arange(last+1)
    energies = dimension+2*k
    integrand = weights*np.exp(-s-1/s-1/(2-s)-energies[:, None]*(s+.5))
    moments = integrand.sum(axis=1)
    dm = -(integrand*(s+.5)).sum(axis=1)
    c = np.exp(gammaln(dimension+k)-gammaln(dimension)-gammaln(k+1))
    b = c*moments
    db = c*(dm+(digamma(dimension+k)-digamma(dimension))*moments)
    return dict(dimension=dimension, last=last, order=order,
        energy=float(np.dot(energies, b*b)),
        derivative=float(np.sum(b*b+2*energies*b*db)))


def modular_factor(radius):
    validate(3., radius)
    alpha = 2*np.arctan(radius)
    return float(2*(1-alpha/np.tan(alpha)))


def make_report():
    source = json.loads(SOURCE.read_text())
    binding = json.loads(BINDING.read_text())
    shape = json.loads(SHAPE.read_text())
    delta1 = float(Fraction(binding['special_case']['radial_binding_G']))
    rows = [energy(3., last, order) for last, order in ((24, 96), (32, 64), (32, 96))]
    e = rows[-1]
    controls = []
    for step in (1e-3, 5e-4):
        value = (energy(3.+step)['energy']-energy(3.-step)['energy'])/(2*step)
        controls.append(dict(step=step, derivative=value, relative_error=abs(value/e['derivative']-1)))
    alpha = 2*np.arctan(BALL)
    angles, weights = quadrature(64, (-alpha, alpha))
    direct = float(np.dot(weights, (np.cos(angles)-np.cos(alpha))/np.sin(alpha)))
    factor = modular_factor(BALL)
    q0, qd = (source['wedges'][5][key] for key in ('coefficient', 'dimension_derivative'))
    k0, k1, q1 = factor*e['energy'], delta1*factor*e['derivative'], delta1*qd
    shape_coefficient = shape['integrals'][-1]['integrals']['generalized_shape_second']/2
    targets = dict(dimension_shift=delta1, Q0=q0, K0=k0, S0=k0-q0,
        Q1=q1, K1=k1, S1=k1-q1, shape_coefficient_over_G=shape_coefficient,
        required_fixed_surface_coefficient=k1-q1-shape_coefficient)
    refinements = [{key: abs(row[key]/e[key]-1) for key in ('energy', 'derivative')}
                   for row in rows[:-1]]
    gates = dict(upstream=bool(source['all_gates_pass'] and shape['all_gates_pass']),
        fixed_EFT_binding=delta1 == -4.5 and delta1 != float(Fraction(binding['special_case']['formal_VMFT_binding_G'])),
        energy_normalization=abs(e['energy']/source['energy']['spectral']-1) < 1e-12,
        energy_refinements=max(max(r.values()) for r in refinements) < 1e-7,
        dimension_derivative=controls[-1]['relative_error'] < 1e-5
            and controls[-1]['relative_error'] < controls[0]['relative_error'],
        boundary_modular_factor=abs(direct/factor-1) < 1e-12)
    paths = [SOURCE, BINDING, SHAPE, ROOT/'scripts/holographic_bulk_primary_ledger.py',
        ROOT/'tests/test_holographic_bulk_primary_ledger.py',
        ROOT/'docs/holographic_bulk_primary_ledger_protocol_20261004.md',
        ROOT/'docs/holographic_scalar_finite_results_20261001.md',
        ROOT/'scripts/holographic_bulk_primary_source.py', ROOT/'scripts/holographic_bulk_surface.py',
        ROOT/'scripts/holographic_report_replay.py']
    return dict(schema='holographic-bulk-primary-ledger-v1', energies=rows, derivative_checks=controls,
        refinements=refinements, modular_factor=dict(analytic=factor, direct=direct),
        conditional_targets=targets, source_rescaling_z1=dict(Q1_shift=2*q0, S1_shift=2*(k0-q0)),
        gates=gates, all_gates_pass=all(gates.values()),
        provenance={str(p.relative_to(ROOT)): sha(p) for p in paths},
        scope=dict(unit_primary_lift_required=True, primary_lift_matched_to_paper=False,
            fixed_physical_one_body_dimension=True, independent_missing_matter_calculation=False,
            full_bulk_reconstruction=False, affine_target_comparison=False, new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    serialized = json.dumps(report, indent=2, sort_keys=True)+'\n'
    verify(report, json.loads(serialized))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full conditional primary ledger replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(serialized)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__ == '__main__':
    main()

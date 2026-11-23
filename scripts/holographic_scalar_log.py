#!/usr/bin/env python3
"""Audit chiral OPE normalization and a conditional scalar entropy logarithm."""

import argparse
from fractions import Fraction
import json

import mpmath as mp

from entropy_remainder_bounds import ROOT, sha
from holographic_fixed_theory_entropy import ADM, coefficients as endpoint_coefficients
from holographic_static_frequency import verify

OUT = ROOT / 'data/derived/holographic-scalar-log-v1/report.json'
SOURCE = ROOT / 'data/raw/holographic-ope-audit-v1/1811.05710v4.pdf'


def number(value):
    if isinstance(value, Fraction):
        return mp.mpf(value.numerator)/value.denominator
    return mp.mpf(str(value))


def coefficients():
    endpoint = endpoint_coefficients()
    h, mass1 = endpoint['h'], endpoint['ADM_G']
    gamma = -24*h*h
    q = gamma + 3*mass1
    amplitude = Fraction(16, 35)
    return dict(h=h, ADM_G=mass1, chiral_shift_1c=3*mass1/4,
                binding_shift_1c=gamma, composite_shift_1c=q,
                composite_shift_G=2*q/3, chiral_residue_shift_1c=-24*h*h,
                literal_2r_shift_1c=-48*h*h, paired_2r2_shift_1c=-96*h*h,
                scalar_leading_amplitude=amplitude,
                entropy_G_s6_log_s=-4*q*amplitude/3,
                entropy_G_theta6_log_theta=-q*amplitude/48,
                self_energy_theta6_log_theta=-mass1*amplitude/16,
                binding_theta6_log_theta=-gamma*amplitude/48)


def chiral_data(c, h):
    c, h = number(c), number(h)
    if not all(mp.isfinite(x) for x in (c, h)) or not (c > 25 and 0 < h < (c-1)/32):
        raise ValueError('Require c>25 and 0<h<(c-1)/32 for the light discrete pole')
    Q = mp.sqrt((c-1)/6)
    b = 2/(Q+mp.sqrt(Q*Q-4))
    alpha = 2*h/(Q+mp.sqrt(Q*Q-4*h))
    log_r = 2*mp.log(Q-2*alpha)-mp.log(Q)-mp.log(Q-4*alpha)
    # The two ordinary-gamma ratios avoid implementing Barnes double gamma.
    for t in (b, 1/b):
        base, shift = 1+t*t, 2*t*alpha
        log_r += 2*mp.loggamma(base-shift)-mp.loggamma(base)-mp.loggamma(base-2*shift)
    r = mp.exp(log_r)
    return dict(Q=Q, b=b, alpha=alpha, residue=r,
                binding_dimension=-4*alpha*alpha,
                literal_coefficient_squared=2*r, paired_coefficient_squared=2*r*r)


def validate_interval(epsilon, theta):
    epsilon, theta = number(epsilon), number(theta)
    if not all(mp.isfinite(x) for x in (epsilon, theta)) or not (0 <= epsilon <= 1 and 0 < theta < mp.pi):
        raise ValueError('Require finite 0<=epsilon<=1 and 0<theta<pi')
    return epsilon, theta


def scalar_exchange_surrogate(inverse_c, epsilon, theta, amplitude_shift):
    """Single exchange with linearized CFT data, not a full finite-c entropy."""
    inverse_c, amplitude_shift = number(inverse_c), number(amplitude_shift)
    epsilon, theta = validate_interval(epsilon, theta)
    c = {key: number(value) for key, value in coefficients().items()}
    dimension = 4*c['h']+c['composite_shift_1c']*inverse_c
    if not all(mp.isfinite(x) for x in (inverse_c, amplitude_shift)) or dimension <= 0:
        raise ValueError('Require finite surrogate parameters and positive scalar dimension')
    factor = mp.gamma(mp.mpf('1.5'))*mp.gamma(dimension+1)/mp.gamma(dimension+mp.mpf('1.5'))
    return -epsilon**2*(1+amplitude_shift*inverse_c/2)*factor*mp.sin(theta/2)**(2*dimension)


def scalar_G_coefficient(epsilon, theta, amplitude_shift):
    """Derivative of the leading scalar exchange only; amplitude kept explicit."""
    epsilon, theta = validate_interval(epsilon, theta)
    amplitude_shift = number(amplitude_shift)
    if not mp.isfinite(amplitude_shift):
        raise ValueError('Require finite amplitude shift')
    c = {key: number(value) for key, value in coefficients().items()}
    dimension, s = 4*c['h'], mp.sin(theta/2)
    B = 2*mp.log(s)+mp.digamma(dimension+1)-mp.digamma(dimension+mp.mpf('1.5'))
    return -mp.mpf(2)/3*epsilon**2*c['scalar_leading_amplitude']*s**(2*dimension)*(c['composite_shift_1c']*B+amplitude_shift/2)


def build():
    exact = coefficients()
    adm = json.loads(ADM.read_text())
    mass = next(row['ADM_G_coefficient'] for row in adm['rows'] if row['h'] == 0.75)
    if abs(mass-float(exact['ADM_G'])) > 2e-10:
        raise AssertionError('Endpoint mass input mismatch')
    with mp.workdps(80):
        rows = []
        for h in ('0.6', '0.75', '1.25'):
            for c in (1000, 10000, 100000, 1000000):
                data = chiral_data(c, h)
                rows.append(dict(h=float(h), c=c,
                                 chiral_shift_estimate=float(c*(data['residue']-1)),
                                 literal_shift_estimate=float(c*(data['literal_coefficient_squared']-2)),
                                 paired_shift_estimate=float(c*(data['paired_coefficient_squared']-2)),
                                 binding_shift_estimate=float(c*data['binding_dimension'])))
        derivative_rows = []
        for amplitude in (-54, -27, 7):
            for epsilon in ('0.25', '0.5', '1'):
                theta = mp.mpf('0.2')
                direct = mp.mpf(2)/3*mp.diff(lambda x: scalar_exchange_surrogate(x, epsilon, theta, amplitude), 0)
                analytic = scalar_G_coefficient(epsilon, theta, amplitude)
                derivative_rows.append(dict(amplitude_shift=amplitude, epsilon=float(epsilon),
                                            theta=float(theta), direct_derivative=float(direct),
                                            analytic_derivative=float(analytic)))
    return dict(coefficients={key: str(value) for key, value in exact.items()},
                rows=rows, derivative_rows=derivative_rows,
                source_pdf_sha256=sha(SOURCE), ADM_report_sha256=sha(ADM),
                scope='Conditional leading scalar theta^6 log(theta) boundary coefficient; formal VMFT input',
                normalization_status='Literal 2r differs from two-chirality 2r^2; no full scalar amplitude adopted',
                epsilon_dependence='Quadratic from two distinct replica one-point functions',
                full_entropy_evaluated=False, bulk_log_reproduced=False,
                physical_spin_zero_completion_established=False,
                scalar_nonlog_theta6_complete=False, uniform_finite_G_error_bound=False,
                novelty_established=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = build()
    if args.verify:
        verify(json.loads(OUT.read_text()), result)
        print('Scalar log replay NUMERICAL (not bitwise)')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result['coefficients'], indent=2))
    print('Full entropy evaluated: False; independent bulk log reproduced: False')


if __name__ == '__main__':
    main()

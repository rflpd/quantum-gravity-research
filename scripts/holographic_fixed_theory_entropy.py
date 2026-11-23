#!/usr/bin/env python3
"""Fixed-mixture order-G entropy matching coefficients through interval^4."""

import argparse
from fractions import Fraction
import json

import mpmath as mp

from entropy_remainder_bounds import ROOT, sha
from holographic_static_frequency import verify

OUT = ROOT / 'data/derived/holographic-fixed-theory-entropy-v1/report.json'
ADM = ROOT / 'data/derived/holographic-static-adm-v1/report-v2.json'


def coefficients():
    h = Fraction(3, 4)
    mass1 = -16*h*h*(2*h-1)/(4*h-1)
    return dict(h=h, ADM_G=mass1, linear_theta2=mass1/6,
                linear_theta4=mass1/360, relative_entropy_theta4=2*h*h/45)


def mp_fraction(value):
    return mp.mpf(value.numerator)/value.denominator


def known_terms(epsilon, theta):
    epsilon, theta = mp.mpf(str(epsilon)), mp.mpf(str(theta))
    if not 0 <= epsilon <= 1 or not 0 < theta < mp.pi:
        raise ValueError('Use 0<=epsilon<=1 and 0<theta<pi')
    c = {k: mp_fraction(v) for k, v in coefficients().items()}
    u = theta/2
    modular = 2*epsilon*c['ADM_G']*(1-u/mp.tan(u))
    integral = epsilon*c['ADM_G']*mp.quad(
        lambda phi: (mp.cos(phi)-mp.cos(u))/mp.sin(u), [-u, 0, u])
    stress = epsilon**2*c['relative_entropy_theta4']*theta**4
    polynomial = epsilon*(c['linear_theta2']*theta**2+c['linear_theta4']*theta**4)-stress
    return dict(epsilon=float(epsilon), theta=float(theta),
                modular_G_integral=float(integral), modular_G_exact=float(modular),
                relative_entropy_G_theta4=float(stress),
                entropy_G_theta4_polynomial=float(polynomial),
                known_terms_only=float(modular-stress),
                modular_truncation_error_only=float(modular-stress-polynomial))


def build():
    adm = json.loads(ADM.read_text())
    mass = next(row['ADM_G_coefficient'] for row in adm['rows'] if row['h'] == 0.75)
    if abs(mass-float(coefficients()['ADM_G'])) > 2e-10:
        raise AssertionError('Independent ADM input does not match declared coefficient')
    with mp.workdps(60):
        rows = [known_terms(e, theta) for e in (0.25, 0.5, 1)
                for theta in (0.2, 0.1, 0.05)]
    return dict(rows=rows, coefficients={k: str(v) for k, v in coefficients().items()},
                ADM_report_sha256=sha(ADM),
                scope='Static fixed-endpoint mixture; order-G coefficients through theta^4 only',
                endpoint_scheme='h=3/4, fixed bare mass, semiclassical endpoint benchmark',
                full_entropy_evaluated=False, bulk_order_G_entropy_reproduced=False,
                uniform_finite_G_error_bound=False, cross_theory_density_derivative_assumed=False,
                scalar_theta6_coefficient_claimed=False, novelty_established=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = build()
    if args.verify:
        verify(json.loads(OUT.read_text()), result)
        print('Fixed-theory coefficient replay NUMERICAL (not bitwise)')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result['coefficients'], indent=2))
    print('Rows:', len(result['rows']), 'Full entropy evaluated: False')


if __name__ == '__main__':
    main()

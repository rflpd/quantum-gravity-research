#!/usr/bin/env python3
"""Primary-mixture Fisher coefficient from a normalized four-point function."""

import argparse
import json
import math
import warnings

from scipy.integrate import IntegrationWarning, quad
from scipy.special import digamma, gammaln, hyp2f1

from entropy_remainder_bounds import ROOT, sha
from holographic_relative_entropy import bulk_quadratic
from holographic_static_frequency import verify

OUT = ROOT / 'data/derived/holographic-fourpoint-entropy-v1/report.json'
SOURCE = ROOT / 'data/raw/holographic-moving-entropy-v1/1705.01486v3.pdf'


def validate_angle(angle):
    if not math.isfinite(angle) or not 0 <= angle < math.pi/2:
        raise ValueError('Require 0 <= interval half-angle < pi/2')


def project(angle, connected):
    """Return Q, not D''=2Q; callback is normalized F(z,z)-1 or F1(z,z)."""
    validate_angle(angle)
    amplitude = math.sin(angle)**2

    def integrand(x):
        value = connected(amplitude*(1-x*x))/2
        if not math.isfinite(value):
            raise ArithmeticError('Non-finite connected four-point function')
        return value

    with warnings.catch_warnings():
        warnings.simplefilter('error', IntegrationWarning)
        value, error = quad(integrand, 0, 1, epsabs=1e-22, epsrel=2e-11, limit=300)
    return value, error


def free_connected(z, dimension=1.5):
    """Vacuum-subtracted bilocal correlator, not the connected four-field cumulant."""
    if not math.isfinite(dimension) or dimension <= 1:
        raise ValueError('This scalar benchmark uses dimension > 1')
    if not math.isfinite(z) or not 0 <= z < 1:
        raise ValueError('Require 0 <= z < 1')
    return z**(2*dimension)+(z/(1-z))**(2*dimension)


def stress_connected_G(z, h=0.75):
    if not math.isfinite(h) or h <= 0 or not math.isfinite(z) or not 0 <= z < 1:
        raise ValueError('Require h > 0 and 0 <= z < 1')
    # Two chiral stress blocks: 4h^2/c, with c=3/(2G).
    return (8*h*h/3)*z*z*hyp2f1(2, 2, 4, z)


def power_moment(power):
    if not math.isfinite(power) or power <= 0:
        raise ValueError('Require a positive power')
    return math.sqrt(math.pi)*math.exp(gammaln(power+1)-gammaln(power+1.5))/4


def projected_power(angle, power, logarithm=False):
    validate_angle(angle)
    moment = power_moment(power)
    if angle == 0:
        return 0.0
    value = moment*math.sin(angle)**(2*power)
    if logarithm:
        value *= 2*math.log(math.sin(angle))+digamma(power+1)-digamma(power+1.5)
    return value


def build():
    rows = []
    for dimension in (1.2, 1.5, 2.5):
        for angle in (0.05, 0.15, 0.3, 0.45):
            value, error = project(angle, lambda z: free_connected(z, dimension))
            old = bulk_quadratic(dimension, angle, (192, 384, 16., 26.))['relative_entropy']
            difference = value/old-1
            if abs(difference) > 2e-8:
                raise AssertionError('Four-point and prior free spectral integrals disagree')
            rows.append(dict(dimension=dimension, half_angle=angle, free_Q=value,
                             prior_spectral_Q=old, relative_difference=difference,
                             quadrature_error_estimate=error))
    stress = []
    for angle in (0.02, 0.04, 0.08, 0.15, 0.3, 0.45):
        theta = 2*angle
        value, error = project(angle, stress_connected_G)
        leading = theta**4/40
        through_six = leading+theta**6/840
        stress.append(dict(half_angle=angle, stress_Q1=value,
                           through_theta6=through_six,
                           remainder_after_theta6=value-through_six,
                           quadrature_error_estimate=error))
    return dict(rows=rows, stress_rows=stress, source_sha256=sha(SOURCE),
                free_spectral_script_sha256=sha(ROOT/'scripts/holographic_relative_entropy.py'),
                scope='Quadratic affine-mixture coefficient Q; D=epsilon^2 Q+..., D_second_derivative=2Q',
                stress_theta4='1/40', stress_theta6='1/840',
                full_gravitational_fourpoint_evaluated=False,
                independent_interacting_bulk_entropy_computed=False,
                interaction_log_independently_computed=False,
                finite_G_remainder_controlled=False, novelty_established=False)


def verify_report(old, new):
    verify({k: v for k, v in old.items() if k != 'stress_rows'},
           {k: v for k, v in new.items() if k != 'stress_rows'})
    verify({'rows': old['stress_rows']}, {'rows': new['stress_rows']})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = build()
    if args.verify:
        verify_report(json.loads(OUT.read_text()), result)
        print('Four-point entropy replay NUMERICAL (not bitwise)')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print('Maximum free relative discrepancy:', max(abs(r['relative_difference']) for r in result['rows']))
    print('Known stress Q1: theta^4/40+theta^6/840+...')
    print('Full interacting bulk entropy: False; independently computed interaction log: False')


if __name__ == '__main__':
    main()

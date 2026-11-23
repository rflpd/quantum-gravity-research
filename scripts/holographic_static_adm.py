#!/usr/bin/env python3
"""Known ADM shift from the radial Einstein constraint and KG normalization."""

import argparse
import json
import math
import warnings

from scipy.integrate import IntegrationWarning, quad

from entropy_remainder_bounds import ROOT, sha
from holographic_static_frequency import frequency_shift, verify

OUT = ROOT / 'data/derived/holographic-static-adm-v1/report-v2.json'
SOURCE = ROOT / 'data/raw/holographic-citation-audit-v1/2107.07516v3.pdf'


def background(r, h):
    fmetric = 1+r*r
    mode = fmetric**(-h)/math.sqrt(2*math.pi)
    derivative = -2*h*r/fmetric*mode
    rho = 2*h*(2*h-1)/math.pi*fmetric**(-2*h)
    pressure = 2*h/math.pi*fmetric**(-2*h)
    b1 = 16*h*math.expm1((1-2*h)*math.log(fmetric))
    return fmetric, mode, derivative, rho, pressure, -16*h, b1


def integrate(function):
    with warnings.catch_warnings():
        warnings.simplefilter('error', IntegrationWarning)
        value, error = quad(function, 0, math.inf, epsabs=2e-11, epsrel=2e-11, limit=400)
    if not math.isfinite(value) or not math.isfinite(error):
        raise ArithmeticError('Non-finite quadrature result')
    return value, error


def mass_shift(h):
    if not math.isfinite(h) or h <= 0.5:
        raise ValueError('Standard branch requires finite h > 1/2')

    def mass_integrand(r):
        f, mode, derivative, _, _, _, b1 = background(r, h)
        return 2*math.pi*r*b1*(derivative**2+(2*h/f*mode)**2)

    def redshift_integrand(r):
        f, _, _, rho, _, a1, b1 = background(r, h)
        return 2*math.pi*r*(a1-b1)/(2*f)*rho

    value, error = integrate(mass_integrand)
    redshift, redshift_error = integrate(redshift_integrand)
    # u=(2h-1)log(1+r^2) resolves the slow tail as h approaches 1/2.
    mass0, mass0_error = integrate(lambda u: 2*h*math.exp(-u))
    norm, norm_error = integrate(lambda r: 8*math.pi*h*r/(1+r*r)*background(r, h)[1]**2)
    with warnings.catch_warnings():
        warnings.simplefilter('error', IntegrationWarning)
        frequency = frequency_shift(h)['frequency_G_coefficient']
    result = dict(h=h, ADM_G_coefficient=value, radial_redshift_integral=redshift,
                leading_mass=mass0, KG_norm=norm,
                quadrature_error_estimates=[error, redshift_error, mass0_error, norm_error],
                prior_radial_frequency_G_coefficient=frequency,
                energy_identity_residual=value+redshift-frequency,
                b2_asymptotic_constant=-8*value,
                published_ADM_G_coefficient=-16*h*h*(2*h-1)/(4*h-1))
    if not all(math.isclose(a, b, rel_tol=2e-9, abs_tol=2e-9)
               for a, b in ((value, result['published_ADM_G_coefficient']),
                            (mass0, 2*h), (norm, 1))):
        raise ArithmeticError('ADM point failed normalization or coefficient checks')
    return result


def build():
    rows = [mass_shift(h) for h in (0.6, 0.75, 1, 1.25, 2)]
    for row in rows:
        checks = [(row['ADM_G_coefficient'], row['published_ADM_G_coefficient']),
                  (row['leading_mass'], 2*row['h']), (row['KG_norm'], 1),
                  (row['energy_identity_residual'], 0)]
        if not all(math.isclose(a, b, rel_tol=2e-9, abs_tol=2e-9) for a, b in checks):
            raise AssertionError('ADM benchmark mismatch')
    return dict(rows=rows, source_sha256=sha(SOURCE),
                quadrature_policy='Warnings fail; leading mass uses scaled logarithmic radius',
                method='Integrated Einstein constraint; normalized mode variation cancels',
                scope='Static normal-ordered one-particle semiclassical model, fixed bare mass',
                frequency_used_to_compute_ADM=False, fitted_coefficient=False,
                full_second_order_metric_constructed=False,
                full_order_G_entropy=False, certified_quadrature=False,
                novelty_established=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = build()
    if args.verify:
        verify(json.loads(OUT.read_text()), result)
        print('Static ADM replay NUMERICAL (not bitwise)')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    for row in result['rows']:
        print(row['h'], row['ADM_G_coefficient'], row['energy_identity_residual'])


if __name__ == '__main__':
    main()

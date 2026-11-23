#!/usr/bin/env python3
"""Metric-stress exchange and full linearized Einstein checks for ground modes."""

import argparse
from functools import lru_cache
import json
import math

import numpy as np
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_static_adm import integrate
from holographic_static_frequency import verify
from sgb_linear_metric_operator import compile_jets, linear_action, mixed_ricci

OUT = ROOT / 'data/derived/holographic-covariant-exchange-v1/report.json'
PRIOR = ROOT / 'data/derived/holographic-radial-binding-v1/report.json'


def validate_h(h):
    if not math.isfinite(h) or h <= 0.5:
        raise ValueError('Require finite h>1/2')


def stress_components(r, h, channel):
    F, omega, mass2 = 1+r*r, 2*h, 4*h*(h-1)
    f = F**(-h)/math.sqrt(2*math.pi)
    derivative = -2*h*r*f/F
    if channel == 'number':
        time_product, radial_product, field_product = 2*omega**2*f*f, 2*derivative**2, 2*f*f
    elif channel == 'pair':
        time_product, radial_product, field_product = -omega**2*f*f, derivative**2, f*f
    else:
        raise ValueError('Choose number or pair')
    contracted = -time_product/F+F*radial_product+mass2*field_product
    return (time_product+F*contracted/2, radial_product-contracted/(2*F),
            -r*r*contracted/2, omega*f*derivative)


def response_components(r, h, channel):
    F = 1+r*r
    if channel == 'number':
        return 16*h, -16*h*math.expm1((1-2*h)*math.log(F))/F**2
    if channel == 'pair':
        return -8*h*(2*h-1)/(2*h+1)*F**(-2*h), -8*h*r*r*F**(-2*h-2)
    raise ValueError('Choose number or pair')


def contraction(r, h, channel):
    F = 1+r*r
    tt, rr, _, _ = stress_components(r, h, channel)
    htt, hrr = response_components(r, h, channel)
    return htt*tt/F**2+hrr*F**2*rr


def exchange(h):
    validate_h(h)
    number, number_error = integrate(lambda r: -math.pi*r*contraction(r, h, 'number'))
    pair, pair_error = integrate(lambda r: -2*math.pi*r*contraction(r, h, 'pair'))
    return dict(h=h, number_exchange_G=number, pair_exchange_G=pair,
                connected_exchange_G=number+pair,
                quadrature_error_estimates=[number_error, pair_error])


def gauge_contraction(r, h, channel, include_tr=True):
    F, xi = 1+r*r, r/(1+r*r)**2
    xi_prime = (1-3*r*r)/F**3
    htt, hrr, haa = -2*r*xi, -2*r*xi/F**2+2*xi_prime/F, 2*r*xi
    tt, rr, aa, mixed_amplitude = stress_components(r, h, channel)
    result = htt*tt/F**2+hrr*F**2*rr+haa*aa/r**4
    if channel == 'pair' and include_tr:
        result -= 2*(4*h)*xi/F*mixed_amplitude
    return r*result


@lru_cache(maxsize=1)
def compiled_jets():
    h, t, r = sp.symbols('h t r', real=True)
    F = 1+r*r
    # Reuse the existing 4D jet operator with an inert flat spectator.
    # Ordering [angle,t,r,spectator] puts derivatives on its active indices 1,2.
    background = sp.diag(r*r, -F, 1/F, 1)
    number = sp.diag(0, 16*h, 16*h*(1-F**(1-2*h))/F**2, 0)
    pair = sp.diag(0, -8*h*(2*h-1)/(2*h+1)*F**(-2*h),
                   -8*h*r*r*F**(-2*h-2), 0)*sp.cos(4*h*t)
    xi = r/F**2*sp.cos(4*h*t)
    gauge = sp.zeros(4)
    coords = (sp.Symbol('angle'), t, r, sp.Symbol('spectator'))
    for i in range(4):
        for j in range(4):
            gauge[i, j] = xi*sp.diff(background[i, j], r)
            gauge[i, j] += background[2, j]*sp.diff(xi, coords[i])
            gauge[i, j] += background[i, 2]*sp.diff(xi, coords[j])
    return {key: compile_jets(metric, h, t, r) for key, metric in
            (('background', background), ('number', number), ('pair', pair), ('gauge', gauge))}


def source_matrix(h, t, r, channel):
    F = 1+r*r
    tt, rr, aa, mixed_amplitude = stress_components(r, h, channel)
    phase = 1 if channel == 'number' else math.cos(4*h*t)
    covariant = np.diag([aa*phase, tt*phase, rr*phase])
    if channel == 'pair':
        covariant[1, 2] = covariant[2, 1] = -mixed_amplitude*math.sin(4*h*t)
    return 8*math.pi*covariant @ np.diag([1/r**2, -1/F, F])


def field_equation_check(h, t, r, channel, scale=1):
    validate_h(h)
    if not math.isfinite(r) or r <= 0 or not math.isfinite(t):
        raise ValueError('Use finite coordinates with r>0')
    if channel not in ('number', 'pair', 'gauge'):
        raise ValueError('Unknown channel')
    funcs = compiled_jets()
    base = np.asarray(funcs['background'](h, t, r), dtype=float)
    perturbation = scale*np.asarray(funcs[channel](h, t, r), dtype=float)
    # For mixed indices the cosmological term is a constant Kronecker delta.
    delta_ricci = linear_action(base, perturbation)
    delta_einstein = delta_ricci[:3, :3]-np.eye(3)*np.trace(delta_ricci)/2
    source = np.zeros((3, 3)) if channel == 'gauge' else source_matrix(h, t, r, channel)
    alternate = linear_action(base, perturbation, step=1e-20)
    background_error = np.max(abs(mixed_ricci(base)[:3, :3]+2*np.eye(3)))
    return dict(h=h, t=t, r=r,
                einstein_residual=float(np.max(abs(delta_einstein-source))),
                complex_step_difference=float(np.max(abs(delta_ricci-alternate))),
                background_ricci_residual=float(background_error))


def build():
    prior = json.loads(PRIOR.read_text())
    rows = []
    for h in (0.6, 0.75, 1, 1.25, 2):
        row = exchange(h)
        reference = next(item for item in prior['rows'] if item['h'] == h)
        row['radial_comparison_G'] = reference['connected_binding_G']
        row['difference_from_radial'] = row['connected_exchange_G']-row['radial_comparison_G']
        for key, target in (('connected_exchange_G', 'connected_binding_G'),
                            ('number_exchange_G', 'static_channel_G'), ('pair_exchange_G', 'pair_channel_G')):
            if not math.isclose(row[key], reference[target], rel_tol=2e-9, abs_tol=2e-9):
                raise AssertionError('Covariant exchange and radial channel disagree')
        row['gauge_number_integral'] = integrate(lambda r: gauge_contraction(r, h, 'number'))[0]
        row['gauge_pair_integral'] = integrate(lambda r: gauge_contraction(r, h, 'pair'))[0]
        row['gauge_pair_without_tr_negative_control'] = integrate(lambda r: gauge_contraction(r, h, 'pair', False))[0]
        if max(abs(row['gauge_number_integral']), abs(row['gauge_pair_integral'])) > 1e-10:
            raise AssertionError('Pure-gauge exchange failed to cancel')
        rows.append(row)
    checks = {}
    for channel in ('number', 'pair', 'gauge'):
        checks[channel] = [field_equation_check(h, t, r, channel)
                           for h in (0.6, 0.75, 1.25)
                           for t, r in ((0, 0.3), (0.17, 0.8), (0.4, 2), (0.63, 5))]
        if max(row['einstein_residual'] for row in checks[channel]) > 2e-9:
            raise AssertionError('Full linearized Einstein equations failed')
    return dict(rows=rows, field_equation_checks=checks, prior_report_sha256=sha(PRIOR),
                curvature_helper_sha256=sha(ROOT/'scripts/sgb_linear_metric_operator.py'),
                scope='Sourced covariant tree exchange for four lowest scalar modes, not arbitrary boundary correlator',
                matter_scheme='Real minimally coupled scalar; no added quartic; same source-free reflecting boundary',
                uses_prior_binding_to_compute_exchange=False,
                connected_tree_exchange_matches_radial=True,
                full_boundary_correlator_computed=False, independent_bulk_entropy_computed=False,
                full_order_G_entropy=False, novelty_established=False)


def verify_report(old, new):
    key = 'field_equation_checks'
    verify({k: v for k, v in old.items() if k != key},
           {k: v for k, v in new.items() if k != key})
    if old[key].keys() != new[key].keys():
        raise AssertionError('Field-equation channels differ')
    for channel in old[key]:
        verify({'rows': old[key][channel]}, {'rows': new[key][channel]})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = build()
    if args.verify:
        verify_report(json.loads(OUT.read_text()), result)
        print('Covariant exchange replay NUMERICAL (not bitwise)')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    for row in result['rows']:
        print(row['h'], row['connected_exchange_G'], row['difference_from_radial'])
    print('Full boundary correlator: False; independent bulk entropy: False')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Audit printed response formulas and exact photon-orbit geometry, not QNMs."""

import argparse
from datetime import datetime, timezone
from fractions import Fraction as F
import itertools
import json
from pathlib import Path
import signal
import time

from audit_curved_response_sources import (CONFIG_HASH, CONTRACT_HASH, OUTPUT,
    ROOT, digest, load_config, verify_retained)
from heavy_curvature_reach import check_weyl, weyl_tensor
from retarded_response_calibration import finite, tensor_density
import mpmath as mp
import numpy as np


def polarization_matrix(values):
    if len(values) != 2 or any(len(row) != 2 for row in values):
        raise ValueError('Expected 2x2 polarization')
    if any(type(v) is not int for row in values for v in row):
        raise ValueError('Use integer polarization entries for this exact audit')
    if values[0][1] != values[1][0] or values[0][0]+values[1][1] != 0:
        raise ValueError('Expected symmetric traceless polarization')
    return values


def flat_contraction(left, right, prefactor=F(1, 16)):
    left, right = polarization_matrix(left), polarization_matrix(right)
    total = 0
    for i, j, k, l in itertools.product(range(2), repeat=4):
        bracket = int(i == j)*int(k == l)+int(i == k)*int(j == l)+int(i == l)*int(j == k)
        total += left[i][j]*right[k][l]*bracket
    return prefactor*total


def threshold_identity():
    # xi=(1+beta*y)/2 leaves a polynomial integral on [-1,1].
    polynomial = {0: F(1), 2: F(-2), 4: F(1)}
    integral = sum(c*F(2, power+1) for power, c in polynomial.items())
    return {'polynomial_even_coefficients': {str(k): v for k, v in polynomial.items()},
            'integral_minus1_plus1': integral,
            'coefficient_s_squared_beta_fifth': integral/F(32),
            'exponential_t_squared_coefficient_per_a_squared': F(-1, 2),
            'threshold_beta_power_from_phase': 5,
            'threshold_beta_power_from_TT_vertex_and_phase_space': 4+1,
            'threshold_beta_power_printed_4_13': 1,
            'pass': integral/F(32) == F(1, 30)}


def angular_TT_average(polarization):
    polarization = polarization_matrix(polarization)
    total = F(0)
    for i, j, k, l in itertools.product(range(2), repeat=4):
        moment = F(int(i == j)*int(k == l)+int(i == k)*int(j == l)
                   + int(i == l)*int(j == k), 15)
        total += polarization[i][j]*polarization[k][l]*moment
    return total


def threshold_row(s, mass=1, tolerance='1e-45'):
    s, mass = finite(s, True), finite(mass, True)
    tolerance = finite(tolerance, True)
    if s <= 4*mass**2:
        beta = printed = exact = quadrature = mp.mpf(0)
        ratio = None
    else:
        beta = mp.sqrt(1-4*mass**2/s)
        printed = mass**4*beta
        exact = s**2*beta**5/30
        low, high = (1-beta)/2, (1+beta)/2
        quadrature = mp.quad(lambda x: (mass**2-s*x*(1-x))**2, [low, mp.mpf('.5'), high])
        ratio = exact/printed
    density = tensor_density(s, mass)
    from_density = 32*mp.pi**2*density
    scale = max(mp.mpf(1), abs(exact))
    return {'s_over_mass_squared': s/mass**2, 'mass': mass, 'beta': beta,
            'printed_4_13_shape_without_G_over_4omega_squared': printed,
            'integrated_offshell_phase_shape': exact,
            'direct_parameter_quadrature': quadrature,
            'AMP_tensor_density': density, '32pi_squared_times_AMP_density': from_density,
            'phase_shape_over_printed_shape': ratio,
            'relative_or_absolute_quad_residual': abs(exact-quadrature)/scale,
            'relative_or_absolute_density_residual': abs(exact-from_density)/scale,
            'pass': bool(abs(exact-quadrature)/scale < tolerance and abs(exact-from_density)/scale < tolerance)}


def photon_orbit_geometry():
    tensor = weyl_tensor([-2, 1, 0, 0, 0, 0, 0, 0, 0, 0])
    check_weyl(tensor)
    reduced_ray = (1, 0, 0, 1)
    # C scales as M/r^3=1/27; k=sqrt(3)*(1,0,0,1), so C*k*k scales by 1/9.
    screen = (1, 2)
    tidal = [[F(sum(int(tensor[i, b, j, d])*reduced_ray[b]*reduced_ray[d]
                       for b, d in itertools.product(range(4), repeat=2)), 9)
              for j in screen] for i in screen]
    r, b_squared = F(3), F(27)
    f = 1-F(2)/r
    effective_V = b_squared*(r**-2-2*r**-3)
    derivative_V = b_squared*(-2*r**-3+6*r**-4)
    second_V = b_squared*(6*r**-4-24*r**-5)
    affine_growth_squared = -second_V/2
    dt_du = 1/f
    coordinate_growth_squared = affine_growth_squared/dt_du**2
    orbital_frequency_squared = (b_squared/r**4)/dt_du**2
    return {'units': 'M=1, E=1; general H has dimensions M^-2',
            'k_over_sqrt3_orthonormal': list(reduced_ray),
            'ray_norm': -reduced_ray[0]**2+sum(v*v for v in reduced_ray[1:]),
            'tidal_radial_polar': tidal, 'R_uu': tidal[0][0]+tidal[1][1],
            'effective_V': effective_V, 'effective_V_prime': derivative_V,
            'effective_V_second': second_V, 'affine_growth_squared': affine_growth_squared,
            'dt_du': dt_du, 'coordinate_growth_squared': coordinate_growth_squared,
            'orbital_frequency_squared': orbital_frequency_squared,
            'screen_transport': 'Radial static screen derivative along k is proportional to k at r=3M; polar screen derivative is zero. Screen classes are parallel transported.',
            'pass': (tidal == [[F(-1, 3), F(0)], [F(0), F(1, 3)]]
                     and effective_V == 1 and derivative_V == 0
                     and affine_growth_squared == -tidal[0][0]
                     and coordinate_growth_squared == orbital_frequency_squared == F(1, 27))}


def scale_row(mass_M, ell):
    if type(mass_M) is not int or mass_M <= 0 or type(ell) is not int or ell < 2:
        raise ValueError('Require positive integer mM and integer ell>=2')
    L = F(2*ell+1, 2)
    return {'mM': mass_M, 'ell': ell,
            'sigma_squared_over_mass_squared': F(1, 3*mass_M**2),
            'sigma_squared_over_leading_omega_squared': 9/L**2,
            'eta_omega_sigma_over_mass_squared': L/(9*mass_M**2),
            'low_ell_outside_eikonal_regime': ell == 2,
            'validity_certified': False,
            'physical_response': None}


def calculate(config):
    calc = config['calculation']
    pol = calc['polarizations']
    flat = [[flat_contraction(p, q) for q in pol] for p in pol]
    later = [[F(4*int(i == j)) for j in range(2)] for i in range(2)]
    normalization = {'printed_equations': ['2.7', '3.29', '3.31', '3.32', '3.33'],
                     'literal_printed_contraction': flat, 'later_claimed_flat_limit': later,
                     'diagonal_later_over_literal': later[0][0]/flat[0][0],
                     'flat_kernel_after_printed_subtraction': [[flat[i][j]-later[i][j] for j in range(2)] for i in range(2)],
                     'source_flat_consistency_pass': flat == later,
                     'audit_arithmetic_pass': flat == [[F(1, 4), F(0)], [F(0), F(1, 4)]]}
    identity = threshold_identity()
    angular = [angular_TT_average(p) for p in pol]
    thresholds = [threshold_row(s, mp.sqrt(calc['mass_squared']), calc['quadrature_tolerance'])
                  for s in calc['s_over_mass_squared']]
    geometry = photon_orbit_geometry()
    scales = [scale_row(mass, ell) for mass, ell in itertools.product(calc['mass_times_M'], calc['ell'])]
    return {'status': 'CONSISTENCY_AUDIT_ONLY_SOURCE_ISSUES_UNRESOLVED',
            'flat_normalization': normalization, 'threshold_identity': identity,
            'angular_average_Pij_ni_nj_squared': angular,
            'threshold_cases': thresholds, 'photon_orbit_geometry': geometry, 'scale_cases': scales,
            'all_audit_checks_pass': (normalization['audit_arithmetic_pass'] and identity['pass']
                                      and angular == [F(4, 15), F(4, 15)]
                                      and geometry['pass'] and all(row['pass'] for row in thresholds)),
            'curved_kernel_eligible_for_prediction': False,
            'absolute_loop_normalization': None, 'physical_gravitational_QNM_shift': None,
            'omitted_term_error_bound': None, 'observational_likelihood': None,
            'limitations': ['Checks concern arXiv v2; publisher PDF not verified.',
                            'Shape comparison is not a complete off-shell loop calculation or author-confirmed correction.',
                            'Independent external replication and novelty review have not been obtained.',
                            'Leading eikonal real-frequency estimate is not a QNM solution or an error bound.',
                            'No mixed-tidal response integral or observational forecast executed.']}


def serial(value):
    if isinstance(value, mp.mpf):
        return mp.nstr(value, 55)
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {key: serial(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(item) for item in value]
    return value


def timeout_handler(signum, frame):
    raise TimeoutError('Curved-response consistency wall ceiling exceeded')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', required=True)
    parser.parse_args()
    config = load_config()
    sources, missing = verify_retained(config)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    created, started = datetime.now(timezone.utc), time.monotonic()
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(config['resources']['numerical_wall_seconds_max'])
    failure = None
    try:
        with mp.workdps(config['calculation']['mpmath_dps']):
            result = serial(calculate(config))
        if not result['all_audit_checks_pass']:
            failure = ValueError('Arithmetic audit check failed; retain ledger')
    except Exception as error:
        failure = error
        result = {'status': 'FAILED_PRESERVED', 'error': f'{type(error).__name__}: {error}'}
    finally:
        signal.alarm(0)
    result.update(created_utc=created.isoformat(), config_sha256=CONFIG_HASH,
                  contract_sha256=CONTRACT_HASH, script_sha256=digest(Path(__file__).read_bytes()),
                  source_audit_script_sha256=digest((ROOT/'scripts/audit_curved_response_sources.py').read_bytes()),
                  dependencies=config['dependencies'], sources=sources, missing_sources=missing,
                  elapsed_seconds=time.monotonic()-started, workers=1, new_acquisition_bytes=0,
                  versions={'mpmath': mp.__version__, 'numpy': np.__version__})
    payload = json.dumps(result, indent=2, allow_nan=False)+'\n'
    if len(payload.encode()) > config['resources']['derived_bytes_max']:
        raise ValueError('Consistency ledger output ceiling exceeded')
    path = OUTPUT/f'consistency_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
    with path.open('x') as stream:
        stream.write(payload)
    print(json.dumps({'report': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
                      'bytes': path.stat().st_size, 'status': result['status'],
                      'elapsed_seconds': result['elapsed_seconds']}, indent=2))
    if failure:
        raise failure


if __name__ == '__main__':
    main()

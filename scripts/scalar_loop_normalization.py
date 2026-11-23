#!/usr/bin/env python3
"""Derive the known scalar-loop flat tensor response from vertices and a bubble."""

import argparse
from datetime import datetime, timezone
from fractions import Fraction as F
import itertools
import json
import math
from pathlib import Path
import shutil
import signal
import time

from geometry_bridge_benchmark import ROOT, check_budget, digest
from retarded_response_calibration import (finite, finite_complex, fhat_closed,
                                           series_coefficients, tensor_density)
import mpmath as mp

CONFIG = ROOT/'config/discovery_scalar_loop_v1.json'
CONTRACT = ROOT/'docs/scalar_loop_contract_20260918.md'
CONFIG_HASH = '3af068b76b8d6bd1a4f0573db76661295f008edd52206abb9e367eb18c2c93b1'
CONTRACT_HASH = '52865ea617edfd6c2a969305d6827383e32c9fe030726444f262325f001dda3b'
OUTPUT = ROOT/'data/derived/scalar-loop-v1'
SIGNS = (-1, 1, 1, 1)


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen scalar-loop inputs changed')
    config = json.loads(CONFIG.read_text())
    check_budget(config, shutil.disk_usage(ROOT).free-config['resources']['additional_metadata_reserve_bytes'])
    for name, expected in config['dependencies'].items():
        if digest((ROOT/name).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {name}')
    return config


def gaussian_normalization(polarization):
    p = polarization
    if len(p) != 2 or any(len(row) != 2 for row in p):
        raise ValueError('Expected 2x2 polarization')
    if any(type(v) is not int for row in p for v in row):
        raise ValueError('Expected integer polarization entries')
    norm = sum(v*v for row in p for v in row)
    if p[0][1] != p[1][0] or p[0][0]+p[1][1] != 0 or norm == 0:
        raise ValueError('Require nonzero symmetric traceless polarization')
    moment = sum(p[a][b]*p[c][d]*(int(a == b)*int(c == d)
                 + int(a == c)*int(b == d)+int(a == d)*int(b == c))
                 for a, b, c, d in itertools.product(range(2), repeat=4))
    projected = 2*F(1, 16)*F(1, 4)*moment
    return {'polarization': p, 'norm_squared': norm, 'delta_contraction': moment,
            'wick_factor': 2, 'gaussian_measure_without_pi_squared': F(1, 16),
            'fourth_moment_coefficient': F(1, 4),
            'projected_proper_time_coefficient_without_pi_squared': projected,
            'tensor_channel_coefficient_without_pi_squared': projected/norm,
            'proper_time_power': 1-2-2,
            'pass': projected/norm == F(1, 16)}


def dot(p, q):
    return sum(F(sign)*a*b for sign, a, b in zip(SIGNS, p, q))


def stress_vertex(p, pprime, mass, xi=F(0)):
    if len(p) != 4 or len(pprime) != 4:
        raise ValueError('Expected two four-momenta')
    if any(type(v) is not int for v in (*p, *pprime, mass)):
        raise ValueError('Use integer momenta and mass for exact Ward checks')
    if mass <= 0 or p[0] <= 0 or pprime[0] <= 0 or dot(p, p) != -mass**2 or dot(pprime, pprime) != -mass**2:
        raise ValueError('Require equal-mass positive-energy on-shell particles')
    xi = F(xi)
    q = [a+b for a, b in zip(p, pprime)]
    lower_p = [s*v for s, v in zip(SIGNS, p)]
    lower_pp = [s*v for s, v in zip(SIGNS, pprime)]
    lower_q = [s*v for s, v in zip(SIGNS, q)]
    q2 = dot(q, q)
    vertex = [[-(lower_p[a]*lower_pp[b]+lower_p[b]*lower_pp[a])
               + F(SIGNS[a]*int(a == b))*(dot(p, pprime)-mass**2)
               + 2*xi*(lower_q[a]*lower_q[b]-F(SIGNS[a]*int(a == b))*q2)
               for b in range(4)] for a in range(4)]
    return q, vertex


def tt_project(tensor, q):
    q2 = dot(q, q)
    if q2 >= 0:
        raise ValueError('This audit uses the timelike spin-2 projector only')
    lower = [s*v for s, v in zip(SIGNS, q)]
    theta = [[F(SIGNS[a]*int(a == b))-F(lower[a]*lower[b], q2)
              for b in range(4)] for a in range(4)]
    return [[sum((F(1, 2)*(theta[a][c]*theta[b][d]+theta[a][d]*theta[b][c])
                  -theta[a][b]*theta[c][d]/3)*SIGNS[c]*SIGNS[d]*tensor[c][d]
                 for c, d in itertools.product(range(4), repeat=2))
             for b in range(4)] for a in range(4)]


def ward_row(pair, xi):
    q, vertex = stress_vertex(pair['p'], pair['pprime'], pair['mass'], F(xi))
    _, minimal = stress_vertex(pair['p'], pair['pprime'], pair['mass'])
    ward = [sum(q[a]*vertex[a][b] for a in range(4)) for b in range(4)]
    projected, reference = tt_project(vertex, q), tt_project(minimal, q)
    return {'pair': pair, 'xi': xi, 'q': q, 'q_squared': dot(q, q),
            'q_contraction': ward, 'TT_improvement_difference': [[projected[a][b]-reference[a][b]
               for b in range(4)] for a in range(4)],
            'pass': all(value == 0 for value in ward) and projected == reference}


def j_subtracted(b, frequency_sign=1):
    b = finite_complex(b)
    if type(frequency_sign) is not int or frequency_sign not in (-1, 1):
        raise ValueError('Frequency sign must be +1 or -1')
    a = 1+b
    if a == 0:
        logarithmic = mp.mpc(0)
    elif a.imag == 0 and a.real < 0:
        logarithmic = a*a*(mp.log(-a.real)-frequency_sign*1j*mp.pi)
    else:
        logarithmic = a*a*mp.log1p(b)
    return -logarithmic/2+b/2+3*b*b/4


def bubble_parameter(q, mass=1, frequency_sign=1):
    q, mass = finite_complex(q), finite(mass, True)
    if type(frequency_sign) is not int or frequency_sign not in (-1, 1):
        raise ValueError('Frequency sign must be +1 or -1')
    points = [mp.mpf(0), mp.mpf('.5'), mp.mpf(1)]
    if q.imag == 0 and q.real < -4:
        beta = mp.sqrt(1+4/q.real)
        points = [0, (1-beta)/2, mp.mpf('.5'), (1+beta)/2, 1]
    return mass**4/(16*mp.pi**2)*mp.quad(lambda xi: j_subtracted(q*xi*(1-xi), frequency_sign), points)


def parameter_row(q, tolerance, frequency_sign=1):
    q = finite_complex(q)
    bubble = bubble_parameter(q, frequency_sign=frequency_sign)
    reference = -q*q*fhat_closed(q, frequency_sign)/(960*mp.pi**2)
    residual = abs(bubble-reference)/max(mp.mpf(1), abs(reference))
    return {'q': q, 'frequency_sign_for_real_cut': frequency_sign,
            'independent_bubble': bubble, 'saved_spectral_closed_form': reference,
            'scaled_residual': residual, 'pass': bool(residual < tolerance)}


def coefficient_rows(count):
    if type(count) is not int or not 1 <= count <= 32:
        raise ValueError('Require an integer coefficient count from 1 to 32')
    reference = series_coefficients(count)
    result = []
    for j in range(3, count+3):
        beta_integral = F(math.factorial(j)**2, math.factorial(2*j+1))
        coefficient = F((-1)**j, 16*j*(j-1)*(j-2))*beta_integral
        old = -reference[j-3]/960
        result.append({'q_power': j, 'beta_integral': beta_integral,
                       'Pi_times_pi_squared_over_m4_coefficient': coefficient,
                       'saved_form_factor_conversion': old, 'pass': coefficient == old})
    return result


def phase_space_row(s):
    s = finite(s, True)
    if s <= 4:
        beta, p2 = mp.mpf(0), mp.mpf(0)
    else:
        beta, p2 = mp.sqrt(1-4/s), s/4-1
    identical, full_phase_space, vertex_squared = mp.mpf('.5'), beta/(8*mp.pi), 16*p2*p2/15
    W_projected = identical*full_phase_space*vertex_squared
    W_tensor = W_projected/2
    density = W_tensor/(2*mp.pi)
    reference = tensor_density(s)
    return {'s_over_m2': s, 'beta': beta, 'p_squared_over_m2': p2,
            'identical_particle_factor': identical, 'integrated_two_body_phase_space': full_phase_space,
            'angular_averaged_stress_vertex_squared': vertex_squared,
            'Wightman_projected': W_projected, 'Wightman_tensor': W_tensor,
            'density_from_phase_space': density, 'AMP_density': reference,
            'absolute_residual': abs(density-reference)}


def kubo_row(energy, frequency, tolerance):
    energy, frequency = finite(energy, True), finite_complex(frequency)
    if frequency.imag <= 0:
        raise ValueError('Kubo quadrature requires Im(frequency)>0')
    upper = mp.mpf(160)
    integral = mp.quad(lambda t: 2*mp.sin(energy*t)*mp.exp(1j*frequency*t), [0, 1, 10, 40, 80, upper])
    exact = 2*energy/(energy**2-frequency**2)
    tail_bound = 2*mp.exp(-frequency.imag*upper)/frequency.imag
    return {'energy': energy, 'frequency': frequency, 'integrated_i_theta_commutator': integral,
            'analytic_retarded_transform': exact, 'tail_absolute_bound': tail_bound,
            'absolute_residual': abs(integral-exact),
            'pass': bool(abs(integral-exact) <= tolerance+tail_bound),
            'sign_note': 'Fourier transform uses exp(+i frequency*t); C_R=i theta <[O(t),O(0)]>'}


def contour_audit():
    # For the constant flat kernel, J_full=2i Im(J_half).
    n_prefactor_over_G_over_pi = F(-1, 2)
    whole_line_prefactor_over_iG_over_pi = -n_prefactor_over_G_over_pi/2
    return {'half_line_n_prefactor_over_G_over_pi': n_prefactor_over_G_over_pi,
            'derived_whole_line_Imn_prefactor_over_iG_over_pi': whole_line_prefactor_over_iG_over_pi,
            'printed_4_10_whole_line_prefactor_over_iG_over_pi': F(1, 2),
            'printed_over_required': F(1, 2)/whole_line_prefactor_over_iG_over_pi,
            'source_whole_half_line_consistency_pass': whole_line_prefactor_over_iG_over_pi == F(1, 2),
            'scope': 'Constant flat kernel test only; curved conjugate-point contour not certified'}


def calculate(config):
    c = config['calculation']
    tol = mp.mpf(c['comparison_tolerance'])
    gaussians = [gaussian_normalization(p) for p in c['polarizations']]
    wards = [ward_row(pair, xi) for pair, xi in itertools.product(c['momentum_pairs'], c['improvement_xi'])]
    parameters = []
    for q in c['real_q']:
        signs = c['cut_frequency_signs'] if mp.mpf(q) <= -4 else [1]
        parameters.extend(parameter_row(q, tol, sign) for sign in signs)
    parameters.extend(parameter_row(mp.mpc(*q), tol) for q in c['complex_q'])
    coefficients = coefficient_rows(c['local_coefficients_count'])
    phases = [phase_space_row(s) for s in c['s_over_m2']]
    for row in phases:
        row['pass'] = bool(row['absolute_residual'] < tol)
    kubo = [kubo_row(c['kubo_energy'], mp.mpc(*z), mp.mpf(c['kubo_tolerance'])) for z in c['kubo_frequencies']]
    return {'status': 'KNOWN_FLAT_RESPONSE_DERIVED_CURVED_RESPONSE_UNRESOLVED',
            'gaussian_normalizations': gaussians, 'on_shell_Ward_checks': wards,
            'parameter_cases': parameters, 'local_coefficients': coefficients,
            'phase_space_cases': phases, 'Kubo_convention_checks': kubo,
            'whole_half_line_audit': contour_audit(),
            'all_checks_pass': all(row['pass'] for group in (gaussians, wards, parameters, coefficients, phases, kubo) for row in group),
            'known_flat_tensor_normalization_reproduced': True,
            'curved_kernel': None, 'physical_gravitational_QNM_shift': None,
            'full_curved_Ward_identity': None, 'full_curvature_operator_matching': None,
            'limitations': ['Local independent derivation routes, not external independent replication or a novel result.',
                            'Nonlocal flat TT response only; local polynomial counterterms fixed by stated three subtractions.',
                            'On-shell vertex Ward check is not the complete curved off-shell Ward/contact identity.',
                            'No full curved kernel repair, mixed-tidal integral, physical QNM shift or data fit.']}


def serial(value):
    if isinstance(value, mp.mpf):
        return mp.nstr(value, 60)
    if isinstance(value, mp.mpc):
        return {'real': mp.nstr(value.real, 60), 'imag': mp.nstr(value.imag, 60)}
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {key: serial(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(item) for item in value]
    return value


def timeout_handler(signum, frame):
    raise TimeoutError('Scalar-loop normalization wall ceiling exceeded')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', required=True)
    parser.parse_args()
    config = load_config()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    created, started = datetime.now(timezone.utc), time.monotonic()
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(config['resources']['numerical_wall_seconds_max'])
    failure = None
    try:
        with mp.workdps(config['calculation']['mpmath_dps']):
            result = serial(calculate(config))
        if not result['all_checks_pass']:
            failure = ValueError('Normalization checks failed; retain ledger')
    except Exception as error:
        failure = error
        result = {'status': 'FAILED_PRESERVED', 'error': f'{type(error).__name__}: {error}'}
    finally:
        signal.alarm(0)
    result.update(created_utc=created.isoformat(), config_sha256=CONFIG_HASH,
                  contract_sha256=CONTRACT_HASH, script_sha256=digest(Path(__file__).read_bytes()),
                  dependencies=config['dependencies'], elapsed_seconds=time.monotonic()-started,
                  workers=1, new_acquisition_bytes=0, cumulative_counted_acquisition_bytes=2173319389,
                  versions={'mpmath': mp.__version__})
    payload = json.dumps(result, indent=2, allow_nan=False)+'\n'
    if len(payload.encode()) > config['resources']['derived_bytes_max']:
        raise ValueError('Scalar-loop ledger ceiling exceeded')
    path = OUTPUT/f'normalization_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
    with path.open('x') as stream:
        stream.write(payload)
    print(json.dumps({'report': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
                      'bytes': path.stat().st_size, 'status': result['status'],
                      'elapsed_seconds': result['elapsed_seconds']}, indent=2))
    if failure:
        raise failure


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Bounded, offline power-counting audit of the saved RN response pilot."""

import argparse
from datetime import datetime, timezone
from fractions import Fraction
import json
from pathlib import Path
import shutil
import signal
import time

import mpmath as mp

from rn_response_pilot import ROOT, digest, unpair
from verify_rn_response_pilot import verify_manifest

CONFIG = ROOT / 'config/discovery_rn_validity_v1.json'
CONTRACT = ROOT / 'docs/rn_validity_contract_20260918.md'
CONFIG_HASH = 'd29b38d623ca4f2d0ce938ec177360dbd4dca0971f5d1b3f8d5ccc4bee51758f'
CONTRACT_HASH = 'f0a128b07a1b6307ddef2a18a7b74fe8e8c5bf5be6c8703eafb23f39fe6dc1fe'
SOURCE = ROOT / 'data/derived/rn-response-pilot-v1/run_20260918T131931992807Z'
OUTPUT = ROOT / 'data/derived/rn-validity-v1'


def number(value, positive=False):
    value = mp.mpf(value)
    if not mp.isfinite(value) or (positive and value <= 0):
        raise ValueError('Nonfinite or nonpositive input')
    return value


def serial(value):
    if isinstance(value, mp.mpf):
        return mp.nstr(value, 40)
    if isinstance(value, dict):
        return {key: serial(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(item) for item in value]
    return value


def load_inputs():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path) != expected:
            raise ValueError(f'Frozen input changed: {path}')
    config = json.loads(CONFIG.read_text())
    for name, expected in config['dependencies'].items():
        if digest(ROOT / name) != expected:
            raise ValueError(f'Dependency changed: {name}')
    if shutil.disk_usage(ROOT).free < config['resources']['free_disk_bytes_min']:
        raise ValueError('Free disk reserve not met')
    count = verify_manifest(SOURCE)
    if count != 86:
        raise ValueError('Unexpected source artifact count')
    rows = json.loads((SOURCE / 'matching.json').read_text())['rows']
    expected = {(p, q) for p in ('minus', 'plus') for q in ('0.3', '0.6')}
    if len(rows) != 4 or {(r['parity'], r['Q']) for r in rows} != expected:
        raise ValueError('Saved setting coverage mismatch')
    if any(value is not None for value in config['unknowns'].values()):
        raise ValueError('Unspecified physical inputs must remain null')
    return config, rows, count


def matter_envelope(a, b, config):
    a, b = number(a), number(b)
    pad = number(config['numerical_coefficient_padding'], positive=True)
    if b + pad >= 0:
        raise ValueError('Negative four-photon coefficient not protected by padding')
    positive_a = max(a + pad, mp.mpf(0))
    screens = config['domain_screens']
    maximum = number(screens['lambda_e2_over_16pi2_max'], True)
    minimum = number(screens['u_mM_min'], True)
    return {
        'a': a, 'b': b, 'b_plus_padding': b + pad,
        'leading_matter_positive_envelope': maximum * positive_a / (180 * minimum**2),
        'necessary_lambda_over_u2_for_rho_ge_one': 180 / positive_a if positive_a else None,
        'rho_ge_one_excluded_if_padded_coefficients_hold': maximum * positive_a / (180 * minimum**2) < 1,
        'rigorously_certified_numerical_bound': False,
        'total_EFT_bound': None,
    }


def eh_ratios():
    # Proper-time integration multiplies the sixth-order term by Gamma(4)=6.
    dirac = Fraction(2, 945) * 6 / Fraction(1, 45)
    scalar = Fraction(31, 15120) * 6 / Fraction(7, 360)
    if dirac != Fraction(4, 7) or scalar != Fraction(31, 49):
        raise ValueError('Euler-Heisenberg series mismatch')
    return {'dirac': dirac, 'scalar': scalar}


def geometry(q, recipe, omega):
    q = number(q, True)
    if q >= 1 or not mp.isfinite(omega) or mp.im(omega) >= 0:
        raise ValueError('Require subextremal charged background and damped mode')
    u, loop = number(recipe['u'], True), number(recipe['lambda'], True)
    R = 1 + mp.sqrt(1 - q*q)
    if ('z' in recipe) == ('epsilon_E' in recipe):
        raise ValueError('Specify exactly one of z and epsilon_E')
    if 'z' in recipe:
        z = number(recipe['z'], True)
        epsilon = mp.sqrt(2) * z * q / (u * R**2)
    else:
        epsilon = number(recipe['epsilon_E'], True)
        z = epsilon * u * R**2 / (mp.sqrt(2) * q)
    e = 4 * mp.pi * mp.sqrt(loop)
    A = loop / (180 * u*u)
    B = A * z*z / 2
    K = 48/R**6 - 96*q*q/R**7 + 56*q**4/R**8
    return {
        'q': q, 'u': u, 'lambda': loop, 'z': z, 'R': R, 'e': e,
        'epsilon_E': epsilon, 'sqrt_K_over_m2': mp.sqrt(K)/(u*u),
        'omega_over_m': abs(omega)/u, 'angular_momentum_over_m_rplus': mp.sqrt(6)/(u*R),
        'kappa_over_M': e/(z*u), 'kappa_m': e/z,
        'TH_over_m': mp.sqrt(1-q*q)/(2*mp.pi*R**2*u),
        'ePhi_H_over_m': mp.sqrt(2)*z*q/R,
        'lcfa_tunneling_length_over_rplus': 1/(u*epsilon*R),
        'A_over_M2': A, 'B_over_M2': B,
        'B_over_M2_field_form': loop*epsilon**2*R**4/(720*q*q),
        'gamma': abs(mp.im(omega)),
    }


def screen_geometry(g, screens):
    names = {
        'u_mM_min': ('u', 'min'),
        'lambda_e2_over_16pi2_max': ('lambda', 'max'),
        'epsilon_E_max': ('epsilon_E', 'max'),
        'sqrt_K_over_m2_max': ('sqrt_K_over_m2', 'max'),
        'omega_over_m_max': ('omega_over_m', 'max'),
        'angular_momentum_over_m_rplus_max': ('angular_momentum_over_m_rplus', 'max'),
        'kappa_over_M_max': ('kappa_over_M', 'max'),
        'kappa_m_max': ('kappa_m', 'max'),
        'lcfa_tunneling_length_over_rplus_max': ('lcfa_tunneling_length_over_rplus', 'max'),
    }
    return {name: bool(g[key] >= number(screens[name]) if side == 'min'
                       else g[key] <= number(screens[name]))
            for name, (key, side) in names.items()}


def discharge_model(g, max_chi):
    result = {'curved_space_charge_loss_per_tau': None,
              'total_stationarity_certified': False,
              'model_only': True,
              'dirac_log10_fractional_charge_loss_upper': None,
              'scalar_log10_fractional_charge_loss_upper': None}
    if g['lcfa_tunneling_length_over_rplus'] > number(max_chi, True):
        result['status'] = 'DEFERRED_LCFA_GRADIENT_SCREEN_FAILS'
        return result
    x = mp.pi/g['epsilon_E']
    prefactor = 4*g['lambda']*g['epsilon_E']*g['u']**2*g['R']/(mp.pi*g['gamma'])
    logbound = (mp.log(prefactor)-x-mp.log(-mp.expm1(-x)))/mp.log(10)
    result.update(status='CONDITIONAL_FLAT_RATE_LCFA_MODEL_ONLY',
                  dirac_log10_fractional_charge_loss_upper=logbound,
                  scalar_log10_fractional_charge_loss_upper=logbound-mp.log10(2))
    return result


def dimensional_checks(g):
    # Reconstruct a consistent dimensional representative with kappa4=1.
    kappa = mp.mpf(1)
    m, M = g['e']/g['z'], g['u']*g['z']/g['e']
    Q, rplus = g['q']*M, g['R']*M
    E = mp.sqrt(2)*Q/(kappa*rplus**2)
    A = g['e']**2/(2880*mp.pi**2*m*m)
    B = g['e']**4/(5760*mp.pi**2*m**4*kappa*kappa)
    values = ((A/M**2, g['A_over_M2']), (B/M**2, g['B_over_M2']),
              (g['B_over_M2_field_form'], g['B_over_M2']),
              (g['e']*E/m**2, g['epsilon_E']),
              (g['ePhi_H_over_m'], g['epsilon_E']*g['u']*g['R']))
    if not all(mp.almosteq(a, b, rel_eps=mp.mpf('1e-55')) for a, b in values):
        raise ValueError('Dimensional normalization identity failed')
    return len(values)


def calculate(config, rows):
    envelopes, diagnostics = [], []
    check_count = 0
    ratios = eh_ratios()
    for row in rows:
        parity, q = row['parity'], row['Q']
        for model in ('dirac', 'scalar'):
            h, a, b = map(number, row[f'{model}_H_A_B'])
            envelopes.append({'parity': parity, 'Q_over_M': q, 'model': model,
                              'H_over_M2_coefficient': h, **matter_envelope(a, b, config)})
        raw = json.loads((SOURCE/f'response_{parity}_n48_p55_Q{q}.json').read_text())
        omega = unpair(raw['omega'])
        for recipe in config['recipes']:
            g = geometry(q, recipe, omega)
            check_count += dimensional_checks(g)
            models = {}
            for model in ('dirac', 'scalar'):
                h, a, b = map(number, row[f'{model}_H_A_B'])
                ratio = ratios[model]
                models[model] = {
                    'rho_leading_matter_only': a*g['A_over_M2'] + b*g['B_over_M2'],
                    'H_over_M2_coefficient': h, 'H_over_M2': None, 'rho_total': None,
                    'pure_E_field_L6_over_L4': mp.mpf(ratio.numerator)/ratio.denominator*g['epsilon_E']**2,
                    'full_EFT_remainder': None,
                }
            diagnostics.append({'parity': parity, 'Q_over_M': q, 'recipe': recipe['name'],
                                'geometry': g, 'screens': screen_geometry(g, config['domain_screens']),
                                'models': models, 'fully_EFT_validated': False,
                                'discharge': discharge_model(g, config['domain_screens']['lcfa_tunneling_length_over_rplus_max'])})
    return {'envelopes': envelopes, 'diagnostics': diagnostics,
            'normalization_identities_checked': check_count,
            'EH_density_ratio_coefficients': {k: str(v) for k, v in ratios.items()},
            'curvature_derivative_quadratic_discriminant_factor': 21**2 - 4*9*14,
            'max_leading_matter_positive_envelope': max(r['leading_matter_positive_envelope'] for r in envelopes),
            'unknowns': config['unknowns'],
            'decision': 'STOP_EXPANDING_THESE_FOUR_SETTINGS_FOR_ORDER_ONE_LEADING_MATTER_LIFETIME_INCREASE',
            'limitation': 'Conditional on saved coefficients and diagnostic padding, not a rigorous full EFT, numerical error, stationarity or observational bound'}


def timeout_handler(signum, frame):
    raise TimeoutError('Bounded audit wall budget exceeded')


def run():
    started = time.monotonic()
    config, rows, count = load_inputs()
    with mp.workdps(65):
        result = calculate(config, rows)
        result.update(status='BOUNDED_ARITHMETIC_COMPLETE_FULL_EFT_VALIDITY_UNRESOLVED',
                      config_sha256=CONFIG_HASH, contract_sha256=CONTRACT_HASH,
                      dependencies=config['dependencies'], verified_source_artifacts=count,
                      source_run=str(SOURCE.relative_to(ROOT)), script_sha256=digest(Path(__file__)),
                      mpmath_version=mp.__version__, arithmetic_decimal_digits=65,
                      workers=1, new_acquisition_bytes=0,
                      free_disk_bytes=shutil.disk_usage(ROOT).free,
                      elapsed_seconds=time.monotonic()-started)
        payload = json.dumps(serial(result), indent=2, allow_nan=False) + '\n'
    if len(payload.encode()) > config['resources']['output_bytes_max']:
        raise ValueError('Output budget exceeded')
    if time.monotonic()-started > config['resources']['wall_seconds_max']:
        raise TimeoutError('Audit wall budget exceeded')
    OUTPUT.mkdir(parents=True, exist_ok=True)
    path = OUTPUT/f'audit_{datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")}.json'
    with path.open('x') as stream:
        stream.write(payload)
    print(json.dumps({'report': str(path.relative_to(ROOT)), 'sha256': digest(path),
                      'bytes': path.stat().st_size, 'status': result['status'],
                      'max_leading_matter_positive_envelope': serial(result['max_leading_matter_positive_envelope']),
                      'source_artifacts_verified': count, 'diagnostic_combinations': len(result['diagnostics']),
                      'normalization_identities_checked': result['normalization_identities_checked'],
                      'elapsed_seconds': result['elapsed_seconds']}, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', required=True)
    parser.parse_args()
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(30)
    try:
        run()
    finally:
        signal.alarm(0)

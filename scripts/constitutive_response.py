#!/usr/bin/env python3
"""Test the P=F dual(F) variation lost by restricting the background first."""

from datetime import datetime, timezone
import fcntl
import json
import multiprocessing as processes
import os
from pathlib import Path
import shutil
import signal
import time

import mpmath as mp

from geometry_bridge_benchmark import ROOT, check_budget, digest
from scalar_loop_normalization import serial
import strong_field_background as background

CONFIG = ROOT/'config/discovery_constitutive_response_v1.json'
CONTRACT = ROOT/'docs/constitutive_response_contract_20260918.md'
CONFIG_HASH = '5b00f095634e931539ba544bb32cb43e49c1ba1a1045269ea49ae173d68607c4'
CONTRACT_HASH = '6d9a6c099af09365bc2b96c22c6a8423fbb788ada1ae1e40aabd39fd9ba4fea6'
OUTPUT = ROOT/'data/derived/strong-field-love-v1'


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen constitutive input changed')
    config = json.loads(CONFIG.read_text())
    for name, expected in config['dependencies'].items():
        if digest((ROOT/name).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {name}')
    background.load_config()
    check_budget(config, shutil.disk_usage(ROOT).free-config['resources']['additional_metadata_reserve_bytes'])
    return config


def positive(value):
    value = mp.mpf(value)
    if not mp.isfinite(value) or value <= 0:
        raise ValueError('Require positive finite field')
    return value


def J_closed(chi):
    chi = positive(chi)
    a = 1/(2*chi)
    return mp.log(a)-mp.digamma(a)-chi


def field_integral(chi, kind):
    chi = positive(chi)
    if kind not in ('J', 'H', 'two_H_plus_chi_Hprime'):
        raise ValueError('Unknown integral')
    first = 1 if kind == 'J' else 2
    coefficients = [2**(2*n)*mp.bernoulli(2*n)/mp.factorial(2*n) for n in range(first, 30)]
    def integrand(t):
        if not t:
            return mp.mpf(0)
        z = chi*t
        if z < mp.mpf('.1'):
            if kind == 'J':
                value = sum(coef*z**(2*n) for n, coef in enumerate(coefficients, 1))
            elif kind == 'H':
                value = -sum(coef*z**(2*n) for n, coef in enumerate(coefficients, 1))
            else:
                value = -sum((2+2*n)*coef*z**(2*n) for n, coef in enumerate(coefficients, 1))
        elif kind == 'J':
            value = z*mp.coth(z)-1
        elif kind == 'H':
            value = mp.mpf(1)/3-mp.coth(z)/z+1/z**2
        else:
            value = mp.mpf(2)/3-mp.coth(z)/z+mp.csch(z)**2
        return mp.exp(-t)*value/t
    return mp.quad(integrand, sorted({mp.mpf(0), 1/chi, mp.mpf(1)})+[mp.inf])


def quartic_hessian(chi, include_P):
    chi = positive(chi)
    def lagrangian(epsilon):
        return ((chi**2-epsilon**2)**2+(7*chi**2*epsilon**2 if include_P else 0))/30
    estimates = []
    for h in (mp.mpf(1)/32, mp.mpf(1)/64):
        estimates.append((lagrangian(h)-2*lagrangian(0)+lagrangian(-h))/h**2)
    return (4*estimates[1]-estimates[0])/3


def relative_error(a, b):
    return abs(a-b)/max(abs(a), abs(b), mp.mpf('1e-40'))


def field_task(args):
    argument, c = args
    started = time.monotonic()
    with mp.workdps(c['dps']):
        chi = positive(argument)
        full, direct = J_closed(chi), field_integral(chi, 'J')
        H = field_integral(chi, 'H')
        derivative = mp.diff(lambda value: field_integral(value, 'H'), chi)
        restricted = -3*(2*H+chi*derivative)/2
        restricted_direct = -3*field_integral(chi, 'two_H_plus_chi_Hprime')/2
        qfull, qrestricted = quartic_hessian(chi, True), quartic_hessian(chi, False)
        errors = {'full_integral': relative_error(full, direct),
                  'restricted_integral': relative_error(restricted, restricted_direct),
                  'quartic_full': relative_error(qfull, chi**2/3),
                  'quartic_restricted': relative_error(qrestricted, -2*chi**2/15)}
        weak, strong = None, None
        extra_pass = True
        if argument == c['chi'][0]:
            weak = {'full_over_expected': full/(chi**2/3), 'restricted_over_expected': restricted/(-2*chi**2/15)}
            extra_pass = max(abs(v-1) for v in weak.values()) < mp.mpf(c['weak_relative_tolerance'])
        if argument == c['chi'][-1]:
            strong = (full-chi+mp.log(2*chi)-mp.euler)*chi
            extra_pass = relative_error(strong, -mp.pi**2/12) < mp.mpf(c['strong_asymptotic_relative_tolerance'])
        return {'chi': chi, 'full_parallel_over_lambda': full, 'proper_time_reference': direct,
                'restricted_S_only_over_lambda': restricted, 'missing_P_contribution_over_lambda': full-restricted,
                'quartic_full_over_lambda': qfull, 'quartic_restricted_over_lambda': qrestricted,
                'relative_errors': errors, 'weak_corner': weak, 'strong_subleading_coefficient': strong,
                'restrict_before_varying_rejected': bool(full > 0 and restricted < 0),
                'checks_pass': bool(max(errors.values()) < mp.mpf(c['mp_relative_tolerance']) and extra_pass),
                'pid': os.getpid(), 'elapsed_seconds': time.monotonic()-started}


def calculate(config):
    c = config['calculation']
    workers = min(config['resources']['workers'], len(c['chi']), os.cpu_count() or 1)
    for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        os.environ[key] = '1'
    with processes.get_context('spawn').Pool(workers) as pool:
        rows = pool.map(field_task, [(chi, c) for chi in c['chi']])
    timings = [{key: row.pop(key) for key in ('pid', 'elapsed_seconds')} for row in rows]
    previous = json.loads((ROOT/c['previous_ledger']).read_text())['result']['recipes']
    recipes = []
    with mp.workdps(c['dps']):
        for row in previous:
            field = next(field for field in rows if field['chi'] == row['chi'])
            correction = mp.mpf(str(row['lambda_g2_over_12pi2']))*field['full_parallel_over_lambda']
            recipes.append({'g': row['g'], 'eta': row['eta'], 'chi': row['chi'],
                            'previous_necessary_screen_pass': row['all_necessary_pass'],
                            'parallel_dielectric_correction': correction,
                            'extra_small_response_screen_pass': bool(abs(correction) <= mp.mpf(c['dielectric_screen'])),
                            'full_validity': None, 'black_hole_tidal_response': None})
    return {'field_checks': rows, 'previous_recipes_additional_screen': recipes,
            'all_calculation_checks_pass': all(row['checks_pass'] and row['restrict_before_varying_rejected'] for row in rows),
            'workers': workers, 'known_QED_constitutive_response': True, 'novelty_claim': False,
            'published_S_only_matrix_is_full_Dirac_prediction': False,
            'independent_full_BH_equation_check': None, 'black_hole_tidal_response': None,
            'claim_of_instability': False, 'author_confirmed_error': None}, timings


def deadline(signum, frame):
    raise TimeoutError('Frozen constitutive budget exceeded')


def main():
    config = load_config()
    with (OUTPUT/'.constitutive.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        created, started = datetime.now(timezone.utc), time.monotonic()
        report = {'created_utc': created.isoformat(), 'config_sha256': CONFIG_HASH,
                  'contract_sha256': CONTRACT_HASH, 'script_sha256': digest(Path(__file__).read_bytes()),
                  'dependencies': config['dependencies'], 'new_retained_acquisition_bytes': 0}
        previous = signal.signal(signal.SIGALRM, deadline)
        signal.alarm(config['resources']['numerical_wall_seconds_max'])
        try:
            report['result'], report['worker_timings'] = calculate(config)
            report['status'] = 'CONSTITUTIVE_SCOPE_GAP_CONFIRMED_NOT_DISCOVERY' if report['result']['all_calculation_checks_pass'] else 'CHECK_FAILURES_PRESERVED'
        except Exception as error:
            report.update(status='ARITHMETIC_FAILURE_PRESERVED', error=f'{type(error).__name__}: {error}')
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, previous)
        report['elapsed_seconds'] = time.monotonic()-started
        payload = json.dumps(serial(report), indent=2, allow_nan=False)+'\n'
        if len(payload.encode()) > config['resources']['derived_bytes_max']:
            raise ValueError('Derived size ceiling exceeded')
        path = OUTPUT/f'constitutive_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'path': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
                          'status': report['status'], 'elapsed_seconds': report['elapsed_seconds'],
                          'error': report.get('error')}, indent=2))
        if report['status'] != 'CONSTITUTIVE_SCOPE_GAP_CONFIRMED_NOT_DISCOVERY':
            raise SystemExit(1)


if __name__ == '__main__':
    main()

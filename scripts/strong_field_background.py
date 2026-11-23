#!/usr/bin/env python3
"""All-field one-loop magnetic background and necessary validity screens."""

from datetime import datetime, timezone
import fcntl
import json
import math
import multiprocessing as processes
import os
from pathlib import Path
import shutil
import signal
import time
import warnings

import mpmath as mp
import numpy as np
from scipy.integrate import IntegrationWarning, quad

import audit_strong_field_love_sources as sources
from geometry_bridge_benchmark import ROOT, check_budget, digest

CONFIG = ROOT/'config/discovery_strong_field_background_v1.json'
CONTRACT = ROOT/'docs/strong_field_background_contract_20260918.md'
CONFIG_HASH = '962d56874016da5da98be56264be1630c0babea048ea1cb9fc6e7a1d71ed5fc5'
CONTRACT_HASH = 'd72d6fba604bc392f4f016d7c1ea48a4c7e0a54295570daeb70d816f0f54ebd4'
OUTPUT = ROOT/'data/derived/strong-field-love-v1'
COEFFICIENTS = tuple(float(-2**(2*n)*mp.bernoulli(2*n)/mp.factorial(2*n)) for n in range(2, 10))


def positive(value):
    value = float(value)
    if not math.isfinite(value) or value <= 0:
        raise ValueError('Require positive finite input')
    return value


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen background input changed')
    config = json.loads(CONFIG.read_text())
    for name, expected in config['dependencies'].items():
        if digest((ROOT/name).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {name}')
    source_config = sources.load_config()
    sources.source_records(source_config, raw=sources.RAW)
    check_budget(config, shutil.disk_usage(ROOT).free-config['resources']['additional_metadata_reserve_bytes'])
    return config


def regular_kernel(z):
    z = float(z)
    if not math.isfinite(z) or z < 0:
        raise ValueError('Require nonnegative finite argument')
    if z < .1:
        return sum(coef*z**(2*n) for n, coef in enumerate(COEFFICIENTS, 1))
    return 1/3-1/(z*math.tanh(z))+1/(z*z)


def magnetic_H(chi):
    chi = positive(chi)
    # Log proper time resolves both the field crossover and the mass cutoff.
    lo, hi = -40., math.log(80.)
    splits = sorted({lo, hi, 0., *([-math.log(chi)] if lo < -math.log(chi) < hi else [])})
    fn = lambda v: math.exp(-math.exp(v))*regular_kernel(chi*math.exp(v))
    return sum(quad(fn, a, b, epsabs=1e-16, epsrel=1e-11, limit=150)[0]
               for a, b in zip(splits[:-1], splits[1:]))


def magnetic_H_mp(chi, dps=45):
    chi = positive(chi)
    with mp.workdps(dps):
        chi = mp.mpf(str(chi))
        coefficients = [-2**(2*n)*mp.bernoulli(2*n)/mp.factorial(2*n) for n in range(2, 28)]
        def integrand(t):
            if not t:
                return mp.mpf(0)
            z = chi*t
            k = (sum(coef*z**(2*n) for n, coef in enumerate(coefficients, 1)) if z < mp.mpf('.1')
                 else mp.mpf(1)/3-mp.coth(z)/z+1/(z*z))
            return mp.exp(-t)*k/t
        return str(mp.quad(integrand, sorted({mp.mpf(0), 1/chi, mp.mpf(1)})+[mp.inf]))


def radial_F(chi, order=None):
    chi = positive(chi)
    if order is None:
        transition = 1/math.sqrt(chi)
        points = [transition] if 0 < transition < 1 else None
        value, error = quad(lambda u: 3*magnetic_H(chi*u*u), 0, 1, points=points,
                            epsabs=1e-14, epsrel=1e-10, limit=150)
        return value, error
    if type(order) is not int or order < 2:
        raise ValueError('Invalid radial quadrature order')
    nodes, weights = np.polynomial.legendre.leggauss(order)
    return float(1.5*sum(w*magnetic_H(chi*((z+1)/2)**2) for z, w in zip(nodes, weights))), None


def field_task(args):
    chi, c = args
    started = time.monotonic()
    with warnings.catch_warnings():
        warnings.simplefilter('error', IntegrationWarning)
        H, Hmp = magnetic_H(chi), magnetic_H_mp(chi, c['dps'])
        F, error = radial_F(chi)
        fixed = [{'order': order, 'F': radial_F(chi, order)[0]} for order in c['radial_orders']]
    herr = abs(H-float(Hmp))/max(abs(H), abs(float(Hmp)))
    ferr = abs(F-fixed[-1]['F'])/max(abs(F), abs(fixed[-1]['F']))
    convergence = abs(fixed[-1]['F']-fixed[-2]['F'])/abs(fixed[-1]['F'])
    weak = None
    if chi == min(c['chi']):
        weak = {'H_over_chi2_45': H/(chi*chi/45), 'F_over_chi2_75': F/(chi*chi/75)}
    weak_pass = weak is None or max(abs(v-1) for v in weak.values()) < c['weak_field_relative_tolerance']
    return {'chi': chi, 'H': H, 'H_mp_decimal': Hmp, 'F': F, 'adaptive_error_estimate_not_bound': error,
            'radial_fixed': fixed, 'H_relative_error': herr, 'F_relative_error': ferr,
            'last_radial_pair_relative_error': convergence, 'weak_corner': weak,
            'weak_field_F_extrapolation': chi*chi/75,
            'checks_pass': bool(max(herr, ferr, convergence) < c['quadrature_relative_tolerance'] and weak_pass),
            'pid': os.getpid(), 'elapsed_seconds': time.monotonic()-started}


def inner_beta2(eta):
    eta = float(eta)
    if not math.isfinite(eta) or not 0 <= eta <= 1:
        raise ValueError('Require 0<=eta<=1')
    mixed = -3*eta*math.sqrt(eta)*(2*eta+(1+eta)**2)/5
    return [[4*eta*eta*(1+eta)/5, mixed],
            [mixed, eta*(1+eta)*(22*eta+9*(1+eta)**2)/20]]


def extremal_beta(ell):
    if type(ell) is not int or ell < 2:
        raise ValueError('Require integer ell>=2')
    l = ell
    hh = (l+2)*(l+1)*(2*l**5-25*l**4+51*l**3-24*l*l+28*l-68)
    ha = -(l+1)*math.sqrt(l*(l+1)-2)*(2*l**5-19*l**4-6*l**3+36*l*l-44*l+70)
    aa = (l-1)*(2*l**6-11*l**5-58*l**4-66*l**3+52*l*l-7*l-80)
    denominator = -3*l*(l-1)*(2*l-1)**2*(2*l+1)
    return [[hh/denominator, ha/denominator], [ha/denominator, aa/denominator]]


def recipe(g, eta, field, c):
    g, x = positive(g), positive(c['recipe_x'])
    eta = float(eta)
    if not 0 < eta < 1:
        raise ValueError('Fixed-M,Q horizon expansion requires 0<eta<1')
    chi, s = field['chi'], c['screens']
    lam = g*g/(12*math.pi**2)
    km = g*math.sqrt(2*eta)/(chi*x)
    f1 = -lam*eta*field['F']
    quantities = {'loop': g*g/(16*math.pi**2), 'action': 3*lam*field['H'],
                  'derivative': 1/(x*x), 'curvature': math.sqrt(12-24*eta+20*eta*eta)/(x*x),
                  'angular': math.sqrt(c['ell']*(c['ell']+1))/x, 'gravity': km/x,
                  'horizon_gap': abs(f1)/(1-eta)**2}
    checks = {key: value <= s[key] for key, value in quantities.items()}
    radius_max = math.sqrt(chi/s['source_chi_min'])
    return {'g': g, 'eta': eta, 'chi': chi, 'm_rplus': x, 'lambda_g2_over_12pi2': lam,
            'kappa_m': km, 'f1_horizon': f1, 'delta_rplus_over_rplus': -f1/(1-eta),
            'diagnostics': quantities, 'necessary_screen_pass': checks, 'all_necessary_pass': all(checks.values()),
            'inner_source_radius_interval_over_rplus': [s['source_radius_min'], radius_max] if radius_max > s['source_radius_min'] else None,
            'inner_beta2_source_formula': (lam*np.array(inner_beta2(eta))).tolist(),
            'classical_T_H_over_m': (1-eta)/(4*math.pi*x),
            'complete_validity': None, 'lifetime': None, 'far_zone_tidal_response': None}


def calculate(config):
    c = config['calculation']
    workers = min(config['resources']['workers'], len(c['chi']), os.cpu_count() or 1)
    for key in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
        os.environ[key] = '1'
    with processes.get_context('spawn').Pool(workers) as pool:
        fields = pool.map(field_task, [(chi, c) for chi in c['chi']])
    timings = [{key: row.pop(key) for key in ('pid', 'elapsed_seconds')} for row in fields]
    field = next(row for row in fields if row['chi'] == c['recipe_chi'])
    rows = [recipe(4*math.pi if g == '4pi' else float(g), eta, field, c)
            for g in c['couplings'] for eta in c['eta']]
    beta_error = float(np.max(np.abs(np.array(inner_beta2(1))-extremal_beta(2))))
    return {'field_checks': fields, 'recipes': rows, 'inner_beta2_extremal_consistency_error': beta_error,
            'weak_truncation_strong_field_rejected': field['weak_field_F_extrapolation'] > 100*field['F'],
            'four_pi_weak_loop_rejected': all(not row['necessary_screen_pass']['loop'] for row in rows if row['g'] == 4*math.pi),
            'all_calculation_checks_pass': bool(all(row['checks_pass'] for row in fields) and beta_error < 1e-14),
            'workers': workers, 'complete_validity': None, 'lifetime': None,
            'coupled_tidal_equation_reproduced': False, 'far_zone_tidal_response': None, 'novelty_claim': False}, timings


def deadline(signum, frame):
    raise TimeoutError('Frozen magnetic-background budget exceeded')


def main():
    config = load_config()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT/'.background.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        created, started = datetime.now(timezone.utc), time.monotonic()
        report = {'created_utc': created.isoformat(), 'config_sha256': CONFIG_HASH,
                  'contract_sha256': CONTRACT_HASH, 'script_sha256': digest(Path(__file__).read_bytes()),
                  'dependencies': config['dependencies'], 'new_retained_acquisition_bytes': 0}
        previous = signal.signal(signal.SIGALRM, deadline)
        signal.alarm(config['resources']['numerical_wall_seconds_max'])
        try:
            report['result'], report['worker_timings'] = calculate(config)
            report['status'] = 'BACKGROUND_GATE_CHECKED_NOT_DISCOVERY' if report['result']['all_calculation_checks_pass'] else 'CHECK_FAILURES_PRESERVED'
        except Exception as error:
            report.update(status='ARITHMETIC_FAILURE_PRESERVED', error=f'{type(error).__name__}: {error}')
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, previous)
        report['elapsed_seconds'] = time.monotonic()-started
        payload = json.dumps(report, indent=2, allow_nan=False)+'\n'
        if len(payload.encode()) > config['resources']['derived_bytes_max']:
            raise ValueError('Derived size ceiling exceeded')
        path = OUTPUT/f'background_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'path': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
                          'status': report['status'], 'elapsed_seconds': report['elapsed_seconds'],
                          'error': report.get('error')}, indent=2))
        if report['status'] != 'BACKGROUND_GATE_CHECKED_NOT_DISCOVERY':
            raise SystemExit(1)


if __name__ == '__main__':
    main()

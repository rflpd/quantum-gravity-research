#!/usr/bin/env python3
"""Physical ell=2 mode jets and a separately checked Maxwell reduction."""

from datetime import datetime, timezone
from functools import lru_cache
from itertools import product
import argparse
import fcntl
import json
import multiprocessing as processes
import os
from pathlib import Path
import shutil
import time

import mpmath as mp
import numpy as np

import nled_jet_response as jets

ROOT = jets.ROOT
CONFIG = ROOT/'config/discovery_nled_mode_projection_v1.json'
OUTPUT = ROOT/'data/derived/nled-mode-projection-v1'
FIELDS = {'h0': 2, 'h1': 2, 'p0': 3, 'p1': 3}
COORDINATES = ('h0', 'h1', 'p0', 'p1', 'q')


def number(value):
    return value if isinstance(value, mp.mpf) else jets.N(value)


def derivative_keys(order):
    return {(a, b) for a in range(order+1) for b in range(order+1-a)}


def profile(order, values=None):
    result = dict.fromkeys(derivative_keys(order), mp.mpf(0))
    for index, value in (values or {}).items():
        if index not in result:
            raise ValueError('Invalid time/radial derivative order')
        result[index] = number(value)
    return result


def validate_profiles(profiles):
    if set(profiles) != set(FIELDS):
        raise ValueError('All four unconstrained profiles are required')
    for name, order in FIELDS.items():
        if set(profiles[name]) != derivative_keys(order):
            raise ValueError(f'Incomplete derivative jet: {name}')
        if not all(mp.isfinite(v) and mp.im(v) == 0 for v in profiles[name].values()):
            raise ValueError('Real finite Euclidean or real Lorentzian profiles required')


def harmonics(theta):
    theta = number(theta)
    if not 0 < theta < mp.pi:
        raise ValueError('Exclude angular coordinate poles')
    s, c, C = mp.sin(theta), mp.cos(theta), mp.sqrt(5/(16*mp.pi))
    Y = (C*(3*c*c-1), -6*C*s*c, -6*C*(c*c-s*s),
         24*C*s*c, 24*C*(c*c-s*s))
    S = (-6*C*s*s*c, -6*C*s*(2*c*c-s*s), -6*C*c*(2*c*c-7*s*s))
    return Y, S


def rn_primitive(radius, eta, chi_h, theta, signature='euclidean'):
    if signature not in ('euclidean', 'lorentzian'):
        raise ValueError('Unknown signature')
    harmonics(theta)
    p = jets.rn_primitive(*(str(v) if isinstance(v, mp.mpf) else v for v in (radius, eta, chi_h)))
    r, chi, theta = map(number, (radius, chi_h, theta))
    s, c = mp.sin(theta), mp.cos(theta)
    p['g'][3, 3] = r*r*s*s
    p['g1'][3, 3, 1], p['g1'][3, 3, 2] = 2*r*s*s, 2*r*r*s*c
    p['g2'][3, 3, 1, 1] = 2*s*s
    p['g2'][3, 3, 1, 2] = p['g2'][3, 3, 2, 1] = 4*r*s*c
    p['g2'][3, 3, 2, 2] = 2*r*r*(c*c-s*s)
    p['a1'][3, 2], p['a2'][3, 2, 2], p['a3'][3, 2, 2, 2] = chi*s, chi*c, -chi*s
    if signature == 'lorentzian':
        for key in ('g', 'g1', 'g2'):
            p[key][0, 0] *= -1
    return p


def separated_derivative(values, angular, indices):
    if 3 in indices:
        return mp.mpf(0)
    return values[(indices.count(0), indices.count(1))]*angular[indices.count(2)]


def mode_primitive(radius, eta, chi_h, theta, profiles, signature='euclidean'):
    validate_profiles(profiles)
    result = rn_primitive(radius, eta, chi_h, theta, signature)
    Y, S = harmonics(theta)
    for name, a in (('h0', 0), ('h1', 1)):
        for order, key in enumerate(('g', 'g1', 'g2')):
            for indices in product(range(4), repeat=order):
                value = separated_derivative(profiles[name], S, indices)
                result[key][(a, 3)+indices] += value
                result[key][(3, a)+indices] += value
    for name, a in (('p0', 0), ('p1', 1)):
        for order, key in enumerate(('a1', 'a2', 'a3'), 1):
            for indices in product(range(4), repeat=order):
                result[key][(a,)+indices] -= separated_derivative(profiles[name], Y, indices)
    return result


def add_gauge(primitive, theta, gauge_profile):
    if set(gauge_profile) != derivative_keys(4):
        raise ValueError('Gauge scalar derivatives through order four required')
    Y, _ = harmonics(theta)
    result = {key: value.copy() for key, value in primitive.items()}
    for key in ('a1', 'a2', 'a3'):
        for indices in np.ndindex(result[key].shape):
            result[key][indices] += separated_derivative(gauge_profile, Y, indices)
    return result


def maxwell_density(primitive, signature='euclidean'):
    g = mp.matrix(primitive['g'].tolist())
    determinant = mp.det(g)
    if signature == 'euclidean':
        mp.cholesky(g)
        sign = 1
    elif signature == 'lorentzian':
        if determinant >= 0:
            raise ValueError('Lorentzian determinant must be negative')
        eigenvalues = mp.eigsy(g, eigvals_only=True)
        if sum(v < 0 for v in eigenvalues) != 1:
            raise ValueError('Exactly one timelike direction required')
        sign = -1
    else:
        raise ValueError('Unknown signature')
    inverse = g**-1
    F = mp.matrix((primitive['a1'].T-primitive['a1']).tolist())
    raised = inverse*F*inverse.T
    return sign*mp.sqrt(abs(determinant))*sum(F[a, b]*raised[a, b] for a in range(4) for b in range(4))/4


def reference_quadratic(radius, eta, chi_h, coordinates, signature='euclidean'):
    r, eta, chi = map(number, (radius, eta, chi_h))
    h0, h1, p0, p1, q = coordinates
    f = 1-(1+eta)/r+eta/r**2
    if signature not in ('euclidean', 'lorentzian'):
        raise ValueError('Unknown signature')
    radial_sign = 1 if signature == 'euclidean' else -1
    return (r*r*q*q/2 + 3*(p0*p0/f+radial_sign*f*p1*p1)
            + 6*chi/r**2*(p0*h0/f+radial_sign*f*p1*h1)
            + 3*chi*chi/(2*r**4)*(h0*h0/f+radial_sign*f*h1*h1))


def local_profiles(coordinates):
    h0, h1, p0, p1, q = coordinates
    return {'h0': profile(2, {(0, 0): h0}), 'h1': profile(2, {(0, 0): h1}),
            'p0': profile(3, {(0, 0): p0, (0, 1): q}), 'p1': profile(3, {(0, 0): p1})}


@lru_cache(maxsize=8)
def angular_rule(order, dps):
    with mp.workdps(dps):
        nodes, weights = mp.gauss_quadrature(order, 'legendre')
        return tuple((mp.acos(nodes[i]), weights[i]) for i in range(order))


def direct_hessian(radius, eta, chi, signature, order):
    matrix = mp.matrix(5)
    # Only g and dA enter Maxwell; precompute complete jets outside mp.diff.
    prepared = []
    zero = [mp.mpf(0)]*5
    for theta, weight in angular_rule(order, mp.mp.dps):
        base = mode_primitive(radius, eta, chi, theta, local_profiles(zero), signature)
        basis = []
        for i in range(5):
            unit = zero.copy()
            unit[i] = mp.mpf(1)
            unit_p = mode_primitive(radius, eta, chi, theta, local_profiles(unit), signature)
            basis.append({key: unit_p[key]-base[key] for key in ('g', 'a1')})
        prepared.append((base, basis, 2*mp.pi*weight/mp.sin(theta)))
    for i in range(5):
        for j in range(i, 5):
            value = mp.mpf(0)
            for base, basis, measure in prepared:
                def density(*x):
                    p = {key: base[key]+sum((basis[k][key]*x[k] for k in range(5)),
                                           np.zeros_like(base[key])) for key in ('g', 'a1')}
                    return maxwell_density(p, signature)
                orders = tuple(int(k == i)+int(k == j) for k in range(5))
                value += measure*mp.diff(density, tuple(zero), orders)
            matrix[i, j] = matrix[j, i] = value
    return matrix


def reference_hessian(radius, eta, chi, signature):
    zero = (mp.mpf(0),)*5
    return mp.matrix([[mp.diff(
        lambda *x: reference_quadratic(radius, eta, chi, x, signature), zero,
        tuple(int(k == i)+int(k == j) for k in range(5))) for j in range(5)] for i in range(5)])


def worker(task):
    started = time.monotonic()
    with mp.workdps(task['dps']):
        actual = direct_hessian(task['radius'], task['eta'], task['chi'], task['signature'], task['order'])
        expected = reference_hessian(task['radius'], task['eta'], task['chi'], task['signature'])
        errors = [abs(a-b)/max(1, abs(b)) for a, b in zip(actual, expected)]
        serialize = lambda matrix: [[mp.nstr(matrix[i, j], 45) for j in range(5)] for i in range(5)]
        return {'task': task, 'hessian': serialize(actual), 'reference_hessian': serialize(expected),
                'max_normalized_error': mp.nstr(max(errors), 45),
                'all_entries_pass': max(errors) < mp.mpf('1e-35'),
                'worker': {'pid': os.getpid(), 'seconds': time.monotonic()-started,
                           'native_threads': len(list(Path('/proc/self/task').iterdir()))}}


def load_config():
    config = json.loads(CONFIG.read_text())
    for name, expected in config['dependencies'].items():
        if jets.digest((ROOT/name).read_bytes()) != expected:
            raise ValueError(f'Frozen mode dependency changed: {name}')
    if shutil.disk_usage(ROOT).free-config['max_output_bytes'] < config['minimum_free_bytes']:
        raise ValueError('Free-space reserve would be violated')
    jets.load_config()
    return config


def run():
    config = load_config()
    for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        os.environ[key] = '1'
    OUTPUT.mkdir(exist_ok=True, parents=True)
    tasks = [dict(case, signature=signature, order=order, dps=config['dps'])
             for case in config['cases'] for signature in config['signatures'] for order in config['angular_orders']]
    started = time.monotonic()
    with (OUTPUT/'.calculation.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        with processes.get_context('spawn').Pool(min(config['workers'], len(tasks)), maxtasksperchild=1) as pool:
            rows = pool.map_async(worker, tasks).get(timeout=config['wall_seconds'])
        comparisons = []
        for a, b in zip(rows[::2], rows[1::2]):
            with mp.workdps(config['dps']):
                delta = max(abs(mp.mpf(x)-mp.mpf(y))/max(1, abs(mp.mpf(y)))
                            for ar, br in zip(a['hessian'], b['hessian']) for x, y in zip(ar, br))
                comparisons.append({'case': {k: v for k, v in a['task'].items() if k not in ('order', 'dps')},
                                    'max_normalized_change': mp.nstr(delta, 45), 'pass': delta < mp.mpf('1e-35')})
        passed = all(r['all_entries_pass'] for r in rows) and all(c['pass'] for c in comparisons)
        timings = [r.pop('worker') for r in rows]
        result = {'created_utc': datetime.now(timezone.utc).isoformat(), 'elapsed_seconds': time.monotonic()-started,
                  'config_sha256': jets.digest(CONFIG.read_bytes()), 'dependencies': config['dependencies'],
                  'worker_timings': timings, 'coordinate_order': COORDINATES, 'rows': rows, 'quadrature_checks': comparisons,
                  'status': 'PHYSICAL_MODE_MAXWELL_CALIBRATION_CHECKED' if passed else 'CALIBRATION_FAILED',
                  'all_checks_pass': passed, 'full_curvature_mode_action': None, 'full_gravitational_action': None,
                  'diffeomorphism_constraint_reduction': None, 'scattering_correction': None, 'novelty_claim': False}
        payload = json.dumps(result, indent=2, allow_nan=False)+'\n'
        if len(payload.encode()) > config['max_output_bytes']:
            raise ValueError('Output limit exceeded')
        path = OUTPUT/('projection_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')+'.json')
        with path.open('x') as output:
            output.write(payload)
        print(json.dumps({'path': str(path), 'sha256': jets.digest(payload.encode()), 'status': result['status'],
                          'elapsed_seconds': result['elapsed_seconds'], 'workers': len({r['pid'] for r in timings})}, indent=2))
        if not passed:
            raise SystemExit(1)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    run()

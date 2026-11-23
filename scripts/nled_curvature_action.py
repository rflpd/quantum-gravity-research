#!/usr/bin/env python3
"""Published one-loop curvature/gradient action on magnetic Euclidean RN."""

from datetime import datetime, timezone
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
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

CONFIG = ROOT/'config/discovery_nled_curvature_v1.json'
CONTRACT = ROOT/'docs/nled_curvature_contract_20260918.md'
CONFIG_HASH = '38676b96c7bd58f2c8f4f257dc4f8af9849dd0142f73d89ac26d7e110d817fd4'
CONTRACT_HASH = 'e9c65fd9b1220bd7c3011f5ac2c7d6e203f5b13ffb8e21d5a37a6b3f6acd9cd7'
OUTPUT = ROOT/'data/derived/nled-curvature-v1'
BASIS = ({(0, 0): 1, (1, 1): 1}, {(2, 2): 1, (3, 3): 1},
         {(2, 3): 1, (3, 2): -1})


def number(value):
    value = Q(value)
    return mp.mpf(value.numerator)/value.denominator


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen curvature input changed')
    config = json.loads(CONFIG.read_text())
    for path, expected in config['dependencies'].items():
        if digest((ROOT/path).read_bytes()) != expected:
            raise ValueError('Frozen curvature dependency changed')
    check_budget(config, shutil.disk_usage(ROOT).free-config['resources']['additional_metadata_reserve_bytes'])
    return config


def contract(labels, *tensors):
    """Small sparse exact contractions; independent of NumPy einsum."""
    states = [({}, Q(1))]
    for label, tensor in zip(labels.split(','), tensors, strict=True):
        next_states = []
        for mapping, value in states:
            for indices, coefficient in tensor.items():
                new = dict(mapping)
                for name, index in zip(label, indices, strict=True):
                    if name in new and new[name] != index:
                        break
                    new[name] = index
                else:
                    next_states.append((new, value*coefficient))
        states = next_states
    return sum((value for _, value in states), Q(0))


def frame_jet(radius, eta, chi_h, mass=1):
    r, eta, chi, mass = map(Q, (radius, eta, chi_h, mass))
    if r <= 1 or not 0 <= eta < 1 or mass <= 0:
        raise ValueError('Require exterior nonextremal RN and positive mass scale')
    f = 1-(1+eta)/r+eta/r**2
    fp = (1+eta)/r**2-2*eta/r**3
    fpp = -2*(1+eta)/r**3+6*eta/r**4
    B = chi/r**2
    F = {key: B*value for key, value in BASIS[2].items()}
    R = {}
    for a, b, value in ((0, 1, -fpp/2), (0, 2, -fp/(2*r)),
                        (0, 3, -fp/(2*r)), (1, 2, -fp/(2*r)),
                        (1, 3, -fp/(2*r)), (2, 3, (1-f)/r**2)):
        for key, sign in (((a, b, a, b), 1), ((b, a, a, b), -1),
                          ((a, b, b, a), -1), ((b, a, b, a), 1)):
            R[key] = sign*value/mass**2
    ricci = {(a, a): sum(R.get((k, a, k, a), 0) for k in range(4)) for a in range(4)}
    M = {}
    for a, b, c, value in ((2, 3, 1, -2), (1, 3, 2, -1), (1, 2, 3, 1)):
        M[a, b, c], M[b, a, c] = Q(value), Q(-value)
    H = {}
    # The square roots in the frame connection cancel in second derivatives.
    connections = {0: {(1, 0): -1, (0, 1): 1},
                   2: {(2, 1): 1, (1, 2): -1},
                   3: {(3, 1): 1, (1, 3): -1}}
    for a, b, c, d in product(range(4), repeat=4):
        if d == 1:
            value = B*(fp/(2*r)-3*f/r**2)*M.get((a, b, c), 0)
        else:
            w = connections[d]
            value = -B*(fp/(2*r) if d == 0 else f/r**2)*sum(
                w.get((k, a), 0)*M.get((k, b, c), 0)
                + w.get((k, b), 0)*M.get((a, k, c), 0)
                + w.get((k, c), 0)*M.get((a, b, k), 0) for k in range(4))
        if value:
            H[a, b, c, d] = value/mass**2
    return {'F': F, 'R': R, 'Ricci': ricci, 'H': H, 'M': M,
            'D_squared_prefactor': f*B**2/(r**2*mass**2),
            'D_prefactor_squared': f*B**2/(r**2*mass**2),
            'f': f, 'fp': fp, 'r': r, 'B': B, 'mass': mass}


def invariants(jet):
    F, R, ric, H, M = (jet[key] for key in ('F', 'R', 'Ricci', 'H', 'M'))
    eye = {(i, i): 1 for i in range(4)}
    return {'R': contract('aa', ric), 'F2': contract('ab,ab', F, F),
            'RicciFF': contract('ab,ac,bc', ric, F, F),
            'RiemannFF': contract('abcd,ab,cd', R, F, F),
            'D2': jet['D_squared_prefactor']*contract('abc,abc', M, M),
            'FboxF': contract('ab,abcc', F, H),
            'divergence2': jet['D_squared_prefactor']*contract('aba,cbc', M, M),
            'A3_residual': jet['D_squared_prefactor']*(contract('abc,acb', M, M)-contract('abc,abc', M, M)/2),
            'A4_residual': contract('ab,acbc', F, H)-contract('ab,abcc', F, H)/2,
            'A5_residual': contract('ab,cd,acbd', F, F, R)-contract('ab,cd,abcd', F, F, R)/2}


def weak_coefficient(jet):
    v = invariants(jet)
    return (-v['R']*v['F2']/72+v['RicciFF']/180+v['RiemannFF']/36
            -v['D2']/180+v['FboxF']/36)


def project(labels, tensors, rank):
    result = []
    for indices in product(range(3), repeat=rank):
        value = contract(labels, *tensors, *(BASIS[i] for i in indices))
        if value:
            result.append((indices, value))
    return result


def projected_terms(jet):
    F, R, ric, H, M = (jet[key] for key in ('F', 'R', 'Ricci', 'H', 'M'))
    symH = {key: H.get(key, 0)+H.get((key[0], key[1], key[3], key[2]), 0)
            for key in product(range(4), repeat=4)}
    symH = {key: value for key, value in symH.items() if value}
    definitions = {
        'h1': ('mnab,ab,mn', [H], 2), 'h2': ('mnab,mb,na', [symH], 2),
        'ric': ('ab,ab', [ric], 1),
        'fr1': ('lv,labm,vm,ab', [F, R], 2),
        'fr2': ('lv,labm,am,vb', [F, R], 2),
        'fr3': ('lv,labm,bm,va', [F, R], 2),
        'fr4': ('lv,labm,mv,ab', [F, R], 2),
        'r1': ('mabn,ma,bn', [R], 2), 'r2': ('mabn,mb,an', [R], 2),
        'r3': ('mabn,mn,ab', [R], 2), 'r4': ('mabn,ab,mn', [R], 2),
        'r5': ('mabn,nb,ma', [R], 2), 'r6': ('mabn,ab,mn', [R], 2),
        'd1': ('abc,mnd,an,bm,cd', [M, M], 3),
        'd2': ('abc,mnd,an,bd,cm', [M, M], 3),
        'd3': ('abc,mnd,cd,am,bn', [M, M], 3)}
    result = {}
    for key, (labels, tensors, rank) in definitions.items():
        scale = jet['D_squared_prefactor'] if key.startswith('d') else 1
        result[key] = [(indices, number(value*scale)) for indices, value in project(labels, tensors, rank)]
    return result


def evaluate(terms, *vectors):
    return sum((coefficient*mp.fprod(vectors[k][index] for k, index in enumerate(indices))
                for indices, coefficient in terms), mp.mpf(0))


def coincident(z):
    if not z:
        return ((-mp.mpf(1)/6, -mp.mpf(1)/6, 0), (0, 0, 0),
                (0, 0, 0), (-2, -2, 0), (0, 0, 0))
    c = mp.coth(z)
    return ((-mp.mpf(1)/6, (1-z*c)/(2*z*z), 0), (0, 0, -1j*(c-1/z)),
            (0, 0, -1j*mp.tanh(z)), (-2, -2*z*c, 0), (0, -2*z*mp.tanh(z), 0))


def separated(z, u):
    d, g = 1-2*u, u*(1-u)
    if not z:
        return ((g-mp.mpf(1)/6, g-mp.mpf(1)/6, 0), (d, d, 0), (1, 1, 0))
    sh, ch = mp.sinh(z), mp.cosh(z)
    sd, cd = mp.sinh(z*d), mp.cosh(z*d)
    return ((g-mp.mpf(1)/6, (1-z*cd/sh)/(2*z*z), 1j*(z*sd/sh-z*d)/(2*z*z)),
            (d, sd/sh, 1j*(1/z-cd/sh)), (1, cd/ch, -1j*sd/ch))


@lru_cache(maxsize=16)
def gauss(order, digits):
    with mp.workdps(digits):
        nodes, weights = mp.gauss_quadrature(order, 'legendre')
        return tuple(zip(nodes, weights))


def panels_integral(function, panels, order):
    total = None
    for lo, hi in zip(panels[:-1], panels[1:]):
        for node, weight in gauss(order, mp.mp.dps):
            values = function((lo+hi+(hi-lo)*node)/2)
            if total is None:
                total = [mp.mpc(0) for _ in values]
            for k, value in enumerate(values):
                total[k] += (hi-lo)*weight*value/2
    return total


def u_integral(terms, z, order):
    points = {mp.mpf(0), mp.mpf(1)}
    if z:
        for value in (1/abs(z), 10/abs(z)):
            if 0 < value < 1:
                points.update((value, 1-value))

    def integrand(u):
        b, db, gf = separated(z, u)
        return [evaluate(terms['d1'], db, db, b), evaluate(terms['d2'], db, b, db),
                mp.mpf('1.5')*evaluate(terms['d3'], b, gf, gf)]
    return sum(panels_integral(integrand, sorted(points), order))


def kernel(jet, terms, t, order):
    z = t*number(jet['B'])
    b, db, gf, ddb, dgf = coincident(z)
    e = lambda key, *v: evaluate(terms[key], *v)
    pieces = {
        'second_derivative': 1j*t*t/8*(e('h1', b, db)-2*e('h1', b, gf)+e('h2', db, b)),
        'ricci': t/3*e('ric', b),
        'field_riemann': -1j*t*t/24*(e('fr1', db, b)+e('fr2', db, b)
                                  +e('fr3', db, b)+4*e('fr4', gf, b)),
        'riemann': t/12*(e('r1', db, db)+e('r2', db, db)+e('r3', ddb, b)
                        +e('r4', db, gf)+e('r5', db, gf)-e('r6', b, dgf)),
        'gradient_squared': -t**3/6*u_integral(terms, z, order)}
    determinant = z*mp.coth(z) if z else mp.mpf(1)
    return pieces, determinant


def coordinate_jet(radius, eta, chi_h, mass=1, theta=None):
    """Independent coordinate connection and numerical differentiation route."""
    r, eta, q, mass = map(number, (radius, eta, chi_h, mass))
    theta = mp.mpf('1.1') if theta is None else theta

    def connection(x, y):
        f, fp = 1-(1+eta)/x+eta/x**2, (1+eta)/x**2-2*eta/x**3
        g = {(0, 0, 1): fp/(2*f), (1, 0, 0): -f*fp/2, (1, 1, 1): -fp/(2*f),
             (1, 2, 2): -f*x, (1, 3, 3): -f*x*mp.sin(y)**2,
             (2, 1, 2): 1/x, (3, 1, 3): 1/x,
             (2, 3, 3): -mp.sin(y)*mp.cos(y), (3, 2, 3): mp.cot(y)}
        g.update({(a, c, b): v for (a, b, c), v in list(g.items())})
        return g

    def field(x, y):
        return {(2, 3): q*mp.sin(y), (3, 2): -q*mp.sin(y)}

    def partial(function, index, x, y):
        if index == 1:
            return mp.diff(lambda xx: function(xx, y), x)
        if index == 2:
            return mp.diff(lambda yy: function(x, yy), y)
        return mp.mpf(0)

    def first(x, y):
        G, F = connection(x, y), field(x, y)
        return {(a, b, c): partial(lambda xx, yy: field(xx, yy).get((a, b), 0), c, x, y)
                -sum(G.get((k, c, a), 0)*F.get((k, b), 0)
                     +G.get((k, c, b), 0)*F.get((a, k), 0) for k in range(4))
                for a, b, c in product(range(4), repeat=3)}

    G, F, D = connection(r, theta), field(r, theta), first(r, theta)
    H, R = {}, {}
    f = 1-(1+eta)/r+eta/r**2
    metric = (f, 1/f, r*r, (r*mp.sin(theta))**2)
    frame = tuple(1/mp.sqrt(v) for v in metric)
    for a, b, c, d in product(range(4), repeat=4):
        H[a, b, c, d] = partial(lambda x, y: first(x, y)[a, b, c], d, r, theta)-sum(
            G.get((k, d, a), 0)*D[k, b, c]+G.get((k, d, b), 0)*D[a, k, c]
            +G.get((k, d, c), 0)*D[a, b, k] for k in range(4))
        R[a, b, c, d] = metric[c]*(partial(lambda x, y: connection(x, y).get((c, b, d), 0), a, r, theta)
            -partial(lambda x, y: connection(x, y).get((c, a, d), 0), b, r, theta)
            +sum(G.get((c, a, k), 0)*G.get((k, b, d), 0)
                 -G.get((c, b, k), 0)*G.get((k, a, d), 0) for k in range(4)))
    result = {}
    for name, tensor, scale in (('F', F, 1), ('D', D, mass), ('H', H, mass**2), ('R', R, mass**2)):
        result[name] = {key: value*mp.fprod(frame[k] for k in key)/scale for key, value in tensor.items()}
    return result


def geometry_check(r, eta, chi='1', mass='1'):
    jet = frame_jet(r, eta, chi, mass)
    coordinate = coordinate_jet(r, eta, chi, mass)
    errors = {}
    for key in ('F', 'H', 'R'):
        errors[key] = max(abs(coordinate[key].get(indices, 0)-number(jet[key].get(indices, 0)))
                          for indices in set(coordinate[key]) | set(jet[key]))
    prefactor = mp.sqrt(number(jet['D_prefactor_squared']))*mp.sign(number(chi))
    errors['D'] = max(abs(coordinate['D'].get(indices, 0)-prefactor*jet['M'].get(indices, 0))
                      for indices in set(coordinate['D']) | set(jet['M']))
    v = invariants(jet)
    return {'r': str(r), 'eta': str(eta), 'errors': {k: mp.nstr(v, 40) for k, v in errors.items()},
            'invariants': {k: str(v) for k, v in v.items()},
            'checks_pass': bool(max(errors.values()) < mp.mpf('1e-25')
                and all(v[k] == 0 for k in ('R', 'divergence2', 'A3_residual', 'A4_residual', 'A5_residual')))}


def weak_check(r, eta, t):
    jet = frame_jet(r, eta, '1/100000')
    pieces, determinant = kernel(jet, projected_terms(jet), number(t), 24)
    actual, target = determinant*sum(pieces.values())/number(t)**3, number(weak_coefficient(jet))
    error = abs(actual-target)/abs(target)
    return {'r': str(r), 'eta': str(eta), 't': str(t), 'relative_error': mp.nstr(error, 40),
            'actual': mp.nstr(actual.real, 40), 'target': mp.nstr(target, 40),
            'checks_pass': bool(error < mp.mpf('1e-8'))}


def density(jet, terms, panels, order):
    names = ('second_derivative', 'ricci', 'field_riemann', 'riemann', 'gradient_squared')
    def integrand(t):
        pieces, determinant = kernel(jet, terms, t, order)
        factor = -mp.exp(-t)/(8*mp.pi**2*t**3)
        z = t*number(jet['B'])
        return [factor*determinant*pieces[key] for key in names]+[factor*(determinant-1-z*z/3)]
    values = panels_integral(integrand, panels, order)
    if max(abs(value.imag) for value in values) > mp.mpf('1e-40'):
        raise ArithmeticError('Unexpected imaginary magnetic Euclidean action')
    return dict(zip(names+('EH',), (value.real for value in values), strict=True))


def run_case(task):
    spec, c = task
    started = time.monotonic()
    mp.mp.dps = c['digits']
    jet = frame_jet(spec['r'], c['eta'], spec['chi_h'], c['m_rplus'])
    terms = projected_terms(jet)
    panels = [number(x) for x in c['proper_time_panels']]
    samples = [density(jet, terms, panels, order) for order in c['orders']]
    tail = density(jet, terms, [panels[-1], number(c['tail_end'])], c['orders'][-1])
    reference = samples[-1]
    scale = sum(abs(v) for k, v in reference.items() if k != 'EH')
    spread = max(abs(samples[0][key]-reference[key]) for key in reference if key != 'EH')/scale
    tail_ratio = sum(abs(v) for k, v in tail.items() if k != 'EH')/scale
    total = sum(v for k, v in reference.items() if k != 'EH')
    deleted = reference['second_derivative']+reference['gradient_squared']
    return {'spec': spec, 'samples': [{k: mp.nstr(v, 45) for k, v in row.items()} for row in samples],
            'tail': {k: mp.nstr(v, 45) for k, v in tail.items()},
            'total_density_over_m4': mp.nstr(total, 45),
            'local_density_ratio_to_EH_not_error_bound': mp.nstr(total/reference['EH'], 45),
            'deleting_gradients_changes_density_by': mp.nstr(-deleted, 45),
            'piece_normalized_order_spread': mp.nstr(spread, 40),
            'piece_normalized_tail': mp.nstr(tail_ratio, 40),
            'checks_pass': bool(spread < number(c['integration_tolerance']) and tail_ratio < number(c['tail_tolerance'])),
            'pid': os.getpid(), 'native_threads': len(list(Path('/proc/self/task').iterdir())),
            'elapsed_seconds': time.monotonic()-started}


def calculate(config):
    c = config['calculation']
    mp.mp.dps = c['digits']
    geometry = [geometry_check(r, c['eta']) for r in c['radii']]+[geometry_check('7/4', '1/3')]
    weak = [weak_check(r, c['eta'], t) for r in c['radii'] for t in ('7/10', '13/10')]
    if not all(row['checks_pass'] for row in geometry+weak):
        return {'geometry': geometry, 'weak': weak, 'cases': [], 'all_calculation_checks_pass': False}, []
    for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        os.environ[key] = '1'
    tasks = [({'r': r, 'chi_h': chi}, c) for r in c['radii'] for chi in c['chi_h']]
    with processes.get_context('spawn').Pool(min(config['resources']['workers'], len(tasks))) as pool:
        rows = pool.map(run_case, tasks)
    timings = [{key: row.pop(key) for key in ('pid', 'native_threads', 'elapsed_seconds')} for row in rows]
    return {'geometry': geometry, 'weak': weak, 'cases': rows,
            'all_calculation_checks_pass': all(row['checks_pass'] for row in rows),
            'scope': 'Euclidean local background action density; not an observable bound',
            'full_coupled_second_variation': None, 'scattering_correction_bound': None,
            'full_EFT_remainder_bound': None, 'lifetime': None, 'quantum_distinguishability': None,
            'novelty_claim': False}, timings


def deadline(signum, frame):
    raise TimeoutError('Frozen curvature action budget exceeded')


def main():
    config = load_config()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT/'.calculation.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        created, started = datetime.now(timezone.utc), time.monotonic()
        report = {'created_utc': created.isoformat(), 'config_sha256': CONFIG_HASH,
                  'contract_sha256': CONTRACT_HASH, 'script_sha256': digest(Path(__file__).read_bytes()),
                  'dependencies': config['dependencies'], 'new_retained_acquisition_bytes': 0}
        previous = signal.signal(signal.SIGALRM, deadline)
        signal.alarm(config['resources']['numerical_wall_seconds_max'])
        try:
            report['result'], report['worker_timings'] = calculate(config)
            report['status'] = 'BACKGROUND_ACTION_CHECKED' if report['result']['all_calculation_checks_pass'] else 'CHECK_FAILURES_PRESERVED'
        except Exception as error:
            report.update(status='ARITHMETIC_FAILURE_PRESERVED', error=f'{type(error).__name__}: {error}')
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, previous)
        report['elapsed_seconds'] = time.monotonic()-started
        payload = json.dumps(report, indent=2, allow_nan=False)+'\n'
        if len(payload.encode()) > config['resources']['derived_bytes_max']:
            raise ValueError('Derived size ceiling exceeded')
        path = OUTPUT/f'curvature_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'path': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
                          'status': report['status'], 'elapsed_seconds': report['elapsed_seconds'],
                          'error': report.get('error')}, indent=2))
        if report['status'] != 'BACKGROUND_ACTION_CHECKED':
            raise SystemExit(1)


if __name__ == '__main__':
    main()

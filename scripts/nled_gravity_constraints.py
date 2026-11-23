#!/usr/bin/env python3
"""Classical Lorentzian Einstein-Maxwell mode and constraint calibration."""

from datetime import datetime, timezone
from itertools import product
import fcntl
import json
import math
import multiprocessing as processes
import os
from pathlib import Path
import shutil
import time

import mpmath as mp
import numpy as np

import nled_mode_projection as modes

ROOT = modes.ROOT
CONFIG = ROOT/'config/discovery_nled_gravity_constraints_v1.json'
OUTPUT = ROOT/'data/derived/nled-gravity-constraints-v1'
FIELDS = {'h0': 2, 'h1': 2, 'p0': 3, 'p1': 3, 'G': 3, 's': 3}
N = modes.number


def metric_functions(radius, eta):
    r, eta = N(radius), N(eta)
    return (1-(1+eta)/r+eta/r**2, (1+eta)/r**2-2*eta/r**3,
            -2*(1+eta)/r**3+6*eta/r**4)


def empty_profiles():
    return {name: modes.profile(order) for name, order in FIELDS.items()}


def fixture(family):
    if family not in (0, 1):
        raise ValueError('Unknown frozen profile family')
    return {name: modes.profile(order, {(a, b): mp.mpf((-1)**(i+b+family*a)*(i+1)*(1+a+2*b+family))/37
                                       for a, b in modes.derivative_keys(order)})
            for i, (name, order) in enumerate(FIELDS.items())}


def weighted(values, nt, nr, power, radius):
    r = N(radius)
    return sum(math.comb(nr, k)*(-1)**k*mp.rf(power, k)*r**(-power-k)*values[(nt, nr-k)]
               for k in range(nr+1))


def gauge_profiles(radius, chi, family=0, omit_magnetic=False):
    r, chi = N(radius), N(chi)
    xi = modes.profile(3, {(a, b): mp.mpf((-1)**b*(1+2*a+b+family))/23 for a, b in modes.derivative_keys(3)})
    theta = modes.profile(4, {(a, b): mp.mpf((-1)**a*(2+a+3*b+family))/29 for a, b in modes.derivative_keys(4)})
    result = empty_profiles()
    for nt, nr in result['h0']:
        result['h0'][(nt, nr)] = -xi[(nt+1, nr)]
        result['h1'][(nt, nr)] = -xi[(nt, nr+1)]+2*weighted(xi, nt, nr, 1, r)
    for nt, nr in result['p0']:
        result['p0'][(nt, nr)] = -theta[(nt+1, nr)]
        result['p1'][(nt, nr)] = -theta[(nt, nr+1)]
        result['s'][(nt, nr)] = theta[(nt, nr)]
        if not omit_magnetic:
            result['s'][(nt, nr)] += chi*weighted(xi, nt, nr, 2, r)
    result['G'] = xi
    return result


def invariant_profiles(profiles, radius, chi):
    r, chi = N(radius), N(chi)
    out = {name: modes.profile(2) for name in ('h0', 'h1', 'p0', 'p1')}
    G, s = profiles['G'], profiles['s']
    for a, b in modes.derivative_keys(2):
        out['h0'][a, b] = profiles['h0'][a, b]+G[a+1, b]
        out['h1'][a, b] = profiles['h1'][a, b]+G[a, b+1]-2*weighted(G, a, b, 1, r)
        out['p0'][a, b] = profiles['p0'][a, b]+s[a+1, b]-chi*weighted(G, a+1, b, 2, r)
        out['p1'][a, b] = profiles['p1'][a, b]+s[a, b+1]-chi*weighted(G, a, b+1, 2, r)
    return out


def restored_primitive(radius, eta, chi, theta, profiles):
    if set(profiles) != set(FIELDS):
        raise ValueError('All six restored profiles required')
    for name, order in FIELDS.items():
        if set(profiles[name]) != modes.derivative_keys(order):
            raise ValueError(f'Incomplete restored profile: {name}')
        if not all(mp.isfinite(v) and mp.im(v) == 0 for v in profiles[name].values()):
            raise ValueError('Finite real profiles required')
    p = modes.mode_primitive(radius, eta, chi, theta,
                             {name: profiles[name] for name in modes.FIELDS}, 'lorentzian')
    Y, _ = modes.harmonics(theta)
    sn, cs, C = mp.sin(N(theta)), mp.cos(N(theta)), mp.sqrt(5/(16*mp.pi))
    T = (-6*C*sn**3, -18*C*sn**2*cs, -18*C*(2*sn*cs**2-sn**3))
    for order, key in enumerate(('g', 'g1', 'g2')):
        for indices in product(range(4), repeat=order):
            value = modes.separated_derivative(profiles['G'], T, indices)
            p[key][(2, 3)+indices] += value
            p[key][(3, 2)+indices] += value
    for order, key in enumerate(('a1', 'a2', 'a3'), 1):
        for indices in product(range(4), repeat=order):
            p[key][(2,)+indices] += modes.separated_derivative(profiles['s'], Y[1:], indices)
    return p


def field_equations(primitive, kappa2):
    """Covariant E_ab and contravariant J^a, without Euclidean continuation."""
    g, dg, ddg, a1, a2 = (primitive[k] for k in ('g', 'g1', 'g2', 'a1', 'a2'))
    contract = modes.jets.einsum
    inverse = modes.jets.array(mp.matrix(g.tolist())**-1)
    dinverse = -contract('ia,abd,bj->ijd', inverse, dg, inverse)
    C = dg.transpose(0, 2, 1)+dg-dg.transpose(2, 0, 1)
    dC = ddg.transpose(0, 2, 1, 3)+ddg-ddg.transpose(2, 0, 1, 3)
    connection = contract('il,ljk->ijk', inverse, C)/2
    dconnection = (contract('ild,ljk->ijkd', dinverse, C)+contract('il,ljkd->ijkd', inverse, dC))/2
    ricci = (contract('kijk->ij', dconnection)-contract('kikj->ij', dconnection)
             + contract('kkl,lij->ij', connection, connection)-contract('kjl,lik->ij', connection, connection))
    scalar = np.asarray(contract('ij,ij->', inverse, ricci)).item()
    F, dF = a1.T-a1, a2.transpose(1, 0, 2)-a2
    norm = np.asarray(contract('ia,jb,ij,ab->', inverse, inverse, F, F)).item()
    stress = F@inverse@F.T-g*norm/4
    einstein = ricci-g*scalar/2-N(kappa2)*stress
    covariant = dF-contract('mki,mj->ijk', connection, F)-contract('mkj,im->ijk', connection, F)
    current = contract('ac,bd,cda->b', inverse, inverse, covariant)
    return mp.matrix(list(einstein.flat)+list(current))


def linearized(radius, eta, chi, theta, profiles, kappa2):
    base = restored_primitive(radius, eta, chi, theta, empty_profiles())
    full = restored_primitive(radius, eta, chi, theta, profiles)
    delta = {k: full[k]-base[k] for k in base}
    return mp.diff(lambda amplitude: field_equations({k: base[k]+amplitude*delta[k] for k in base}, kappa2), mp.mpf(0))


def source_equations(radius, eta, chi, kappa2, profiles):
    r, chi, kappa2 = map(N, (radius, chi, kappa2))
    f, fp, fpp = metric_functions(r, eta)
    p = invariant_profiles(profiles, r, chi)
    h0, h1, p0, p1 = (p[name] for name in ('h0', 'h1', 'p0', 'p1'))
    q, qr, qt = p0[0, 1]-p1[1, 0], p0[0, 2]-p1[1, 1], p0[1, 1]-p1[2, 0]
    A = f*(h0[0, 2]-h1[1, 1]-2*h1[1, 0]/r)-(fpp+6/r**2)*h0[0, 0]-2*kappa2*chi*p0[0, 0]/r**2
    B = (-h0[1, 1]+2*h0[1, 0]/r+h1[2, 0])/f+(fpp+(6-2*f)/r**2)*h1[0, 0]+2*kappa2*chi*p1[0, 0]/r**2
    C = f*h1[0, 1]+fp*h1[0, 0]-h0[1, 0]/f
    D = qr+2*q/r-6*p0[0, 0]/(r**2*f)-6*chi*h0[0, 0]/(r**4*f)
    E = -qt+6*f*p1[0, 0]/r**2+6*chi*f*h1[0, 0]/r**4
    H = (p1[0, 1]+chi*h1[0, 1]/r**2-2*chi*h1[0, 0]/r**3
         +fp/f*(p1[0, 0]+chi*h1[0, 0]/r**2)-(p0[1, 0]+chi*h0[1, 0]/r**2)/f**2)
    return A, B, C, D, E, H


def source_tensor(radius, eta, chi, theta, kappa2, profiles):
    r = N(radius)
    f = metric_functions(r, eta)[0]
    A, B, C, D, E, H = source_equations(r, eta, chi, kappa2, profiles)
    Y, S = modes.harmonics(theta)
    T = -mp.sin(N(theta))*(Y[2]-mp.cot(N(theta))*Y[1])
    result = mp.matrix(20, 1)
    for a, b, value in ((0, 3, -S[0]*A/2), (1, 3, S[0]*B/2), (2, 3, -T*C/2)):
        result[4*a+b] = result[4*b+a] = value
    result[16], result[17], result[18] = Y[0]*D, Y[0]*E, f*Y[1]*H/r**2
    return result


def source_euler(radius, eta, chi, kappa2, profiles):
    r, kappa2 = N(radius), N(kappa2)
    f = metric_functions(r, eta)[0]
    A, B, C, D, E, H = source_equations(r, eta, chi, kappa2, profiles)
    return mp.matrix([-3*A/(kappa2*f), -3*f*B/kappa2, -r*r*D, -r*r*E, 12*C/(kappa2*r*r), 6*f*H])


def bulk_action(radius, eta, chi, kappa2, x):
    """x contains six field values, then their time and radial derivatives."""
    r, chi, kappa2 = map(N, (radius, chi, kappa2))
    f = metric_functions(r, eta)[0]
    h0, h1, p0, p1, G, _ = x[:6]
    k0, k1 = h0+x[10], h1+x[16]-2*G/r
    w, q = x[12]-x[7]-2*h0/r, x[14]-x[9]
    v0, v1 = p0+x[11]+chi*h0/r**2, p1+x[17]+chi*h1/r**2
    return 3*w*w/(2*kappa2)+6/(kappa2*r*r)*(k0*k0/f-f*k1*k1)+r*r*q*q/2+3*(v0*v0/f-f*v1*v1)


def action_coordinates(profiles):
    return [profiles[name][a, b] for a, b in ((0, 0), (1, 0), (0, 1)) for name in FIELDS]


def action_euler(radius, eta, chi, kappa2, profiles):
    r = N(radius)
    x = action_coordinates(profiles)
    xt = [profiles[name][a+1, b] for a, b in ((0, 0), (1, 0), (0, 1)) for name in FIELDS]
    xr = [profiles[name][a, b+1] for a, b in ((0, 0), (1, 0), (0, 1)) for name in FIELDS]
    def gradient(at_r, at_x, indices):
        def partial(i):
            def function(value):
                changed = at_x.copy()
                changed[i] = value
                return bulk_action(at_r, eta, chi, kappa2, changed)
            return mp.diff(function, at_x[i])
        return mp.matrix([partial(i) for i in indices])
    values = gradient(r, x, range(6))
    dt = mp.diff(lambda step: gradient(r, [a+step*b for a, b in zip(x, xt)], range(6, 12)), 0)
    dr = mp.diff(lambda step: gradient(r+step, [a+step*b for a, b in zip(x, xr)], range(12, 18)), 0)
    return values-dt-dr


def max_error(actual, reference):
    return max(abs(a-b)/max(1, abs(b)) for a, b in zip(actual, reference))


def task_worker(task):
    started = time.monotonic()
    with mp.workdps(task['dps']):
        r, eta, chi, theta = (N(task[k]) for k in ('radius', 'eta', 'chi', 'theta'))
        kappa2 = 2*eta/chi**2
        restored = fixture(task['family'])
        fixed = {name: values.copy() for name, values in restored.items()}
        fixed['G'], fixed['s'] = modes.profile(3), modes.profile(3)
        gauge = gauge_profiles(r, chi, task['family'])
        background = field_equations(restored_primitive(r, eta, chi, theta, empty_profiles()), kappa2)
        comparisons = {}
        responses = {}
        for name, profiles in (('fixed', fixed), ('restored', restored)):
            direct = linearized(r, eta, chi, theta, profiles, kappa2)
            source = source_tensor(r, eta, chi, theta, kappa2, profiles)
            comparisons[name+'_tensor_error'] = max_error(direct, source)
            euler = action_euler(r, eta, chi, kappa2, profiles)
            comparisons[name+'_action_error'] = max_error(euler, source_euler(r, eta, chi, kappa2, profiles))
            responses[name] = {'direct_tensor': [mp.nstr(v, 45) for v in direct],
                               'action_euler': [mp.nstr(v, 45) for v in euler]}
        null = linearized(r, eta, chi, theta, gauge, kappa2)
        shifted = {name: {k: value+gauge[name][k] for k, value in values.items()} for name, values in restored.items()}
        before, after = (bulk_action(r, eta, chi, kappa2, action_coordinates(p)) for p in (restored, shifted))
        comparisons.update(background_absolute_residual=max(abs(v) for v in background),
                           pure_gauge_absolute_residual=max(abs(v) for v in null),
                           action_gauge_error=abs(before-after)/max(1, abs(before)))
        wrong_kappa = kappa2*mp.mpf('1.01')
        bad_background = field_equations(restored_primitive(r, eta, chi, theta, empty_profiles()), wrong_kappa)
        bad_gauge = linearized(r, eta, chi, theta, gauge, wrong_kappa)
        missing = linearized(r, eta, chi, theta, gauge_profiles(r, chi, task['family'], True), kappa2)
        negatives = {'wrong_background': max(abs(v) for v in bad_background),
                     'off_shell_gauge_residual': max(abs(v) for v in bad_gauge),
                     'missing_magnetic_gauge_term': max(abs(v) for v in missing)}
        passed = all(v < mp.mpf('1e-35') for v in comparisons.values()) and all(v > mp.mpf('1e-8') for v in negatives.values())
        encode = lambda values: {k: mp.nstr(v, 45) for k, v in values.items()}
        return {'task': task, 'errors': encode(comparisons), 'negative_controls': encode(negatives), 'responses': responses,
                'restored_source_euler': [mp.nstr(v, 45) for v in source_euler(r, eta, chi, kappa2, restored)],
                'all_checks_pass': passed, 'worker': {'pid': os.getpid(), 'native_threads': len(list(Path('/proc/self/task').iterdir())),
                                                    'elapsed_seconds': time.monotonic()-started}}


def load_config():
    config = json.loads(CONFIG.read_text())
    for name, sha in config['dependencies'].items():
        if modes.jets.digest((ROOT/name).read_bytes()) != sha:
            raise ValueError(f'Frozen gravity dependency changed: {name}')
    if shutil.disk_usage(ROOT).free-config['max_output_bytes'] < config['minimum_free_bytes']:
        raise ValueError('Disk reserve would be violated')
    modes.load_config()
    return config


def main():
    config = load_config()
    for key in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
        os.environ[key] = '1'
    tasks = [dict(radius=r, eta=config['eta'], chi=chi, theta=theta, family=family, dps=dps)
             for r, theta, chi, family, dps in product(config['radii'], config['angles'], config['charges'],
                                                      config['families'], config['precisions'])]
    OUTPUT.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    with (OUTPUT/'.calculation.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        with processes.get_context('spawn').Pool(min(config['workers'], len(tasks)), maxtasksperchild=1) as pool:
            rows = pool.map_async(task_worker, tasks).get(timeout=config['wall_seconds'])
        timings = [row.pop('worker') for row in rows]
        precision_errors = []
        with mp.workdps(max(config['precisions'])):
            for low, high in zip(rows[::2], rows[1::2]):
                errors = [max_error(map(mp.mpf, low['responses'][name][key]),
                                    map(mp.mpf, high['responses'][name][key]))
                          for name in ('fixed', 'restored') for key in ('direct_tensor', 'action_euler')]
                precision_errors.append(mp.nstr(max(errors), 45))
            passed = all(r['all_checks_pass'] for r in rows) and all(mp.mpf(v) < mp.mpf('1e-35') for v in precision_errors)
        result = {'created_utc': datetime.now(timezone.utc).isoformat(), 'elapsed_seconds': time.monotonic()-started,
                  'config_sha256': modes.jets.digest(CONFIG.read_bytes()), 'dependencies': config['dependencies'],
                  'worker_timings': timings, 'rows': rows, 'precision_errors_at_stored_digits': precision_errors,
                  'all_checks_pass': passed, 'status': 'CLASSICAL_BULK_CONSTRAINT_CALIBRATION_CHECKED' if passed else 'CALIBRATION_FAILED',
                  'raw_Einstein_Hilbert_boundary_matching': None, 'complete_NLED_curvature_action': None,
                  'quantum_scattering_correction': None, 'novelty_claim': False}
        payload = json.dumps(result, indent=2, allow_nan=False)+'\n'
        if len(payload.encode()) > config['max_output_bytes']:
            raise ValueError('Output cap exceeded')
        path = OUTPUT/('constraints_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')+'.json')
        with path.open('x') as output:
            output.write(payload)
        print(json.dumps({'path': str(path), 'sha256': modes.jets.digest(payload.encode()), 'status': result['status'],
                          'elapsed_seconds': result['elapsed_seconds'], 'workers': len({w['pid'] for w in timings})}, indent=2))
        if not passed:
            raise SystemExit(1)


if __name__ == '__main__':
    main()

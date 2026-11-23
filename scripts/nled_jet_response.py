#!/usr/bin/env python3
"""Off-background Euclidean curvature action from consistent local field jets."""

from datetime import datetime, timezone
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
import numpy as np

import nled_curvature_action as magnetic
from geometry_bridge_benchmark import ROOT, check_budget, digest

CONFIG = ROOT/'config/discovery_nled_jet_v1.json'
CONTRACT = ROOT/'docs/nled_jet_contract_20260918.md'
CONFIG_HASH = '2dd91573418e57079ff1e77c749c00d73b8656989f03c9ffb8e1cd13a9e931f0'
CONTRACT_HASH = 'eb0c87ccb1ca6f9cc51851bb5ca97ae017b4de5fd70208bbe6476d3ce60ddd3e'
OUTPUT = ROOT/'data/derived/nled-jet-v1'
N = magnetic.number


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen jet input changed')
    config = json.loads(CONFIG.read_text())
    for name, expected in config['dependencies'].items():
        if digest((ROOT/name).read_bytes()) != expected:
            raise ValueError(f'Frozen jet dependency changed: {name}')
    magnetic.load_config()
    check_budget(config, shutil.disk_usage(ROOT).free-config['resources']['additional_metadata_reserve_bytes'])
    return config


def zeros(rank):
    result = np.empty((4,)*rank, dtype=object)
    result.fill(mp.mpf(0))
    return result


def array(matrix):
    return np.array(matrix.tolist(), dtype=object)


def einsum(pattern, *arrays):
    return np.einsum(pattern, *arrays, optimize=True)


def transform(tensor, frame):
    rank = tensor.ndim
    old, new = 'ijkl'[:rank], 'abcd'[:rank]
    factors = [a+b for a, b in zip(old, new)]
    return einsum(','.join(factors+[old])+'->'+new, *([frame]*rank), tensor)


def rn_primitive(radius, eta, chi_h):
    r, eta, chi = map(N, (radius, eta, chi_h))
    if r <= 1 or not 0 <= eta < 1:
        raise ValueError('Require nonextremal exterior')
    f, fp, fpp = 1-(1+eta)/r+eta/r**2, (1+eta)/r**2-2*eta/r**3, -2*(1+eta)/r**3+6*eta/r**4
    g, g1, g2 = zeros(2), zeros(3), zeros(4)
    for i, value in enumerate((f, 1/f, r*r, r*r)):
        g[i, i] = value
    for i, value in enumerate((fp, -fp/f**2, 2*r, 2*r)):
        g1[i, i, 1] = value
    for i, value in enumerate((fpp, 2*fp**2/f**3-fpp/f**2, 2, 2)):
        g2[i, i, 1, 1] = value
    g2[3, 3, 2, 2] = -2*r*r
    a1, a2, a3 = zeros(2), zeros(3), zeros(4)
    a1[3, 2], a3[3, 2, 2, 2] = chi, -chi
    return {'g': g, 'g1': g1, 'g2': g2, 'a1': a1, 'a2': a2, 'a3': a3}


def perturbations(radius, eta):
    base = rn_primitive(radius, eta, '0')
    r = N(radius)
    coframe = [mp.sqrt(base['g'][i, i]) for i in range(4)]
    k = [coframe[i]*value for i, value in enumerate(map(N, ('1/2', '1/3', '2/5', '0')))]
    modes = [{name: zeros(t.ndim) for name, t in base.items()} for _ in range(3)]
    modes[0]['a1'][0, 1] = -1
    modes[0]['a2'][0, 1, 1] = 2/r
    modes[0]['a3'][0, 1, 1, 1] = -6/r**2
    for a in range(4):
        modes[1]['a1'][3, a] = r*N('3/5')*k[a]
        for b in range(4):
            modes[1]['a2'][3, a, b] = -r*N('4/5')*k[a]*k[b]
            for c in range(4):
                modes[1]['a3'][3, a, b, c] = -r*N('3/5')*k[a]*k[b]*k[c]
    for i, j in ((0, 2), (2, 0)):
        scale = coframe[0]*coframe[2]
        modes[2]['g'][i, j] = scale*N('4/5')
        for a in range(4):
            modes[2]['g1'][i, j, a] = scale*N('3/5')*k[a]
            for b in range(4):
                modes[2]['g2'][i, j, a, b] = -scale*N('4/5')*k[a]*k[b]
    return modes


def combine(base, modes, amplitudes):
    return {key: value+sum((mode[key]*amp for mode, amp in zip(modes, amplitudes, strict=True)),
                            np.zeros_like(value)) for key, value in base.items()}


def covariant_jet(primitive, mass):
    g, g1, g2, a1, a2, a3 = (primitive[key] for key in ('g', 'g1', 'g2', 'a1', 'a2', 'a3'))
    gm = mp.matrix(g.tolist())
    lower = mp.cholesky(gm)
    invg, frame = array(gm**-1), array(lower.T**-1)
    invg1 = -einsum('ia,abd,bj->ijd', invg, g1, invg)
    C = g1.transpose(0, 2, 1)+g1-g1.transpose(2, 0, 1)
    C1 = g2.transpose(0, 2, 1, 3)+g2-g2.transpose(2, 0, 1, 3)
    G = einsum('il,ljk->ijk', invg, C)/2
    G1 = (einsum('ild,ljk->ijkd', invg1, C)+einsum('il,ljkd->ijkd', invg, C1))/2
    F = a1.T-a1
    F1 = a2.transpose(1, 0, 2)-a2
    F2 = a3.transpose(1, 0, 2, 3)-a3
    D = F1-einsum('mki,mj->ijk', G, F)-einsum('mkj,im->ijk', G, F)
    H = (F2-einsum('mkil,mj->ijkl', G1, F)-einsum('mki,mjl->ijkl', G, F1)
         -einsum('mkjl,im->ijkl', G1, F)-einsum('mkj,iml->ijkl', G, F1)
         -einsum('mli,mjk->ijkl', G, D)-einsum('mlj,imk->ijkl', G, D)
         -einsum('mlk,ijm->ijkl', G, D))
    # R_abcd = g_cs ([partial_a Gamma^s_bd - partial_b Gamma^s_ad] + Gamma Gamma).
    Rupper = G1.transpose(3, 1, 0, 2)-G1.transpose(1, 3, 0, 2)
    Rupper += einsum('sak,kbd->absd', G, G)-einsum('sbk,kad->absd', G, G)
    R = einsum('cs,absd->abcd', g, Rupper)
    mass = N(mass)
    result = {key: transform(value, frame)/scale for key, value, scale in
              (('F', F, 1), ('D', D, mass), ('H', H, mass**2), ('R', R, mass**2))}
    result['Ricci'] = einsum('abad->bd', result['R'])
    result['scalar_R'] = np.asarray(einsum('aa->', result['Ricci'])).item()
    result['sqrtg'] = mp.fprod(lower[i, i] for i in range(4))
    return result


def field_blocks(F):
    eye = np.eye(4, dtype=object)
    electric = [F[0, i] for i in (1, 2, 3)]
    magnetic_field = [F[2, 3], -F[1, 3], F[1, 2]]
    e2, b2 = (sum(v*v for v in vector) for vector in (electric, magnetic_field))
    pf = sum(a*b for a, b in zip(electric, magnetic_field))
    cross2 = sum((electric[i]*magnetic_field[j]-electric[j]*magnetic_field[i])**2 for i, j in ((0, 1), (0, 2), (1, 2)))
    delta = mp.sqrt((e2-b2)**2+4*cross2)
    high2 = (e2+b2+delta)/2
    low2 = pf**2/high2 if high2 else mp.mpf(0)
    if delta:
        lowP = (F@F+high2*eye)/delta
        highP = eye-lowP
    else:
        lowP, highP = eye, np.zeros((4, 4), dtype=object)
    return (mp.sqrt(low2), mp.sqrt(high2)), np.array([lowP, highP, F@lowP, F@highP], dtype=object)


def scalar_block(t, frequency, u=None):
    z = t*frequency
    if abs(z) >= mp.mpf('1e-8'):
        if u is None:
            b, db, gf, ddb, dgf = magnetic.coincident(z)
            return ((b[1], 0), (0, db[2]/frequency), (0, gf[2]/frequency), (ddb[1], 0), (dgf[1], 0))
        b, db, gf = magnetic.separated(z, u)
        return tuple((v[1], v[2]/frequency) for v in (b, db, gf))
    count = 3 if not z else max(3, int(mp.ceil((mp.mp.dps+20)/(-2*mp.log10(abs(z))))))
    if u is None:
        coth, tanh = mp.mpf(0), mp.mpf(0)
        for n in range(1, count+1):
            coef = 2**(2*n)*mp.bernoulli(2*n)/mp.factorial(2*n)
            coth += coef*z**(2*n-2)
            tanh += (2**(2*n)-1)*coef*z**(2*n-2)
        return ((-coth/2, 0), (0, -1j*t*coth), (0, -1j*t*tanh),
                (-2*(1+z*z*coth), 0), (-2*z*z*tanh, 0))
    bs = bo = ds = do = fs = fo = mp.mpf(0)
    for n in range(count):
        power = (4*z*z)**n
        bs -= 2*power*mp.bernpoly(2*n+2, u)/mp.factorial(2*n+2)
        bo -= 4j*t*power*mp.bernpoly(2*n+3, u)/mp.factorial(2*n+3)
        ds -= 2*power*mp.bernpoly(2*n+1, u)/mp.factorial(2*n+1)
        do -= 4j*t*power*mp.bernpoly(2*n+2, u)/mp.factorial(2*n+2)
        fs += power*mp.eulerpoly(2*n, u)/mp.factorial(2*n)
        fo += 2j*t*power*mp.eulerpoly(2*n+1, u)/mp.factorial(2*n+1)
    return ((bs, bo), (ds, do), (fs, fo))


def green_vectors(frequencies, t, u=None):
    low, high = (scalar_block(t, value, u) for value in frequencies)
    return tuple((a[0], b[0], a[1], b[1]) for a, b in zip(low, high))


def determinant(frequencies, t):
    return mp.fprod(t*b*mp.coth(t*b) if b else 1 for b in frequencies)


def coefficients(jet):
    frequencies, basis = field_blocks(jet['F'])
    F, D, H, R, ric = (jet[key] for key in ('F', 'D', 'H', 'R', 'Ricci'))
    # Project tensor contractions once per field jet, not at every worldline node.
    definitions = {
        'h1': ('mnab,iab,jmn->ij', (H, basis, basis)),
        'h2': ('mnab,imb,jna->ij', (H+H.transpose(0, 1, 3, 2), basis, basis)),
        'ric': ('ab,iab->i', (ric, basis)),
        'fr1': ('lv,labm,ivm,jab->ij', (F, R, basis, basis)),
        'fr2': ('lv,labm,iam,jvb->ij', (F, R, basis, basis)),
        'fr3': ('lv,labm,ibm,jva->ij', (F, R, basis, basis)),
        'fr4': ('lv,labm,imv,jab->ij', (F, R, basis, basis)),
        'r1': ('mabn,ima,jbn->ij', (R, basis, basis)),
        'r2': ('mabn,imb,jan->ij', (R, basis, basis)),
        'r3': ('mabn,imn,jab->ij', (R, basis, basis)),
        'r4': ('mabn,iab,jmn->ij', (R, basis, basis)),
        'r5': ('mabn,inb,jma->ij', (R, basis, basis)),
        'r6': ('mabn,iab,jmn->ij', (R, basis, basis)),
        'd1': ('abc,mnd,ian,jbm,kcd->ijk', (D, D, basis, basis, basis)),
        'd2': ('abc,mnd,ian,jbd,kcm->ijk', (D, D, basis, basis, basis)),
        'd3': ('abc,mnd,icd,jam,kbn->ijk', (D, D, basis, basis, basis))}
    terms = {}
    for name, (labels, arrays) in definitions.items():
        tensor = einsum(labels, *arrays)
        terms[name] = [(index, tensor[index]) for index in np.ndindex(tensor.shape) if tensor[index] != 0]
    return frequencies, terms


def renormalized_kernel(jet, prepared, t, order):
    frequencies, terms = prepared
    b, db, gf, ddb, dgf = green_vectors(frequencies, t)
    e = lambda key, *vectors: magnetic.evaluate(terms[key], *vectors)
    pieces = {
        'second_derivative': 1j*t*t/8*(e('h1', b, db)-2*e('h1', b, gf)+e('h2', db, b)),
        'ricci': t/3*e('ric', b),
        'field_riemann': -1j*t*t/24*(e('fr1', db, b)+e('fr2', db, b)+e('fr3', db, b)+4*e('fr4', gf, b)),
        'riemann': t/12*(e('r1', db, db)+e('r2', db, db)+e('r3', ddb, b)
                        +e('r4', db, gf)+e('r5', db, gf)-e('r6', b, dgf))}
    points = {mp.mpf(0), mp.mpf(1)}
    for freq in frequencies:
        if freq:
            for v in (1/(t*freq), 10/(t*freq)):
                if 0 < v < 1:
                    points.update((v, 1-v))
    def integrand(u):
        b, db, gf = green_vectors(frequencies, t, u)
        return [e('d1', db, db, b)+e('d2', db, b, db)+mp.mpf('1.5')*e('d3', b, gf, gf)]
    pieces['gradient_squared'] = -t**3/6*magnetic.panels_integral(integrand, sorted(points), order)[0]
    value = determinant(frequencies, t)*sum(pieces.values())+t*jet['scalar_R']/12
    return jet['sqrtg']*value, pieces


def weak_invariants(jet):
    F, D, H, R, ric = (jet[key] for key in ('F', 'D', 'H', 'R', 'Ricci'))
    get = lambda pattern, *args: np.asarray(einsum(pattern, *args)).item()
    RFF = get('abcd,ab,cd->', R, F, F)
    RicFF = get('ab,ac,bc->', ric, F, F)
    D2 = get('abc,abc->', D, D)
    box = get('ab,abcc->', F, H)
    div = get('aba,cbc->', D, D)
    div1 = D2+box
    div2 = get('maa,mbb->', D, D)+get('ma,mbba->', F, H)-get('mab,mba->', D, D)-get('ma,mbab->', F, H)
    rf2 = jet['scalar_R']*get('ab,ab->', F, F)
    si = -rf2/72+RicFF/180+RFF/36-D2/180+box/36
    dh = -(5*rf2-26*RicFF+2*RFF+24*div)/360
    return {'SI': si, 'DH': dh, 'div1': div1, 'div2': div2,
            'A9_error': div2-(div-D2/2+RFF/2-RicFF),
            'SI_DH_error': si-dh-div1/36-div2/15}


def serialize(value):
    if isinstance(value, dict):
        return {str(k): serialize(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [serialize(v) for v in value]
    if isinstance(value, (mp.mpf, mp.mpc)):
        return mp.nstr(value, 42)
    return value


def hessian_task(task):
    spec, c = task
    started = time.monotonic()
    mp.mp.dps = c['digits']
    base = rn_primitive(c['radius'], c['eta'], spec['chi_h'])
    modes = perturbations(c['radius'], c['eta'])
    t, i, j = N(spec['t']), spec['i'], spec['j']
    cache = {}
    def value(amplitudes, order):
        key = tuple(amplitudes)
        if key not in cache:
            jet = covariant_jet(combine(base, modes, amplitudes), c['m_rplus'])
            cache[key] = (jet, coefficients(jet))
        result = renormalized_kernel(*cache[key], t, order)[0]
        if abs(result.imag) > mp.mpf('1e-35'):
            raise ArithmeticError('Complex local Euclidean kernel')
        return result.real
    samples = []
    for order in c['orders']:
        estimates = []
        for step in c['steps']:
            h = N(step)
            def amp(x, y=0):
                v = [mp.mpf(0)]*3
                v[i] += x
                v[j] += y
                return v
            if i == j:
                estimate = (value(amp(h), order)-2*value(amp(0), order)+value(amp(-h), order))/h**2
            else:
                estimate = (value(amp(h, h), order)-value(amp(h, -h), order)
                            -value(amp(-h, h), order)+value(amp(-h, -h), order))/(4*h*h)
            estimates.append(estimate)
        richardson = [(4*estimates[k+1]-estimates[k])/3 for k in (0, 1)]
        samples.append({'order': order, 'central': estimates, 'richardson': richardson})
    reference = samples[-1]['richardson'][-1]
    floor = t**3/N(c['m_rplus'])**2*N(c['hessian_scale_floor'])
    scale = max(abs(reference), floor)
    step_error = max(abs(row['richardson'][0]-row['richardson'][1]) for row in samples)/scale
    order_error = abs(samples[0]['richardson'][-1]-reference)/scale
    return serialize({'spec': spec, 'samples': samples, 'reference': reference,
                      'scale_floor': floor, 'step_relative_change': step_error,
                      'order_relative_change': order_error,
                      'resolved': bool(abs(reference) > 10*max(step_error, order_error)*scale),
                      'checks_pass': bool(max(step_error, order_error) < N(c['hessian_tolerance'])),
                      'pid': os.getpid(), 'native_threads': len(list(Path('/proc/self/task').iterdir())),
                      'elapsed_seconds': time.monotonic()-started})


def calculate(config):
    c = config['calculation']
    for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        os.environ[key] = '1'
    tasks = [({'chi_h': chi, 't': t, 'i': i, 'j': j}, c)
             for chi in c['chi_h'] for t in c['proper_times'] for i in range(3) for j in range(i, 3)]
    with processes.get_context('spawn').Pool(min(len(tasks), config['resources']['workers'])) as pool:
        rows = pool.map(hessian_task, tasks)
    timings = [{key: row.pop(key) for key in ('pid', 'native_threads', 'elapsed_seconds')} for row in rows]
    return {'entries': rows, 'all_calculation_checks_pass': all(row['checks_pass'] for row in rows),
            'scope': 'Mixed local Euclidean proper-time kernel Hessian in three specified directions',
            'full_mode_projected_quadratic_action': None, 'integrated_retarded_response': None,
            'scattering_correction_bound': None, 'full_EFT_remainder_bound': None,
            'lifetime': None, 'quantum_distinguishability': None, 'novelty_claim': False}, timings


def deadline(signum, frame):
    raise TimeoutError('Frozen local-jet budget exceeded')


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
            report['status'] = 'LOCAL_MIXED_KERNEL_HESSIAN_CHECKED' if report['result']['all_calculation_checks_pass'] else 'CHECK_FAILURES_PRESERVED'
        except Exception as error:
            report.update(status='ARITHMETIC_FAILURE_PRESERVED', error=f'{type(error).__name__}: {error}')
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, previous)
        report['elapsed_seconds'] = time.monotonic()-started
        payload = json.dumps(report, indent=2, allow_nan=False)+'\n'
        if len(payload.encode()) > config['resources']['derived_bytes_max']:
            raise ValueError('Derived ceiling exceeded')
        path = OUTPUT/f'jet_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'path': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
                          'status': report['status'], 'elapsed_seconds': report['elapsed_seconds'],
                          'error': report.get('error')}, indent=2))
        if report['status'] != 'LOCAL_MIXED_KERNEL_HESSIAN_CHECKED':
            raise SystemExit(1)


if __name__ == '__main__':
    main()

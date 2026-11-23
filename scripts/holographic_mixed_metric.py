#!/usr/bin/env python3
"""Actual mixed-state first Einstein response and independent metric force."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import hashlib
import json
import math
import multiprocessing
import os
from pathlib import Path
import time

import numpy as np

from holographic_mixed_null_force import mode_data, ALPHA, D, MASS2
from holographic_bulk_fock_constraints import radial_modes
from holographic_bulk_constraints import background, pack_metric, einstein
from sgb_linear_metric_operator import linear_action, mixed_ricci

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-mixed-metric-v1'
YS = (0., .5, 1., 2., 4., 6.)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inputs():
    names = ['scripts/holographic_mixed_metric.py', 'scripts/holographic_mixed_null_force.py',
             'scripts/holographic_mixed_preparation.py', 'scripts/holographic_bulk_fock_constraints.py',
             'scripts/holographic_bulk_constraints.py', 'scripts/sgb_linear_metric_operator.py',
             'docs/holographic_mixed_metric_argument_20261024.md',
             'docs/holographic_mixed_metric_protocol_20261024.md',
             'data/derived/holographic-mixed-null-force-v1/report.json']
    return {name: sha(ROOT/name) for name in names}


def rel(a, b, floor=1e-12):
    return float(np.linalg.norm(np.asarray(a)-b)/max(np.linalg.norm(a), np.linalg.norm(b), floor))


@lru_cache(maxsize=8)
def nodes(n):
    x, w = np.polynomial.legendre.leggauss(n)
    return (x+1)/2, w/2


@lru_cache(maxsize=16)
def modes(T, last):
    return mode_data(None if T == 0 else T, last=last)


def stress(T, t, r, last=24):
    r = np.asarray(r)
    a = 1+r*r
    coeff, omega = modes(T, last)
    n = np.arange(len(coeff))
    urad, drad = radial_modes(n, n, r[..., None])
    rrad = ((MASS2-omega**2/a[..., None])*urad
            -(1/r+3*r)[..., None]*drad)/a[..., None]
    phase = coeff*np.exp(-1j*t*omega)
    vv = np.asarray([np.sum(phase*(-1j*omega)**k*urad, axis=-1) for k in range(4)])
    vr = np.asarray([np.sum(phase*(-1j*omega)**k*drad, axis=-1) for k in range(4)])
    vrr = np.sum(phase*rrad, axis=-1)
    def square(z):
        return np.asarray([abs(z[0])**2, 2*np.real(z[1]*z[0].conjugate()),
                           2*abs(z[1])**2+2*np.real(z[2]*z[0].conjugate())])
    vt2, vr2, v2 = square(vv[1:]), square(vr), square(vv)
    tt = vt2+a*a*vr2+a*MASS2*v2
    rr = vr2+vt2/(a*a)-MASS2*v2/a
    tr = 2*np.real(vv[1]*vr[0].conjugate())
    pp = r*r*(vt2[0]/a-a*vr2[0]-MASS2*v2[0])
    ttr = (2*np.real(vr[1]*vv[1].conjugate())+4*r*a*vr2[0]
           +2*a*a*np.real(vrr*vr[0].conjugate())+2*r*MASS2*v2[0]
           +2*a*MASS2*np.real(vr[0]*vv[0].conjugate()))
    rrr = (2*np.real(vrr*vr[0].conjugate())+2*np.real(vr[1]*vv[1].conjugate())/a**2
           -4*r*vt2[0]/a**3-MASS2*(2*np.real(vr[0]*vv[0].conjugate())/a-2*r*v2[0]/a**2))
    return {'tt': tt, 'rr': rr, 'tr': tr, 'pp': pp, 'tt_r': ttr, 'rr_r': rrr}


def potentials(T, t, r, order=96, last=24):
    u0 = 1/math.sqrt(1+r*r)
    x, w = nodes(order)
    ua, wa = u0+(1-u0)*x, (1-u0)*w
    ub, wb = u0*x, u0*w
    sa = stress(T, t, np.sqrt(1-ua*ua)/ua, last)
    sb = stress(T, t, np.sqrt(1-ub*ub)/ub, last)
    ia = sa['tt']/ua
    ib = (sb['rr']+ub**4*sb['tt'])/ub**3
    aj = -16*math.pi*np.sum(ia*wa, axis=-1)
    bj = -8*math.pi*np.sum(ib*wb, axis=-1)
    arrays = {'mass_u': ua, 'mass_weights': wa, 'mass_integrand': ia,
              'lapse_u': ub, 'lapse_weights': wb, 'lapse_integrand': ib}
    return aj, bj, arrays


def metric(T, t, r, order=96, last=24):
    a0 = 1+r*r
    aj, bj, arrays = potentials(T, t, r, order, last)
    a, at, att = aj
    b, bt, btt = bj
    s = stress(T, t, r, last)
    ar = -16*math.pi*r*s['tt'][0]/a0
    arr = -16*math.pi*((1/a0-2*r*r/a0**2)*s['tt'][0]+r*s['tt_r']/a0)
    atr = -16*math.pi*r*s['tt'][1]/a0
    combo = s['rr']+s['tt']/a0**2
    combo_r = s['rr_r']+s['tt_r']/a0**2-4*r*s['tt'][0]/a0**3
    br, btr = 8*math.pi*r*combo[:2]
    brr = 8*math.pi*(combo[0]+r*combo_r)
    ht = [-a-2*a0*b, -at-2*a0*bt, -ar-4*r*b-2*a0*br,
          -att-2*a0*btt, -atr-4*r*bt-2*a0*btr, -arr-4*b-8*r*br-2*a0*brr]
    hr = [-a/a0**2, -at/a0**2, -ar/a0**2+4*r*a/a0**3,
          -att/a0**2, -atr/a0**2+4*r*at/a0**3,
          -arr/a0**2+8*r*ar/a0**3+4*a/a0**3-24*r*r*a/a0**4]
    jets = pack_metric(*[np.diag([0., x, y, 0.]) for x, y in zip(ht, hr)])
    tensor = np.asarray([[s['pp'], 0., 0.], [0., s['tt'][0], s['tr']],
                         [0., s['tr'], s['rr'][0]]], dtype=float)
    arrays.update({'a_time_jets': aj, 'b_time_jets': bj, 'metric_jets': jets,
                   'stress_covariant': tensor, 'a_radial': np.asarray(ar)})
    return jets, tensor, arrays, float(-16*math.pi*r*a0*s['tr'])


def case(config):
    T, t, r = config
    j, tensor, arrays, at_target = metric(T, t, r)
    base = background(r)
    target = 8*math.pi*tensor@np.diag([1/r**2, -1/(1+r*r), 1+r*r])
    value = einstein(linear_action(base, j))
    alternate = einstein(linear_action(base, j, 1e-20))
    step = 1e-5
    finite = einstein((mixed_ricci(base+step*j)-mixed_ricci(base-step*j))/(2*step))
    low = metric(T, t, r, order=64)[0]
    low_mode = metric(T, t, r, last=16)[0]
    missing = j.reshape(-1, 4, 4).copy()
    missing[:, 1, 1] = 0
    wrong = einstein(linear_action(base, missing.ravel()))
    primary_error = None
    if T == 0:
        a0 = 1+r*r
        exact = [-8*D*(1-a0**(1-D)), -4*D*a0**(-D), 8*D,
                 8*D*(1-a0**(1-D))/a0**2]
        got = [arrays['a_time_jets'][0], arrays['b_time_jets'][0], j[5], j[10]]
        primary_error = rel(got, exact)
    row = {'T': T, 't': t, 'r': r,
           'a': float(arrays['a_time_jets'][0]), 'b': float(arrays['b_time_jets'][0]),
           'einstein_error': rel(value, target), 'step_error': rel(value, alternate),
           'finite_difference_error': rel(value, finite), 'radial_refinement': rel(j, low),
           'mode_refinement': rel(j, low_mode),
           'time_constraint_error': rel(arrays['a_time_jets'][1], at_target, max(np.linalg.norm(tensor), 1e-12)),
           'missing_lapse_error': rel(wrong, target), 'primary_error': primary_error}
    arrays.update({'einstein_action': value, 'einstein_target': target})
    return row, arrays


def total_mass(T, t):
    u, uw = nodes(96)
    st = stress(T, t, np.sqrt(1-u*u)/u)
    integrand = st['tt'][0]/u
    val = -16*math.pi*np.dot(uw, integrand)
    coeff, omega = modes(T, 24)
    energy = float(np.dot(omega, coeff**2))
    return {'T': T, 't': t, 'a_infinity': float(val), 'energy': energy, 'error': rel(val, -8*energy)}, {
        'u': u, 'weights': uw, 'integrand': integrand}


def geometry(y):
    c, b = 1/math.sin(ALPHA), 1/math.tan(ALPHA)
    h, s = math.cosh(y), math.sinh(y)
    r = math.sqrt(s*s+b*b*h*h)
    return r, c*c*h*s/r, b/r**2, c*b*h/r


def normal_force(T, y, order=96, primary_exact=False):
    r, er, ep, nr = geometry(y)
    A = 1+r*r
    if primary_exact:
        a = -8*D*(1-A**(1-D))
        ar = 16*D*(1-D)*r*A**(-D)
        arrays = {}
    else:
        aj, bj, arrays = potentials(T, 0., r, order)
        a = aj[0]
        ar = -16*math.pi*r*stress(T, 0., r)['tt'][0]/A
        arrays.update({'a_time_jets': aj, 'b_time_jets': bj})
    terms = nr*np.asarray([er*er*ar/(2*A*A), -er*er*r*a/A**3, r*ep*ep*a/A])
    return float(np.sum(terms)), arrays, terms


def force_case(config):
    T, y = config
    force, arrays, terms = normal_force(T, y)
    low = normal_force(T, y, 64)[0]
    arrays['force_terms'] = terms
    row = {'T': T, 'Y': y, 'f_n': force, 'f_null': force/2,
           'radial_refinement': rel(force, low),
           'primary_error': rel(force, normal_force(T, y, primary_exact=True)[0]) if T == 0 else None}
    return row, arrays


def compact_case(config):
    T, order = config
    x, qw = nodes(order)
    yy, yw = 4*x-2, 4*qw
    u = np.exp(-1/(1-yy*yy/4))
    up = -yy*u/(2*(1-yy*yy/4)**2)
    forces = np.asarray([normal_force(T, y)[0] for y in yy])
    target = float(np.dot(yw, forces*u))
    c, b = 1/math.sin(ALPHA), 1/math.tan(ALPHA)
    def graph(delta):
        q, qp = delta*u, delta*up
        f, fp = np.sqrt(1+q*q), q*qp/np.sqrt(1+q*q)
        xx, zz = f*np.sinh(yy), b*f*np.cosh(yy)+c*q
        xp, zp = fp*np.sinh(yy)+f*np.cosh(yy), b*(fp*np.cosh(yy)+f*np.sinh(yy))+c*qp
        rr = np.hypot(xx, zz)
        rp = (xx*xp+zz*zp)/rr
        hrr = np.asarray([-potentials(T, 0., r)[0][0]/(1+r*r)**2 for r in rr])
        length0 = np.sqrt(1+q*q+qp*qp/(1+q*q))
        summands = .5*yw*hrr*rp*rp/length0
        return float(np.sum(summands)), summands
    differences, arrays = [], {'Y': yy, 'weights': yw, 'probe': u, 'forces': forces}
    for i, step in enumerate((1e-3, 5e-4)):
        lo, sl = graph(-step)
        hi, sh = graph(step)
        fd = (hi-lo)/(2*step)
        differences.append({'step': step, 'L_minus': lo, 'L_plus': hi, 'derivative': fd,
                            'error': rel(fd, target)})
        arrays[f'minus_{i}'], arrays[f'plus_{i}'] = sl, sh
    return {'T': T, 'order': order, 'force_integral': target, 'finite_differences': differences}, arrays


def save(directory, name, row, arrays):
    path = directory/name
    np.savez_compressed(path, **arrays)
    row.update({'file': name, 'sha256': sha(path)})
    return row


def run(directory, workers):
    directory.mkdir(parents=True, exist_ok=False)
    before, start = inputs(), time.monotonic()
    states = (0., 1., 2., 3., 4.)
    rows, forces, compacts, masses = [], [], [], []
    with ProcessPoolExecutor(max_workers=workers, mp_context=multiprocessing.get_context('fork')) as pool:
        configs = [(T, t, r) for T in states for t in (0., .17, .3) for r in (.2, .8, 2., 5.)]
        for row, arrays in pool.map(case, configs):
            name = 'metric-T{T:g}-t{t:g}-r{r:g}.npz'.format(**row)
            rows.append(save(directory, name, row, arrays))
        print(json.dumps({'metric_cases': len(rows), 'seconds': time.monotonic()-start}), flush=True)
        for row, arrays in pool.map(force_case, [(T, y) for T in states for y in YS]):
            forces.append(save(directory, 'force-T{T:g}-Y{Y:g}.npz'.format(**row), row, arrays))
        for row, arrays in pool.map(compact_case, [(T, n) for T in states for n in (64, 96)]):
            compacts.append(save(directory, 'compact-T{T:g}-n{order}.npz'.format(**row), row, arrays))
    for T in states:
        for t in (0., .17, .3):
            row, arrays = total_mass(T, t)
            masses.append(save(directory, f'mass-T{T:g}-t{t:g}.npz', row, arrays))
    refinement = [rel(compacts[2*i]['force_integral'], compacts[2*i+1]['force_integral']) for i in range(5)]
    gates = {'all_Einstein_components': max(r['einstein_error'] for r in rows) < 1e-8,
             'complex_step': max(r['step_error'] for r in rows) < 1e-10,
             'real_metric_step': max(r['finite_difference_error'] for r in rows) < 1e-6,
             'time_constraint': max(r['time_constraint_error'] for r in rows) < 1e-8,
             'radial_refinement': max(r['radial_refinement'] for r in rows) < 1e-8,
             'mode_refinement': max(r['mode_refinement'] for r in rows) < 1e-8,
             'primary_metric': max(r['primary_error'] for r in rows if r['T'] == 0) < 1e-10,
             'total_energy': max(r['error'] for r in masses) < 1e-9,
             'normal_force_refinement': max(r['radial_refinement'] for r in forces) < 1e-9,
             'primary_force': max(r['primary_error'] for r in forces if r['T'] == 0) < 1e-9,
             'direct_shape_force': max(r['finite_differences'][-1]['error'] for r in compacts if r['order'] == 96) < 2e-5,
             'transverse_refinement': max(refinement) < 1e-7,
             'missing_lapse_detected': max(r['missing_lapse_error'] for r in rows) > 1e-3,
             'frozen_inputs': before == inputs()}
    report = {'schema': 'holographic-mixed-metric-v1',
              'scope': 'actual affine-wavepacket first metric and force; no complete QES or entropy',
              'primary_control_label': 'T=0 denotes the exact primary, not a zero-gap source',
              'workers': workers, 'thread_env': {k: os.environ.get(k) for k in ('OPENBLAS_NUM_THREADS',
                'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'BLIS_NUM_THREADS')},
              'inputs': before, 'cases': rows, 'forces': forces, 'compact': compacts, 'masses': masses,
              'transverse_refinement': refinement, 'seconds': time.monotonic()-start,
              'gates': gates, 'all_pass': all(gates.values())}
    (directory/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({'seconds': report['seconds'], 'gates': gates}), flush=True)
    return 0 if report['all_pass'] else 2


def replay(directory):
    path = directory/'replay.json'
    if path.exists():
        raise FileExistsError(path)
    report = json.loads((directory/'report.json').read_text())
    rows = []
    for section in ('cases', 'forces', 'compact', 'masses'):
        for row in report[section]:
            p = directory/row['file']
            with np.load(p) as a:
                errs = []
                if section in ('cases', 'forces'):
                    for pre, coeff, key in (('mass', -16*math.pi, 'a_time_jets'), ('lapse', -8*math.pi, 'b_time_jets')):
                        values = [coeff*math.fsum(float(w)*float(v) for w, v in zip(a[pre+'_weights'], q))
                                  for q in a[pre+'_integrand']]
                        errs.append(rel(values, a[key]))
                    if section == 'forces':
                        errs.append(rel(math.fsum(map(float, a['force_terms'])), row['f_n']))
                elif section == 'masses':
                    value = -16*math.pi*math.fsum(float(w)*float(v) for w, v in zip(a['weights'], a['integrand']))
                    errs.append(rel(value, row['a_infinity']))
                else:
                    value = math.fsum(float(w)*float(f)*float(u) for w, f, u in zip(a['weights'], a['forces'], a['probe']))
                    errs.append(rel(value, row['force_integral']))
                    for i, d in enumerate(row['finite_differences']):
                        errs += [rel(math.fsum(map(float, a[f'minus_{i}'])), d['L_minus']),
                                 rel(math.fsum(map(float, a[f'plus_{i}'])), d['L_plus'])]
                rows.append({'file': row['file'], 'hash_ok': sha(p) == row['sha256'], 'max_error': max(errs)})
    gates = {'array_hashes': all(r['hash_ok'] for r in rows), 'input_hashes': report['inputs'] == inputs(),
             'scalar_replay': max(r['max_error'] for r in rows) < 1e-12}
    out = {'schema': 'holographic-mixed-metric-replay-v1', 'report_sha256': sha(directory/'report.json'),
           'rows': rows, 'gates': gates, 'all_pass': all(gates.values())}
    path.write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps({'gates': gates, 'max_error': max(r['max_error'] for r in rows)}))
    return 0 if out['all_pass'] else 2


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=OUT)
    parser.add_argument('--workers', type=int, default=32)
    parser.add_argument('--replay', action='store_true')
    args = parser.parse_args()
    if not 1 <= args.workers <= 32:
        parser.error('workers must be in [1,32]')
    raise SystemExit(replay(args.out) if args.replay else run(args.out, args.workers))

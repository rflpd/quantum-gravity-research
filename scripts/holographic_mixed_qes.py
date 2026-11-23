#!/usr/bin/env python3
"""Conditional leading mixed QES in fixed areal gauge; not full entropy."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import math
import multiprocessing
import os
from pathlib import Path
import time

import numpy as np
from scipy.interpolate import CubicSpline

from holographic_mixed_metric import normal_force, potentials, geometry, modes, nodes, ALPHA
from holographic_mixed_null_force import mode_horizon

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-mixed-qes-v1'
STATES = (0., 1., 2., 3., 4.)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inputs():
    names = ['scripts/holographic_mixed_qes.py', 'scripts/holographic_mixed_metric.py',
             'scripts/holographic_mixed_null_force.py', 'scripts/holographic_mixed_preparation.py',
             'scripts/holographic_bulk_fock_constraints.py',
             'docs/holographic_mixed_qes_protocol_20261024.md',
             'docs/holographic_mixed_surface_orderG_20261024.md',
             'docs/holographic_mixed_metric_review_20261024.md',
             'data/derived/holographic-mixed-metric-v1/report.json',
             'data/derived/holographic-mixed-null-force-v1/report.json']
    return {name: sha(ROOT/name) for name in names}


def rel(a, b):
    return float(np.linalg.norm(np.asarray(a)-b)/max(np.linalg.norm(a), np.linalg.norm(b), 1e-30))


def profile_node(config):
    T, y = config
    f, _, terms = normal_force(T, y)
    q, qw = nodes(64)
    lam = math.cosh(y)*q/(1-q)
    _, vp = mode_horizon(lam, y, *modes(T, 24))
    s = float(-4*math.pi*np.dot(qw*math.cosh(y)/(1-q)**2, abs(vp)**2))
    return f/2, s, vp, terms


def simpson_weights(x):
    if len(x) % 2 != 1:
        raise ValueError('Simpson grid needs an even number of intervals')
    w = np.ones(len(x))
    w[1:-1:2] = 4
    w[2:-1:2] = 2
    return w*(x[1]-x[0])/3


def green(x, f):
    spline = CubicSpline(x, f)
    z, zw = nodes(8)
    h = np.diff(x)
    xx = x[:-1, None]+h[:, None]*z
    vals = spline(xx)
    li = h*np.sum(zw*np.exp(-h[:, None]*(1-z))*vals, axis=-1)
    ri = h*np.sum(zw*np.exp(-h[:, None]*z)*vals, axis=-1)
    left, right = np.zeros_like(x), np.zeros_like(x)
    for i in range(len(h)):
        left[i+1] = math.exp(-h[i])*left[i]+li[i]
    for i in range(len(h)-1, -1, -1):
        right[i] = math.exp(-h[i])*right[i+1]+ri[i]
    return -(left+right), left-right, left, right


def solution(T, profile, L, h):
    count = round(L/.025)
    stride = round(h/.025)
    pos = profile['Y'][:count+1:stride]
    def extend(key):
        p = profile[key][:count+1:stride]
        return np.concatenate((p[:0:-1], p))
    x = np.concatenate((-pos[:0:-1], pos))
    f, s = extend('metric_null_force'), extend('matter_force')
    F = f+4*s
    u, up, left, right = green(x, F)
    w = simpson_weights(x)
    B_inner = float(np.dot(w, u*u+up*up))
    tail = float(u[0]**2+u[-1]**2)
    B = B_inner+tail
    Fu = float(np.dot(w, F*u))
    C = Fu/4
    area, metric, matter = B/8, float(np.dot(w, f*u)/2), float(2*np.dot(w, s*u))
    d2 = (-u[4:]+16*u[3:-1]-30*u[2:-2]+16*u[1:-3]-u[:-4])/(12*h*h)
    residual = u[2:-2]-d2+2*F[2:-2]
    wrong = green(x, 4*s)[0]
    row = {'T': T, 'L': L, 'h': h, 'C_on': C, 'C_gradient': -B/8,
           'C_functional': area+metric+matter, 'area_piece': area,
           'metric_piece': metric, 'matter_piece': matter, 'B_exterior': tail,
           'u_center': float(u[len(u)//2]), 'wrong_matter_only_center': float(wrong[len(u)//2]),
           'wrong_displacement_change': rel(u, wrong),
           'tail_amplitude': float(u[-1]*math.exp(L)),
           'jacobi_error': float(np.linalg.norm(residual)/max(np.linalg.norm(2*F[2:-2]), 1e-30)),
           'robin_error': max(abs(up[0]-u[0]), abs(up[-1]+u[-1])),
           'functional_error': max(rel(C, -B/8), rel(C, area+metric+matter))}
    arrays = {'Y': x, 'weights': w, 'metric_force': f, 'matter_force': s, 'F': F,
              'u': u, 'up': up, 'left': left, 'right': right,
              'wrong_matter_only_u': wrong}
    return row, arrays


def graph_case(config):
    T, x, u, up, step = config
    w = simpson_weights(x)
    q, qp = step*u, step*up
    c, b = 1/math.sin(ALPHA), 1/math.tan(ALPHA)
    ss, sp = np.sqrt(1+q*q), q*qp/np.sqrt(1+q*q)
    xx, zz = ss*np.sinh(x), b*ss*np.cosh(x)+c*q
    xp = sp*np.sinh(x)+ss*np.cosh(x)
    zp = b*(sp*np.cosh(x)+ss*np.sinh(x))+c*qp
    r = np.hypot(xx, zz)
    rp = (xx*xp+zz*zp)/r
    hrr = np.asarray([-potentials(T, 0., rr)[0][0]/(1+rr*rr)**2 for rr in r])
    L0 = np.sqrt(1+q*q+qp*qp/(1+q*q))
    summands = .5*w*hrr*rp*rp/L0
    return T, step, float(np.sum(summands)), summands


def save(directory, name, row, arrays):
    path = directory/name
    np.savez_compressed(path, **arrays)
    row.update({'file': name, 'sha256': sha(path)})
    return row


def run(directory, workers):
    directory.mkdir(parents=True, exist_ok=False)
    before, start = inputs(), time.monotonic()
    ypos = np.arange(481)*.025
    profiles, prows, rows, solutions = {}, [], [], {}
    with ProcessPoolExecutor(max_workers=workers, mp_context=multiprocessing.get_context('fork')) as pool:
        configs = [(T, y) for T in STATES for y in ypos]
        calculated = list(pool.map(profile_node, configs, chunksize=8))
        for i, T in enumerate(STATES):
            vals = calculated[i*len(ypos):(i+1)*len(ypos)]
            f, s, vp, terms = zip(*vals)
            p = {'Y': ypos, 'metric_null_force': np.asarray(f), 'matter_force': np.asarray(s),
                 'vp_horizon': np.asarray(vp), 'metric_force_terms': np.asarray(terms),
                 'q': nodes(64)[0], 'q_weights': nodes(64)[1]}
            profiles[T] = p
            prows.append(save(directory, f'profile-T{T:g}.npz', {'T': T}, p))
        print(json.dumps({'profile_points': len(configs), 'seconds': time.monotonic()-start}), flush=True)
        for T in STATES:
            for L, h in ((8., .1), (10., .1), (10., .05), (12., .05), (12., .025)):
                row, arrays = solution(T, profiles[T], L, h)
                rows.append(save(directory, f'solution-T{T:g}-L{L:g}-h{h:g}.npz', row, arrays))
                if (L, h) == (12., .025):
                    solutions[T] = arrays
        jobs = [(T, a['Y'], a['u'], a['up'], sign*step) for T, a in solutions.items()
                for step in (1e-3, 5e-4) for sign in (-1, 1)]
        graph_raw = list(pool.map(graph_case, jobs))
    direct = []
    for T, a in solutions.items():
        w, x, u, f = a['weights'], a['Y'], a['u'], a['metric_force']
        L = float(x[-1])
        r, er, _, nr = geometry(L)
        pot = potentials(T, 0., r)[0][0]
        edge = float(2*(-pot/(1+r*r)**2)*er*nr*u[-1])
        target = float(2*np.dot(w, f*u)+edge)
        checks, arrays = [], {}
        for i, step in enumerate((1e-3, 5e-4)):
            lo = next(v for v in graph_raw if v[0] == T and v[1] == -step)
            hi = next(v for v in graph_raw if v[0] == T and v[1] == step)
            deriv = (hi[2]-lo[2])/(2*step)
            checks.append({'step': step, 'L_minus': lo[2], 'L_plus': hi[2],
                           'derivative': deriv, 'error': rel(deriv, target)})
            arrays[f'minus_{i}'], arrays[f'plus_{i}'] = lo[3], hi[3]
        fine = next(v for v in rows if v['T'] == T and v['L'] == 12 and v['h'] == .025)
        C_direct = fine['area_piece']+(checks[-1]['derivative']-edge)/4+fine['matter_piece']
        direct.append(save(directory, f'graph-T{T:g}.npz', {'T': T, 'endpoint_term': edge,
            'target': target, 'steps': checks, 'C_direct': C_direct,
            'C_direct_error': rel(C_direct, fine['C_on'])}, arrays))
    refinements = []
    for T in STATES:
        rr = [r for r in rows if r['T'] == T]
        refinements.append({'T': T, 'mesh_C': rel(rr[3]['C_on'], rr[4]['C_on']),
             'mesh_center': rel(rr[3]['u_center'], rr[4]['u_center']),
             'tail_C': rel(rr[2]['C_on'], rr[3]['C_on']),
             'tail_center': rel(rr[2]['u_center'], rr[3]['u_center']),
             'coarse_tail_C': rel(rr[0]['C_on'], rr[1]['C_on'])})
    old = json.loads((ROOT/'data/derived/holographic-mixed-null-force-v1/report.json').read_text())
    checks = []
    for T in STATES:
        refs = old['primary']['local'] if T == 0 else [r for r in old['cases'] if r['T'] == T
                and (r['nt'], r['na'], r['nq']) == ((48, 64, 64) if T == 1 else (32, 48, 64))]
        for r in refs:
            target = r['force'] if T == 0 else r['canonical_force']
            checks.append({'T': T, 'Y': r['Y'], 'error': rel(profiles[T]['matter_force'][round(r['Y']/.025)], target)})
    finest = [r for r in rows if r['L'] == 12 and r['h'] == .025]
    gates = {'actual_matter_source_crosscheck': max(r['error'] for r in checks) < 2e-8,
             'mesh_refinement': max(max(r['mesh_C'], r['mesh_center']) for r in refinements) < 2e-5,
             'source_exhaustion': max(max(r['tail_C'], r['tail_center']) for r in refinements) < 2e-5,
             'jacobi_equation': max(r['jacobi_error'] for r in finest) < 2e-5,
             'matched_robin': max(r['robin_error'] for r in finest) < 1e-12,
             'stationary_functional': max(r['functional_error'] for r in finest) < 2e-5,
             'direct_metric_graph': max(r['steps'][-1]['error'] for r in direct) < 2e-5,
             'direct_stationary_coefficient': max(r['C_direct_error'] for r in direct) < 2e-5,
             'matter_only_rejected': max(r['wrong_displacement_change'] for r in finest) > 1e-3,
             'frozen_inputs': before == inputs()}
    report = {'schema': 'holographic-mixed-qes-v1',
         'scope': 'conditional coefficient of epsilon² G for shape difference from fixed X0 in areal gauge; NOT full entropy',
         'primary_label': 'T0 is exact primary control, not zero preparation gap', 'workers': workers,
         'thread_env': {k: os.environ.get(k) for k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS',
           'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'BLIS_NUM_THREADS')},
         'inputs': before, 'profiles': prows, 'solutions': rows, 'direct': direct,
         'refinements': refinements, 'source_crosschecks': checks,
         'seconds': time.monotonic()-start, 'gates': gates, 'all_pass': all(gates.values())}
    (directory/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({'seconds': report['seconds'], 'gates': gates}), flush=True)
    return 0 if report['all_pass'] else 2


def replay(directory):
    path = directory/'replay.json'
    if path.exists():
        raise FileExistsError(path)
    r = json.loads((directory/'report.json').read_text())
    records = []
    for section in ('profiles', 'solutions', 'direct'):
        for row in r[section]:
            p = directory/row['file']
            errors = []
            with np.load(p) as a:
                if section == 'profiles':
                    for i, y in enumerate(a['Y']):
                        val = -4*math.pi*math.cosh(float(y))*math.fsum(float(w)*abs(complex(vp))**2/(1-float(q))**2
                            for q, w, vp in zip(a['q'], a['q_weights'], a['vp_horizon'][i]))
                        errors.append(rel(val, a['matter_force'][i]))
                        errors.append(rel(math.fsum(map(float, a['metric_force_terms'][i]))/2, a['metric_null_force'][i]))
                elif section == 'solutions':
                    fu = math.fsum(float(w)*float(f)*float(u) for w, f, u in zip(a['weights'], a['F'], a['u']))
                    b = math.fsum(float(w)*(float(u)**2+float(up)**2) for w, u, up in zip(a['weights'], a['u'], a['up']))
                    b += float(a['u'][0])**2+float(a['u'][-1])**2
                    errors.extend((rel(fu/4, row['C_on']), rel(-b/8, row['C_gradient'])))
                else:
                    for i, d in enumerate(row['steps']):
                        errors += [rel(math.fsum(map(float, a[f'minus_{i}'])), d['L_minus']),
                                   rel(math.fsum(map(float, a[f'plus_{i}'])), d['L_plus'])]
            records.append({'file': row['file'], 'hash_ok': sha(p) == row['sha256'], 'max_error': max(errors)})
    gates = {'array_hashes': all(v['hash_ok'] for v in records), 'input_hashes': inputs() == r['inputs'],
             'scalar_sums': max(v['max_error'] for v in records) < 1e-12}
    out = {'schema': 'holographic-mixed-qes-replay-v1', 'report_sha256': sha(directory/'report.json'),
           'records': records, 'gates': gates, 'all_pass': all(gates.values())}
    path.write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps({'gates': gates, 'max_error': max(v['max_error'] for v in records)}))
    return 0 if out['all_pass'] else 2


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=OUT)
    parser.add_argument('--workers', type=int, default=32)
    parser.add_argument('--replay', action='store_true')
    args = parser.parse_args()
    if not 1 <= args.workers <= 32:
        parser.error('workers must be in[1,32]')
    raise SystemExit(replay(args.out) if args.replay else run(args.out, args.workers))

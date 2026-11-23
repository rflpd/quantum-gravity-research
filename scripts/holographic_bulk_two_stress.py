#!/usr/bin/env python3
"""Separated Euclidean two-stress response; no physical graviton contraction."""
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import argparse
import hashlib
import time

import mpmath as mp
import numpy as np

from holographic_json_records import write, show

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-bulk-two-stress-v1'
MASS2, DELTA = -.75, 1.5
PAIRS = (((0., .7, .2), (.1, 1.1, 1.3)),
         ((0., .35, 1.1), (-.15, 1.4, -.4)))
SETTINGS = ((24, 64), (32, 64), (48, 64), (48, 96))
COMPONENTS = ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2))
INPUTS = ('scripts/holographic_bulk_two_stress.py',
          'scripts/holographic_json_records.py',
          'docs/holographic_bulk_two_stress_argument_20261024.md',
          'docs/holographic_bulk_two_stress_protocol_20261024.md',
          'docs/holographic_bulk_constraint_operator_review_20261004.md',
          'docs/holographic_bulk_physical_status_audit_20261024.md')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def stress_matrices(point):
    r = point[1]
    g = np.diag([1+r*r, 1/(1+r*r), r*r])
    gi = np.linalg.inv(g)
    result = []
    for a, b in COMPONENTS:
        k = np.zeros((4, 4))
        k[0, 0] = -g[a, b]*MASS2/2
        k[1:, 1:] = -g[a, b]*gi/2
        k[a+1, b+1] += .5
        k[b+1, a+1] += .5
        result.append(k)
    return np.array(result)


def boundary_jets(point, times, angles):
    t, r, phi = point
    gap, theta = t-np.asarray(times), phi-np.asarray(angles)
    root = np.sqrt(1+r*r)
    base = 2*(root*np.cosh(gap)-r*np.cos(theta))
    value = base**(-DELTA)/np.sqrt(2*np.pi)
    grad = np.stack((2*root*np.sinh(gap),
                     2*r/root*np.cosh(gap)-2*np.cos(theta),
                     2*r*np.sin(theta)), axis=-1)
    return np.concatenate((value[..., None],
                           -DELTA*value[..., None]*grad/base[..., None]), axis=-1)


def boundary_scalar_mp(point, source):
    t, r, p = point
    tb, pb = source
    return (2*(mp.sqrt(1+r*r)*mp.cosh(t-tb)-r*mp.cos(p-pb)))**(-mp.mpf('1.5'))/mp.sqrt(2*mp.pi)


def bulk_scalar_mp(*args):
    t, r, p, u, s, q = args
    z = mp.sqrt(1+r*r)*mp.sqrt(1+s*s)*mp.cosh(t-u)-r*s*mp.cos(p-q)
    distance = mp.acosh(z)
    return mp.exp(-distance/2)/(4*mp.pi*mp.sinh(distance))


def bulk_covariance(pair):
    args = tuple(mp.mpf(str(x)) for point in pair for x in point)
    w = np.zeros((4, 4))
    for i, j in product(range(4), repeat=2):
        order = [0]*6
        if i:
            order[i-1] += 1
        if j:
            order[j+2] += 1
        w[i, j] = float(mp.diff(bulk_scalar_mp, args, tuple(order)))
    kg = []
    for shift in (0, 3):
        def derivative(axis, degree):
            order = [0]*6
            order[shift+axis] = degree
            return mp.diff(bulk_scalar_mp, args, tuple(order))
        r = args[shift+1]
        a = 1+r*r
        c = bulk_scalar_mp(*args)
        residual = (derivative(0, 2)/a+a*derivative(1, 2)
                    +(1/r+3*r)*derivative(1, 1)+derivative(2, 2)/(r*r)
                    +mp.mpf('.75')*c)
        kg.append(float(abs(residual)/max(1, abs(c))))
    return w, kg


def matchings(labels):
    if not labels:
        yield ()
        return
    first, *rest = labels
    for i, second in enumerate(rest):
        for tail in matchings(rest[:i]+rest[i+1:]):
            yield ((first, second),)+tail


def classify(matching):
    edges = [tuple(sorted((i//2, j//2))) for i, j in matching]
    if any(a == b for a, b in edges):
        return 'self'
    types = set(edges)
    if types == {(0, 1), (2, 3)}:
        return 'normalization'
    if len(types) == 2:
        return 'mean'
    return 'line' if (0, 1) in types else 'cross'


def contraction_blocks(kx, ky, ub, uc, vb, vc, w, dbc):
    xxbb = np.einsum('i,aij,j->a', ub, kx, ub)
    xxcc = np.einsum('i,aij,j->a', uc, kx, uc)
    yybb = np.einsum('i,aij,j->a', vb, ky, vb)
    yycc = np.einsum('i,aij,j->a', vc, ky, vc)
    mean = 2*(np.outer(xxbb, yycc)+np.outer(xxcc, yybb))
    cross = 8*np.outer(np.einsum('i,aij,j->a', ub, kx, uc),
                       np.einsum('i,aij,j->a', vb, ky, vc))
    line = 8*dbc*(np.einsum('i,aij,jk,bkl,l->ab', ub, kx, w, ky, vc)
                  +np.einsum('i,aij,jk,bkl,l->ab', uc, kx, w, ky, vb))
    return np.array([mean, cross, line])


def pointwise_check(pair, w):
    sources = ((-1.2, .3), (1.6, 2.1))
    jets = [boundary_jets(point, *np.array(sources).T) for point in pair]
    (ub, uc), (vb, vc) = jets
    dbc = (2*(np.cosh(2.8)-np.cos(1.8)))**(-DELTA)
    kx, ky = map(stress_matrices, pair)
    expected = contraction_blocks(kx, ky, ub, uc, vb, vc, w, dbc)
    buckets = {key: [] for key in ('self', 'normalization', 'mean', 'cross', 'line')}
    for matching in matchings(list(range(8))):
        buckets[classify(matching)].append(matching)
    tensors = np.zeros((3, 4, 4, 4, 4))
    for indices in product(range(4), repeat=4):
        covariance = np.zeros((8, 8))
        for i, j in product(range(8), repeat=2):
            a, b = i//2, j//2
            if a == b:
                continue
            if a > b:
                continue
            if a == 0 and b == 1:
                value = w[indices[i], indices[j]]
            elif a in (0, 1) and b in (2, 3):
                value = jets[a][b-2, indices[i]]
            else:
                value = dbc
            covariance[i, j] = covariance[j, i] = value
        for block, key in enumerate(('mean', 'cross', 'line')):
            values = [np.prod([covariance[i, j] for i, j in m])
                      for m in buckets[key]]
            tensors[(block,)+indices] = sum(values)/2
    observed = np.einsum('aij,bkl,tijkl->tab', kx, ky, tensors)
    jet_errors = []
    for point, values in zip(pair, jets):
        coords = tuple(mp.mpf(str(z)) for z in point)
        for source, row in zip(sources, values):
            source_mp = tuple(mp.mpf(str(z)) for z in source)
            fn = lambda *x: boundary_scalar_mp(x, source_mp)
            exact = [float(fn(*coords))]
            for axis in range(3):
                order = [0]*3
                order[axis] = 1
                exact.append(float(mp.diff(fn, coords, tuple(order))))
            jet_errors.append(float(np.linalg.norm(row-exact)/np.linalg.norm(exact)))
    return dict(counts={k: len(v) for k, v in buckets.items()},
                formula_blocks=expected.tolist(), wick_blocks=observed.tolist(),
                combined_relative_difference=float(np.linalg.norm(observed-expected)/np.linalg.norm(expected)),
                boundary_jet_max_relative_difference=max(jet_errors))


def source_grid(order, angles):
    x, weights = np.polynomial.legendre.leggauss(order)
    s = x+1
    profile = np.exp(-s-1/s-1/(2-s))
    times = np.repeat(s+.5, angles)
    phi = np.tile(2*np.pi*np.arange(angles)/angles, order)
    measure = np.repeat(weights*profile/angles, angles)
    return times, phi, measure


def source_case(job):
    pair_index, time_order, angles, w = job
    start = time.monotonic()
    pair = PAIRS[pair_index]
    kx, ky = map(stress_matrices, pair)
    t, phi, weights = source_grid(time_order, angles)
    um, vm = (boundary_jets(p, -t, phi) for p in pair)
    up, vp = (boundary_jets(p, t, phi) for p in pair)
    def mean(k, u):
        return -np.sqrt(2)*np.einsum('ni,aij,nj,n->a', u, k, u, weights)
    m = np.outer(mean(kx, um), mean(ky, vp))+np.outer(mean(kx, up), mean(ky, vm))
    cm = -np.sqrt(2)*um.T@(weights[:, None]*vm)
    cp = -np.sqrt(2)*up.T@(weights[:, None]*vp)
    def trace(first, second):
        return np.einsum('aij,jk,bkl,il->ab', kx, first, ky, second)
    cross = 2*(trace(cm, cp)+trace(cp, cm))
    c11 = np.zeros((4, 4))
    for start_index in range(0, len(t), 128):
        sl = slice(start_index, start_index+128)
        gbc = (2*(np.cosh(t[sl, None]+t[None, :])
                   -np.cos(phi[sl, None]-phi[None, :])))**(-DELTA)
        weighted = weights[sl, None]*gbc*weights[None, :]
        c11 += 2*(um[sl].T@weighted@vp+up.T@weighted.T@vm[sl])
    line = 2*(trace(w, c11)+trace(c11, w))
    blocks = np.array([m, cross, line])
    return dict(pair=pair_index, time_order=time_order, angles=angles,
                components=COMPONENTS, blocks=blocks.tolist(),
                block_norms=[float(np.linalg.norm(b)) for b in blocks],
                total_norm=float(np.linalg.norm(blocks.sum(axis=0))),
                omitted_connected_norm=float(np.linalg.norm(cross+line)),
                c11=c11.tolist(), source_mass_per_cap=float(weights.sum()),
                seconds=time.monotonic()-start)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--workers', type=int, default=8)
    args = parser.parse_args()
    if not 1 <= args.workers <= 8:
        raise ValueError('Require 1 to 8 workers')
    if OUT.exists():
        raise FileExistsError('Exclusive experiment output already exists: '+str(OUT))
    OUT.mkdir(parents=True)
    inputs = {p: sha(ROOT/p) for p in INPUTS}
    mp.mp.dps = 50
    start = time.monotonic()
    covariances, point_checks, kg = [], [], []
    for pair in PAIRS:
        w, residual = bulk_covariance(pair)
        covariances.append(w)
        kg.extend(residual)
        point_checks.append(pointwise_check(pair, w))
    write(OUT/'point-checks.json', dict(inputs=inputs, pairs=PAIRS,
          covariances=[w.tolist() for w in covariances],
          kg_residuals=kg, checks=point_checks))
    jobs = [(p, t, a, covariances[p]) for p in range(2) for t, a in SETTINGS]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        cases = list(pool.map(source_case, jobs))
    write(OUT/'cases.json', cases)
    refinements = []
    for p in range(2):
        rows = [x for x in cases if x['pair'] == p]
        arrays = [np.array(x['blocks']) for x in rows]
        norm = np.linalg.norm(arrays[2])
        refinements.append(dict(pair=p,
            coarse24_to_48=float(np.linalg.norm(arrays[0]-arrays[2])/norm),
            time32_to_48=float(np.linalg.norm(arrays[1]-arrays[2])/norm),
            angle64_to_96=float(np.linalg.norm(arrays[2]-arrays[3])/np.linalg.norm(arrays[3])),
            fine_block_norms=rows[3]['block_norms'],
            mean_only_difference_norm=rows[3]['omitted_connected_norm'],
            full_tensor_norm=rows[3]['total_norm']))
    gates = dict(
        exact_matching_counts=all(x['counts'] == dict(self=45, normalization=4, mean=8, cross=16, line=32) for x in point_checks),
        independent_wick_contraction=max(x['combined_relative_difference'] for x in point_checks) < 1e-12,
        canonical_boundary_jets=max(x['boundary_jet_max_relative_difference'] for x in point_checks) < 1e-12,
        separated_bulk_kg=max(kg) < 1e-35,
        source_time_refinement=max(x['time32_to_48'] for x in refinements) < 1e-6,
        source_angle_refinement=max(x['angle64_to_96'] for x in refinements) < 1e-8,
        finite_components=all(np.isfinite(np.array(x['blocks'])).all() for x in cases),
        inputs_unchanged=all(sha(ROOT/p) == h for p, h in inputs.items()))
    report = dict(inputs=inputs, workers=args.workers, pairs=PAIRS,
        settings=SETTINGS, refinements=refinements, gates=gates,
        all_pass=all(gates.values()), seconds=time.monotonic()-start,
        artifacts={p.name: sha(p) for p in sorted(OUT.glob('*.json'))},
        scope='Separated Euclidean cross-cap matter integrand; fixed original source; no graviton contraction',
        physical_gravitational_covariance_identified=False,
        coincidence_and_boundary_renormalization_complete=False,
        original_modular_surface_reproduced=False,
        independent_full_bulk_entropy_complete=False,
        new_physics_established=False)
    write(OUT/'report.json', report)
    show(report)
    return 0 if report['all_pass'] else 1


if __name__ == '__main__':
    raise SystemExit(main())

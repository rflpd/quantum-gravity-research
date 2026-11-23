#!/usr/bin/env python3
"""Bounded source-centered outer radial face at one fixed cap observation."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import os
from pathlib import Path

# Enforce one numerical-library thread per worker, including spawned workers.
for _name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
              'NUMEXPR_NUM_THREADS'):
    os.environ[_name] = '1'

import numpy as np

import holographic_bulk_compact_collapse as collapse
from holographic_report_replay import verify

pair, join, ward, kernel = collapse.pair, collapse.join, collapse.ward, collapse.kernel
OUT = join.ROOT/'data/derived/holographic-bulk-compact-radial-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_compact_radial_protocol_20261004.md'
RADII = (8., 16., 32., 64.)
COARSE = ((24, 32), (32, 32), (48, 64), (64, 96), (96, 128))
FINE = ((128, 192), (192, 192), (128, 256), (192, 256))
INPUTS = (
    'scripts/holographic_bulk_compact_pair.py',
    'scripts/holographic_bulk_compact_polar.py',
    'scripts/holographic_bulk_compact_collapse.py',
    'scripts/holographic_report_replay.py',
    'scripts/holographic_bulk_fold.py', 'scripts/holographic_bulk_global.py',
    'scripts/holographic_bulk_join.py', 'scripts/holographic_bulk_ward.py',
    'docs/holographic_bulk_compact_pair_results_20261004.md',
    'docs/holographic_bulk_compact_pair_review_20261004.md',
    'docs/holographic_bulk_compact_collapse_protocol_20261004.md',
    'data/derived/holographic-bulk-compact-pair-v3/report.json',
    'data/derived/holographic-bulk-compact-collapse-v2/report.json',
    'data/derived/holographic-bulk-compact-polar-v1/report.json',
)


def angular_bounds(radius, s, b):
    if not np.isfinite(radius) or radius <= 2.3/.7:
        raise ValueError('Require finite radius>2.3/.7')
    alpha, beta = np.arcsin(1/radius), np.arcsin(b/(s*radius))
    return alpha+beta, np.pi+alpha-beta


def radial_map(radius, s, b, theta):
    """Return (T,R,Y), (t,z,x), sigma and absolute (s,theta)->(T,Y) Jacobian."""
    s, b, theta = np.broadcast_arrays(s, b, theta)
    a, bb, c = radius**2*np.sin(theta)**2, b*np.cos(theta)+s, b*b-s*s
    root = np.sqrt(bb*bb+a*c)
    sigma = np.empty_like(root)
    positive = bb >= 0
    sigma[positive] = (bb[positive]+root[positive])/a[positive]
    sigma[~positive] = c[~positive]/(root[~positive]-bb[~positive])
    t, z, x = s-sigma, sigma*np.sin(theta), b+sigma*np.cos(theta)
    points = np.stack((np.arctanh(t/x), np.full_like(t, radius), np.log(radius*z)), axis=-1)
    jacobian = sigma**2/(z*(b*x-s*t))
    return points, (t, z, x), sigma, jacobian


def per_source_gradient(s, sigma, b, z, x):
    """Ordinary (t,z,x) gradient before multiplication by the spatial bump."""
    j = pair.bump_jet(s, 1., .3)
    value = j[..., 2]/sigma**3-3*j[..., 1]/sigma**4+3*j[..., 0]/sigma**5
    lt = j[..., 3]/sigma**3-3*j[..., 2]/sigma**4+3*j[..., 1]/sigma**5
    lr = j[..., 3]/sigma**3-6*j[..., 2]/sigma**4+15*j[..., 1]/sigma**5-15*j[..., 0]/sigma**6
    return -np.pi/8*np.stack((z**3*lt, 3*z**2*value+z**4*lr/sigma,
                              z**3*lr*(x-b)/sigma), axis=-1)


def radial_batches(radius, order, angular_order, batch_size=4096):
    angular_bounds(radius, 1., 2.)
    if order < 2 or angular_order < 2 or batch_size < 1:
        raise ValueError('Require orders>=2 and batch_size>=1')
    s, ws = ward.legendre(order, (.7, 1.3))
    b, wb = ward.legendre(order, (1.7, 2.3))
    v, wv = ward.legendre(angular_order, (0., 1.))
    wb = wb*pair.bump_jet(b, 2., .3)[..., 0]
    for start in range(0, order*order*angular_order, batch_size):
        index = np.arange(start, min(start+batch_size, order*order*angular_order))
        i, j, k = index//(order*angular_order), (index//angular_order)%order, index%angular_order
        ss, bb = s[i], b[j]
        lo, hi = angular_bounds(radius, ss, bb)
        theta = lo+(hi-lo)*v[k]
        points, (_, z, x), sigma, jacobian = radial_map(radius, ss, bb, theta)
        weights = ws[i]*wb[j]*wv[k]*(hi-lo)*radius*jacobian
        yield points, weights, ss, sigma, bb, z, x


def radial(radius=32., order=32, angular_order=32):
    result = np.zeros(6, complex)
    for p, weights, s, sigma, b, z, x in radial_batches(radius, order, angular_order):
        gradient_plane = per_source_gradient(s, sigma, b, z, x)
        jacobian = pair.plane_coordinates(p.T)[1]
        gradient = np.einsum('...ai,...a->...i', jacobian, gradient_plane)
        inverse = 1/ward.metric(p[:, 1])
        tensor = pair.fold.face_tensor(gradient, 1)*ward.outer(inverse, inverse)
        tau, rx, yx = pair.CAP_POINTS[0]
        geometry = join.invariant_geometry(tuple(p.T), 0, (-1j*tau, rx, yx), euclidean_cap=True)
        invariant = geometry[0]
        coefficients = kernel.raw_coefficients(invariant, *kernel.closed_derivatives((1+invariant)/2))
        for n, leg in enumerate(join.LEGS):
            raw = kernel.raw_tensor(coefficients, geometry, leg)
            result[n] += np.dot(weights, np.sum(raw*tensor, axis=(-2, -1)))
    return dict(radius=float(radius), order=int(order), angular_order=int(angular_order),
                outer=pair.pack(result))


def run_task(task):
    return radial(*task)


def receipts(paths):
    return {p: join.sha(join.ROOT/p) for p in paths}


def difference(a, b):
    a, b = pair.unpack(a), pair.unpack(b)
    return float(np.linalg.norm(a-b)/max(np.linalg.norm(b), 1e-14))


def make_report(workers=4):
    paths = INPUTS+(PROTOCOL, 'scripts/holographic_bulk_compact_radial.py',
                   'tests/test_holographic_bulk_compact_radial.py')
    provenance = receipts(paths)
    tasks = [(32., n, a) for n, a in COARSE]
    tasks += [(r, n, a) for r in RADII for n, a in FINE]
    rows = []
    with ProcessPoolExecutor(max_workers=min(workers, len(tasks))) as pool:
        for row in pool.map(run_task, tasks):
            rows.append(row)
            print(f'r{row["radius"]:g} source{row["order"]} angular{row["angular_order"]} '
                  f'tt={row["outer"][0]}', flush=True)
    lookup = {(row['radius'], row['order'], row['angular_order']): row for row in rows}
    refinements = {}
    for r in RADII:
        comparisons = {}
        edges = [('source_at_angular192', (128, 192), (192, 192)),
                 ('source_at_angular256', (128, 256), (192, 256)),
                 ('angular_at_source128', (128, 192), (128, 256)),
                 ('angular_at_source192', (192, 192), (192, 256))]
        for name, a, b in edges:
            aa, bb = lookup[(r, *a)]['outer'], lookup[(r, *b)]['outer']
            components = np.abs(pair.unpack(aa)-pair.unpack(bb))/np.maximum(np.abs(pair.unpack(bb)), 1e-12)
            comparisons[name] = dict(relative_error=difference(aa, bb),
                                     component_relative_errors=components.tolist())
        refinements[f'r{r:g}'] = comparisons
    target64 = -collapse.boundary_hessian(pair.CAP_POINTS[0], 64)
    target = pair.pack(-collapse.boundary_hessian(pair.CAP_POINTS[0], 96))
    target_refinement = difference(pair.pack(target64), target)
    final = [lookup[(r, 192, 256)] for r in RADII]
    for row in rows:
        row['relative_cutoff_difference'] = difference(row['outer'], target)
    coarse = [dict(order=row['order'], angular_order=row['angular_order'],
                   relative_error=difference(row['outer'], final[2]['outer'])) for row in rows[:len(COARSE)]]
    old = json.loads(collapse.OUT.read_text())
    ordinary = []
    for row in old['quadrature']:
        if row['kind'] == 'radial' and row['radius'] in RADII:
            ordinary.append(dict(prior_row=row, relative_error=difference(
                row['outer'], lookup[(row['radius'], 192, 256)]['outer'])))
    tails = {f'r{int(a["radius"])}_to_r{int(b["radius"])}':
             dict(relative_error=difference(a['outer'], b['outer'])) for a, b in zip(final, final[1:])}
    gates = dict(independent_refinements=all(c['relative_error'] < 1e-4
                    for rr in refinements.values() for c in rr.values()),
                 all_tensor_components=all(max(c['component_relative_errors']) < 1e-4
                    for rr in refinements.values() for c in rr.values()),
                 unfitted_target_refinement=target_refinement < 1e-10,
                 nonzero_radial=all(bool(np.linalg.norm(pair.unpack(row['outer'])) > 1e-5) for row in final),
                 coarse_failure_retained=any(row['relative_error'] >= 1e-4 for row in coarse),
                 prior_failure_retained=bool(old['refinements']['radial_face'] >= 1e-4))
    if receipts(paths) != provenance:
        raise RuntimeError('Frozen inputs changed during computation')
    return dict(schema='holographic-bulk-compact-radial-v1', observation=list(pair.CAP_POINTS[0]),
                quadrature=rows, refinements=refinements, target=target, target_order=96,
                target_refinement=target_refinement, finite_cutoff_changes=tails,
                coarse_comparisons=coarse, prior_ordinary_comparisons=ordinary,
                prior_radial_face_refinement=old['refinements']['radial_face'],
                gates=gates, all_gates_pass=all(gates.values()), provenance=provenance,
                scope=dict(radial_face_only=True, finite_outer_radii=True,
                           exact_advanced_external_probe=True, complete_wightman_tt=True,
                           cap_integrated=False, cap_width_removed=False, full_compact_collapse=False,
                           full_modular_integral=False, entropy=False, unification=False,
                           selected_diagram=False, full_order_G=False, new_physics=False))


def serialize_checked(result):
    payload = json.dumps(result, indent=2, sort_keys=True, allow_nan=False)+'\n'
    verify(result, json.loads(payload))
    return payload


def artifact_path(value):
    path = Path(value).resolve()
    if path.parent != OUT.parent.resolve() or path.suffix != '.json':
        raise ValueError('Artifacts must be JSON files directly inside the radial-v1 directory')
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--radius', type=float, default=32.)
    parser.add_argument('--order', type=int, default=32)
    parser.add_argument('--angular-order', type=int, default=32)
    parser.add_argument('--workers', type=int, default=4)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--dry-run', type=artifact_path)
    mode.add_argument('--verify', type=artifact_path)
    mode.add_argument('--freeze', type=artifact_path, help='Replay dry-run, then exclusively write report.json')
    args = parser.parse_args()
    if not 1 <= args.workers <= 12 or args.order < 2 or args.angular_order < 2:
        parser.error('Require orders>=2 and workers in [1,12]')
    if args.dry_run or args.verify or args.freeze:
        result = make_report(args.workers)
        payload = serialize_checked(result)
        print('Native JSON serialization and strict roundtrip passed', flush=True)
        reference = args.verify or args.freeze
        if reference:
            verify(json.loads(reference.read_text()), result)
            print(f'Full fresh-computation replay passed: {reference}', flush=True)
        destination = OUT if args.freeze else args.dry_run
        if destination:
            destination.parent.mkdir(parents=True, exist_ok=True)
            with destination.open('x') as handle:
                handle.write(payload)
            print(destination, flush=True)
        print(json.dumps(result['gates'], indent=2))
        if not result['all_gates_pass']:
            raise SystemExit('Radial qualification failed; experiment retained')
    else:
        print(serialize_checked(radial(args.radius, args.order, args.angular_order)), end='')


if __name__ == '__main__':
    main()

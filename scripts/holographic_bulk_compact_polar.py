#!/usr/bin/env python3
"""Exact source-centered polar coordinates for the compact initial-time face."""

import argparse
import json
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import holographic_bulk_compact_collapse as collapse

pair, join, ward, kernel = collapse.pair, collapse.join, collapse.ward, collapse.kernel
OUT = join.ROOT/'data/derived/holographic-bulk-compact-polar-v1/report.json'


def polar_nodes(radius, order, angular_order):
    if radius <= 2.3/.7:
        raise ValueError('This full-source polar rule requires radius>2.3/.7')
    s, ws = ward.legendre(order, (.7, 1.3))
    b, wb = ward.legendre(order, (1.7, 2.3))
    v, wv = ward.legendre(angular_order, (0., 1.))
    ss, bb, vv = np.meshgrid(s, b, v, indexing='ij')
    angle0 = np.arcsin(1/radius)
    opening = np.arcsin(bb/(ss*radius))
    lo, hi = angle0+opening, np.pi+angle0-opening
    theta = lo+(hi-lo)*vv
    z, x = ss*np.sin(theta), bb+ss*np.cos(theta)
    r, y = np.sqrt(x*x+z*z)/z, .5*np.log(x*x+z*z)
    weights = ws[:, None, None]*wb[None, :, None]*wv[None, None, :]*(hi-lo)
    weights *= pair.bump_jet(bb, 2., .3)[..., 0]
    # r dr dY = x/z^3 dx dz; dx dz = s ds dtheta for each source b.
    weights *= -x*ss/z**3
    return (np.stack((np.zeros(r.size), r.ravel(), y.ravel()), axis=-1), weights.ravel(),
            ss.ravel(), bb.ravel(), z.ravel(), x.ravel())


def per_source_gradient(sigma, b, z, x):
    j = pair.bump_jet(sigma, 1., .3)
    value = j[..., 2]/sigma**3-3*j[..., 1]/sigma**4+3*j[..., 0]/sigma**5
    lt = j[..., 3]/sigma**3-3*j[..., 2]/sigma**4+3*j[..., 1]/sigma**5
    lr = j[..., 3]/sigma**3-6*j[..., 2]/sigma**4+15*j[..., 1]/sigma**5-15*j[..., 0]/sigma**6
    return -np.pi/8*np.stack((z**3*lt, 3*z**2*value+z**4*lr/sigma,
                              z**3*lr*(x-b)/sigma), axis=-1)


def initial(radius=32., order=32, angular_order=32):
    points, weights, s, b, z, x = polar_nodes(radius, order, angular_order)
    result = np.zeros(6, complex)
    for start in range(0, len(points), 1024):
        end = start+1024
        p, sigma, bb, zz, xx = points[start:end], s[start:end], b[start:end], z[start:end], x[start:end]
        gradient_plane = per_source_gradient(sigma, bb, zz, xx)
        jacobian = pair.plane_coordinates(p.T)[1]
        gradient = np.einsum('...ai,...a->...i', jacobian, gradient_plane)
        tensor = pair.fold.face_tensor(gradient, 0)*ward.outer(1/ward.metric(p[:, 1]), 1/ward.metric(p[:, 1]))
        tau, rx, yx = pair.CAP_POINTS[0]
        geometry = join.invariant_geometry(tuple(p.T), 0, (-1j*tau, rx, yx), euclidean_cap=True)
        invariant = geometry[0]
        coefficients = kernel.raw_coefficients(invariant, *kernel.closed_derivatives((1+invariant)/2))
        for n, leg in enumerate(join.LEGS):
            raw = kernel.raw_tensor(coefficients, geometry, leg)
            result[n] += np.dot(weights[start:end], np.sum(raw*tensor, axis=(-2, -1)))
    return dict(radius=radius, order=order, angular_order=angular_order, initial_outward=pair.pack(result))


def run_task(task):
    return initial(*task)


def make_report(workers):
    tasks = [(32, n, a) for n, a in ((24, 24), (32, 32), (48, 32), (64, 32),
                                   (96, 32), (128, 32), (96, 48), (128, 48), (192, 48))]
    tasks += [(r, 128, 48) for r in (8, 16, 64)]
    rows = []
    with ProcessPoolExecutor(max_workers=min(workers, len(tasks))) as pool:
        for row in pool.map(run_task, tasks):
            rows.append(row)
            print(f'r{row["radius"]} source{row["order"]} angular{row["angular_order"]} '
                  f'tt={row["initial_outward"][0]}', flush=True)
    delta = lambda a, b: float(np.linalg.norm(pair.unpack(a['initial_outward'])-pair.unpack(b['initial_outward']))
                                /np.linalg.norm(pair.unpack(b['initial_outward'])))
    refinements = dict(source=delta(rows[7], rows[8]), angular=delta(rows[5], rows[7]),
                       previous_source=delta(rows[4], rows[5]))
    failed = json.loads(collapse.OUT.read_text())
    rectangular = [r for r in failed['quadrature'] if r['kind'] == 'initial' and r['radius'] == 32]
    comparisons = [dict(order=r['order'], source_order=r['source_order'],
                        relative_difference_from_polar=delta(r, rows[8])) for r in rectangular]
    tails = dict(r8_to16=delta(rows[9], rows[10]), r16_to32=delta(rows[10], rows[7]),
                 r32_to64=delta(rows[7], rows[11]))
    gates = dict(independent_refinements=all(v < 1e-4 for v in refinements.values()),
                 coarse_failures_retained=delta(rows[0], rows[8]) > .01,
                 nonzero_initial=bool(np.linalg.norm(pair.unpack(rows[8]['initial_outward'])) > 1e-5),
                 failed_rectangular_disagreement_retained=all(r['relative_difference_from_polar'] > .01
                                                              for r in comparisons))
    paths = ['scripts/holographic_bulk_compact_polar.py', 'tests/test_holographic_bulk_compact_polar.py',
             'docs/holographic_bulk_compact_polar_protocol_20261004.md',
             'scripts/holographic_bulk_compact_pair.py', 'scripts/holographic_bulk_compact_collapse.py',
             'scripts/holographic_report_replay.py', 'scripts/holographic_bulk_global.py',
             'scripts/holographic_bulk_join.py', 'scripts/holographic_bulk_ward.py',
             'data/derived/holographic-bulk-compact-collapse-v2/report.json']
    return dict(schema='holographic-bulk-compact-polar-v1', quadrature=rows, refinements=refinements,
                finite_cutoff_changes=tails, failed_rectangular_comparisons=comparisons,
                gates=gates, all_gates_pass=all(gates.values()),
                provenance={p: join.sha(join.ROOT/p) for p in paths}, primary_sources=join.exchange.sources(),
                scope=dict(initial_face_only=True, exact_source_centered_coordinates=True,
                           finite_outer_radii=True, cap_integrated=False, cap_width_removed=False,
                           radial_face_qualified=False, selected_diagram=False, full_order_G=False,
                           new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--radius', type=float, default=32.)
    parser.add_argument('--order', type=int, default=32)
    parser.add_argument('--angular-order', type=int, default=32)
    parser.add_argument('--workers', type=int, default=12)
    parser.add_argument('--report', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.order < 2 or args.angular_order < 2 or not 1 <= args.workers <= 32:
        parser.error('Require orders>=2 and workers in[1,32]')
    if args.report or args.verify:
        result = make_report(args.workers)
        if args.verify:
            pair.verify_compact_report(json.loads(OUT.read_text()), result)
            print('Compact polar report replay passed')
        else:
            payload = json.dumps(result, indent=2, sort_keys=True)+'\n'
            OUT.parent.mkdir(parents=True, exist_ok=True)
            with OUT.open('x') as handle:
                handle.write(payload)
            print(OUT)
        print(json.dumps(result['gates'], indent=2))
        if not result['all_gates_pass']:
            raise SystemExit('Compact polar gate failed; report retained')
        return
    print(json.dumps(initial(args.radius, args.order, args.angular_order), indent=2))


if __name__ == '__main__':
    main()

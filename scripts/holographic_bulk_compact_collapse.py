#!/usr/bin/env python3
"""Fixed-cap compact Lorentzian outer/initial faces and unfitted radial target."""

from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
import argparse
import json

import numpy as np

import holographic_bulk_compact_pair as pair

join, ward, kernel, fold = pair.join, pair.ward, pair.kernel, pair.fold
OUT = join.ROOT/'data/derived/holographic-bulk-compact-collapse-v2/report.json'


@lru_cache(maxsize=8)
def boundary_source(order):
    s, ws = ward.legendre(order, (.7, 1.3))
    b, wb = ward.legendre(order, (1.7, 2.3))
    weights = (ws*pair.bump_jet(s, 1., .3)[:, 0])[:, None]*(wb*pair.bump_jet(b, 2., .3)[:, 0])[None, :]
    ss, bb = np.meshgrid(s, b, indexing='ij')
    omega = np.sqrt(bb*bb-ss*ss)
    return np.arctanh(ss/bb).ravel(), np.log(omega).ravel(), (weights/omega**3).ravel()


def boundary_hessian(observation, order=64):
    """Direct smooth Wightman boundary-source pairing, no advanced bulk jet."""
    tau, r, y = observation
    s, b, weights = boundary_source(order)
    root = np.sqrt(r*r-1)
    q, v = -1j*tau-s, y-b
    cq, sq, cv, sv = np.cosh(q), np.sinh(q), np.cosh(v), np.sinh(v)
    denominator = 2*r*cv-2*root*cq
    d = np.stack((-2*root*sq, 2*cv-2*r/root*cq, 2*r*sv), axis=-1)
    zero = np.zeros_like(denominator)
    dd = np.stack((np.stack((-2*root*cq, -2*r/root*sq, zero), axis=-1),
                   np.stack((-2*r/root*sq, 2/root**3*cq, 2*sv), axis=-1),
                   np.stack((zero, 2*sv, 2*r*cv), axis=-1)), axis=-2)
    f, df = denominator**-3, -3*denominator[:, None]**-4*d
    h = 12*denominator[:, None, None]**-5*ward.outer(d, d)-3*denominator[:, None, None]**-4*dd
    for (c, i, j), value in ward.connection(r).items():
        h[:, i, j] -= value*df[:, c]
    h -= np.diag(ward.metric(np.asarray(r)))*f[:, None, None]
    return np.array([np.dot(weights, h[:, i, j]) for i, j in join.LEGS])


def radial(radius, order=64, source_order=256, observation_index=0):
    bounds = ((0., 1.05), (1.25, radius), (-1., 1.4))
    points, weights = fold.domain_nodes(bounds, order, (1, 1))
    value = pair.tensor_integral(points, weights, pair.CAP_POINTS[observation_index], source_order, 1)
    target = -boundary_hessian(pair.CAP_POINTS[observation_index])
    return dict(radius=radius, order=order, source_order=source_order, observation_index=observation_index,
                outer=pair.pack(value), target=pair.pack(target),
                relative_cutoff_difference=float(np.linalg.norm(value-target)/np.linalg.norm(target)))


def initial(radius, order=64, source_order=256, observation_index=0):
    chi, wr = ward.legendre(order, (np.arccosh(1.25), np.arccosh(radius)))
    y, wy = ward.legendre(order, (-1., 1.4))
    rr, yy = np.meshgrid(np.cosh(chi), y, indexing='ij')
    points = np.stack((np.zeros(rr.size), rr.ravel(), yy.ravel()), axis=-1)
    weights = -(wr*np.sinh(chi))[:, None]*wy[None, :]
    value = pair.tensor_integral(points, weights.ravel(), pair.CAP_POINTS[observation_index], source_order, 0)
    return dict(radius=radius, order=order, source_order=source_order, observation_index=observation_index,
                initial_outward=pair.pack(value))


def run_task(task):
    kind, radius, order, source_order = task
    result = (radial if kind == 'radial' else initial)(radius, order, source_order)
    result['kind'] = kind
    return result


def make_report(workers):
    tasks = [('radial', 8, 64, 256), ('radial', 32, 96, 512)]
    tasks += [('radial', r, 128, 512) for r in (4, 8, 16, 32)]
    tasks += [('radial', 32, 192, 512), ('radial', 32, 128, 1024)]
    tasks += [('initial', r, 128, 512) for r in (8, 16, 32)]
    tasks += [('initial', 32, 192, 512), ('initial', 32, 128, 1024)]
    rows = []
    with ProcessPoolExecutor(max_workers=min(workers, len(tasks))) as pool:
        for row in pool.map(run_task, tasks):
            rows.append(row)
            print(f'{row["kind"]} r{row["radius"]} order{row["order"]} source{row["source_order"]} '
                  f'difference={row.get("relative_cutoff_difference", "initial face")}', flush=True)
    def delta(a, b, key):
        aa, bb = pair.unpack(rows[a][key]), pair.unpack(rows[b][key])
        return float(np.linalg.norm(aa-bb)/max(np.linalg.norm(bb), 1e-14))
    refinements = dict(radial_face=delta(5, 6, 'outer'), radial_source=delta(5, 7, 'outer'),
                       initial_face=delta(10, 11, 'initial_outward'),
                       initial_source=delta(10, 12, 'initial_outward'))
    target = boundary_hessian(pair.CAP_POINTS[0], 64)
    target_check = boundary_hessian(pair.CAP_POINTS[0], 96)
    target_refinement = float(np.linalg.norm(target-target_check)/np.linalg.norm(target_check))
    gates = dict(independent_face_source_refinements=all(v < 1e-4 for v in refinements.values()),
                 unfitted_target_refinement=target_refinement < 1e-10,
                 finite_radius_approach=rows[6]['relative_cutoff_difference'] < .1,
                 nonzero_initial=bool(np.linalg.norm(pair.unpack(rows[11]['initial_outward'])) > 1e-5),
                 source_support_inside_domain=bool(float(np.arctanh(1.3/1.7)) < 1.05
                    and 1.7/1.3 > 1.25 and np.log(.4) > -1 and np.log(3.6) < 1.4))
    paths = ['scripts/holographic_bulk_compact_collapse.py',
             'tests/test_holographic_bulk_compact_collapse.py',
             'docs/holographic_bulk_compact_collapse_protocol_20261004.md',
             'scripts/holographic_bulk_compact_pair.py',
             'data/derived/holographic-bulk-compact-pair-v3/report.json',
             'data/derived/holographic-bulk-compact-collapse-v1/report.json',
             'data/derived/holographic-bulk-compact-collapse-v1/source_snapshot.py',
             'scripts/holographic_report_replay.py',
             'scripts/holographic_bulk_fold.py', 'scripts/holographic_bulk_global.py',
             'scripts/holographic_bulk_join.py', 'scripts/holographic_bulk_ward.py']
    return dict(schema='holographic-bulk-compact-collapse-v2', quadrature=rows, refinements=refinements,
                target_refinement=target_refinement, gates=gates, all_gates_pass=all(gates.values()),
                provenance={p: join.sha(join.ROOT/p) for p in paths}, primary_sources=join.exchange.sources(),
                scope=dict(fixed_cap_observation=True, exact_advanced_external_probe=True,
                           cap_integrated=False, cap_width_removed=False, full_modular_integral=False,
                           selected_diagram=False, full_order_G=False, new_physics=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--radius', type=float, default=8.)
    parser.add_argument('--order', type=int, default=64)
    parser.add_argument('--source-order', type=int, default=256)
    parser.add_argument('--observation', type=int, choices=range(3), default=0)
    parser.add_argument('--initial', action='store_true')
    parser.add_argument('--workers', type=int, default=13)
    parser.add_argument('--report', action='store_true')
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.radius <= 1.25 or args.order < 2 or args.source_order < 2 or not 1 <= args.workers <= 32:
        parser.error('Require radius>1.25, orders>=2, workers in [1,32]')
    if args.report or args.verify:
        result = make_report(args.workers)
        if args.verify:
            pair.verify_compact_report(json.loads(OUT.read_text()), result)
            print('Compact radial collapse replay passed')
        else:
            payload = json.dumps(result, indent=2, sort_keys=True)+'\n'
            OUT.parent.mkdir(parents=True, exist_ok=True)
            with OUT.open('x') as handle:
                handle.write(payload)
            print(OUT)
        print(json.dumps(result['gates'], indent=2))
        if not result['all_gates_pass']:
            raise SystemExit('Compact collapse gate failed; report retained')
        return
    function = initial if args.initial else radial
    print(json.dumps(function(args.radius, args.order, args.source_order, args.observation), indent=2))


if __name__ == '__main__':
    main()

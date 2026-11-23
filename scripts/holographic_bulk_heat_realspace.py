"""Actual compact-source decaying radial metric in position space."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import json

import numpy as np

import holographic_bulk_metric as prepared
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-heat-realspace-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_heat_realspace_protocol_20261013.md'
RAYS = ((0., 0.), (.5, 0.), (0., .5), (1., 0.))


@lru_cache(maxsize=8)
def source_nodes(ns, nphi):
    b, eta, weights = prepared.source_grid(ns, nphi)
    return np.concatenate((b, b)), np.concatenate((eta, -eta)), np.tile(weights, 2)


def unsmoothed_jet(z, dx, dy, wall):
    depth = z-wall
    den = depth*depth+dx*dx+dy*dy
    base = np.sqrt(z)/(np.sqrt(2*np.pi)*den**1.5)
    field = depth*base
    gradient = np.array([base*(1+depth/(2*z)-3*depth*depth/den),
                         -3*field*dx/den, -3*field*dy/den])
    return field, gradient


@lru_cache(maxsize=8)
def gaussian_nodes(order):
    nodes, weights = np.polynomial.hermite.hermgauss(order)
    return np.sqrt(2)*nodes, weights/np.sqrt(np.pi)


def smoothed_jet(z, dx, dy, wall, ell, order):
    if z <= wall or wall < 0 or ell < 0 or not np.all(np.isfinite([z, wall, ell])):
        raise ValueError('Require finite z>wall>=0 and ell>=0')
    nodes, weights = gaussian_nodes(order)
    field, gradient = np.zeros_like(dx, dtype=float), np.zeros((3,)+np.shape(dx))
    for i, wi in zip(nodes, weights):
        for j, wj in zip(nodes, weights):
            value, derivative = unsmoothed_jet(z, dx-ell*i, dy-ell*j, wall)
            field += wi*wj*value
            gradient += wi*wj*derivative
    return field, gradient


def stress_from_jet(z, field, gradient):
    contraction = np.sum(gradient*gradient, axis=0)-.75*field*field/z**2
    return -(2*np.einsum('i...,j...->ij...', gradient, gradient)
             -np.einsum('ij,...->ij...', np.eye(3), contraction))/np.sqrt(2)


def actual_source(z, x, y, wall, ell, ns, nphi, heat_order):
    bx, by, weights = source_nodes(ns, nphi)
    field, gradient = smoothed_jet(z, x-bx, y-by, wall, ell, heat_order)
    tensor = np.einsum('ijn,n->ij', stress_from_jet(z, field, gradient), weights)[1:, 1:]
    return 16*np.pi*(np.eye(2)*np.trace(tensor)-tensor)


def tail_metric(z, x, y, wall=.04, ell=.08, ns=96, nphi=192, radial_order=24, heat_order=6):
    nodes, weights = np.polynomial.legendre.leggauss(radial_order)
    nodes, weights = (nodes+1)/2, weights/2
    value = np.zeros((2, 2))
    for v, weight in zip(nodes, weights):
        value += weight*(v**-3-v**-1)*actual_source(z/v, x, y, wall, ell, ns, nphi, heat_order)
    return z*z*value/2


def leading_profile(ray, order=96):
    nodes, weights = np.polynomial.legendre.leggauss(order)
    nodes, weights = (nodes+1)/2, weights/2
    result = np.zeros((2, 2))
    for v, weight in zip(nodes, weights):
        field, gradient = unsmoothed_jet(1., v*ray[0], v*ray[1], 0.)
        tensor = stress_from_jet(1., field, gradient)[1:, 1:]
        source = 16*np.pi*(np.eye(2)*np.trace(tensor)-tensor)
        result += weight*(v*v-v**4)*source/2
    return result


def sample(task):
    z, ray = task
    point = (z, z*ray[0], z*ray[1])
    fine = tail_metric(*point)
    coarse_source = tail_metric(*point, ns=64, nphi=128)
    coarse_radial = tail_metric(*point, radial_order=16)
    coarse_heat = tail_metric(*point, heat_order=4)
    mass = float(np.sum(source_nodes(96, 192)[2]))
    scaled = z**3*fine/mass
    predicted = leading_profile(ray)
    return dict(z=z, ray=list(ray), metric=fine.tolist(), scaled=scaled.tolist(),
        prediction=predicted.tolist(), relative_error=float(np.linalg.norm(scaled-predicted)/np.linalg.norm(predicted)),
        source_refinement=float(np.linalg.norm(fine-coarse_source)/np.linalg.norm(fine)),
        radial_refinement=float(np.linalg.norm(fine-coarse_radial)/np.linalg.norm(fine)),
        heat_refinement=float(np.linalg.norm(fine-coarse_heat)/np.linalg.norm(fine)))


def make_report():
    tasks = [(z, ray) for ray in RAYS for z in (16., 32., 64.)]
    with ProcessPoolExecutor(max_workers=12) as pool:
        rows = list(pool.map(sample, tasks))
    mass = float(np.sum(source_nodes(96, 192)[2]))
    changed = tail_metric(32., 16., 0., wall=.08, ell=.16)*32**3/mass
    prediction = leading_profile((.5, 0.))
    changed_error = float(np.linalg.norm(changed-prediction)/np.linalg.norm(prediction))
    axis_error = float(np.linalg.norm(leading_profile((0., 0.))-2*np.sqrt(2)*np.eye(2)/5))
    gates = dict(source_refinement=max(r['source_refinement'] for r in rows)<1e-7,
        radial_refinement=max(r['radial_refinement'] for r in rows)<1e-7,
        heat_refinement=max(r['heat_refinement'] for r in rows)<1e-7,
        asymptotic_decrease=all(rows[i+2]['relative_error']<rows[i+1]['relative_error']<rows[i]['relative_error']
                                for i in range(0, len(rows), 3)),
        leading_profile=max(rows[i]['relative_error'] for i in range(2, len(rows), 3))<.05,
        changed_regulator=changed_error<.05, exact_axis=axis_error<1e-12)
    paths = [PROTOCOL, 'scripts/holographic_bulk_heat_realspace.py',
             'tests/test_holographic_bulk_heat_realspace.py', 'scripts/holographic_bulk_metric.py',
             'scripts/entropy_remainder_bounds.py', 'scripts/holographic_report_replay.py']
    return dict(rows=rows, source_mass=mass, workers=12,
        changed_regulator=dict(wall=.08, ell=.16, z=32., ray=[.5, 0.],
                               scaled=changed.tolist(), relative_error=changed_error),
        exact_axis_error=axis_error, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p:sha(ROOT/p) for p in paths},
        scope='Actual-source decaying radial tail on rays; not full global physical metric or entropy.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full actual-source decaying metric replay matches')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(report, handle, indent=2, sort_keys=True)
            handle.write('\n')
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Scientific gates failed; report preserved')


if __name__ == '__main__':
    main()

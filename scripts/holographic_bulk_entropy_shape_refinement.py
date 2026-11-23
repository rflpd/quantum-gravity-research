#!/usr/bin/env python3
"""Separated shape refinements and minimal-stress boundary control."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
import holographic_bulk_entropy_shape as shape

OUT = ROOT/'data/derived/holographic-bulk-entropy-shape-refinement-v1/report.json'


def phi_square_endpoint_derivative(y, last=32, source_order=96):
    _, r, _, dr, _, _ = shape.horizon_coordinates(0., y)
    p, q, c = shape.fock.mode_grid(last)
    modes, derivative = shape.fock.radial_modes(p, q, r)
    answer = 0.
    for k in range(last+1):
        u, ur = modes[:k+1, :k+1], derivative[:k+1, :k+1]
        cc = c[:k+1, :k+1]
        pair = -np.sqrt(2)*cc*cc[::-1, ::-1]*shape.fock.moment(3+2*k, source_order)
        answer += 2*dr*np.sum(pair*(ur*u[::-1, ::-1]+u*ur[::-1, ::-1]))
    return float(answer)


def improvement_case(y):
    minimal = shape.flux_shape(y)
    derivative = phi_square_endpoint_derivative(y)
    contact = 2*np.pi/8*derivative
    improved = minimal-contact
    fp = 8*shape.endpoint_shape(y)/shape.KAPPA
    return dict(y=y, minimal_shape=minimal, phi_square_derivative=derivative,
        improved_shape=improved, boundary_contact=contact,
        phi_square_relative_error=float(abs(derivative/(-fp/(np.sqrt(2)*np.pi))-1)),
        improved_fraction=improved/minimal, contact_fraction=contact/minimal,
        restored_relative_error=abs((improved+contact)/minimal-1),
        omitted_contact_relative_error=abs(improved/minimal-1),
        shell_relative_change=abs(phi_square_endpoint_derivative(y, 24)/derivative-1),
        source_relative_change=abs(phi_square_endpoint_derivative(y, 32, 64)/derivative-1))


def node(job):
    y, flux_order, last, source_order = job
    return shape.flux_shape(y, flux_order, last, source_order)


def transverse_case(pool, config):
    order, limit, flux_order, last, source_order = config
    y, weights = shape.surface.quadrature(order, (-limit, limit))
    values = np.array(list(pool.map(node, [(yy, flux_order, last, source_order) for yy in y])))
    fp = 8*shape.endpoint_shape(y)/shape.KAPPA
    return dict(configuration=list(config),
        radius_derivative=float(-2/shape.prepared.BALL*np.dot(weights, np.cosh(y)*values)),
        second_charge_over_G=float(np.dot(weights, -2*shape.KAPPA*fp*values)))


def make_report(workers):
    if not 1 <= workers <= 28:
        raise ValueError('Require1to28independentworkers')
    configs = dict(reference=(128, 8, 192, 32, 96), transverse_order=(192, 8, 192, 32, 96),
        transverse_cutoff=(128, 10, 192, 32, 96), horizon_order=(128, 8, 128, 32, 96),
        shell=(128, 8, 192, 24, 96), source=(128, 8, 192, 32, 64))
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows = {name: transverse_case(pool, config) for name, config in configs.items()}
        improvements = list(pool.map(improvement_case, (0., .4, .9, 2.)))
    reference = rows['reference']
    changes = {name: {key: abs(row[key]/reference[key]-1)
        for key in ('radius_derivative', 'second_charge_over_G')}
        for name, row in rows.items() if name != 'reference'}
    gates = dict(separate_refinements=max(v for row in changes.values() for v in row.values()) < 1e-6,
        canonical_phi_square=all(row['phi_square_relative_error'] < 1e-7 for row in improvements),
        phi_square_refinement=all(max(row['shell_relative_change'], row['source_relative_change']) < 1e-7
            for row in improvements),
        improvement_fractions=all(abs(row['improved_fraction']-1/3) < 1e-7
            and abs(row['contact_fraction']-2/3) < 1e-7 for row in improvements),
        contact_restoration=all(row['restored_relative_error'] < 1e-7 for row in improvements),
        contact_required=all(row['omitted_contact_relative_error'] > 1e-2 for row in improvements))
    paths = ['docs/holographic_bulk_entropy_shape_refinement_20261004.md',
        'scripts/holographic_bulk_entropy_shape_refinement.py', 'tests/test_holographic_bulk_entropy_shape_refinement.py',
        'scripts/holographic_bulk_entropy_shape.py', 'scripts/holographic_bulk_fock_constraints.py',
        'scripts/holographic_bulk_metric.py', 'scripts/holographic_bulk_surface.py',
        'data/derived/holographic-bulk-entropy-shape-v1/report.json']
    return dict(schema='holographic-bulk-entropy-shape-refinement-v1',
        provenance={p: sha(ROOT/p) for p in paths}, transverse=rows, refinements=changes,
        improvements=improvements, gates=gates, all_gates_pass=all(gates.values()),
        scope='Leading free-state shape control; no change of gravity action or full matter-form cancellation')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, default=12)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report(args.workers)
    serialized = json.dumps(report, indent=2, sort_keys=True, allow_nan=False)+'\n'
    verify(report, json.loads(serialized))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full separate shape-refinement replay passed')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(serialized)
        print(OUT)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Shape refinement gate failed; report retained')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Polarized original preparation at fixed positive heat/collar regulators."""
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import math
import multiprocessing
from pathlib import Path
import time

import numpy as np

from holographic_bulk_continuum_preparation import ContinuumPreparation
from holographic_bulk_regulated_quantum_ward import cross_kernel, NORMAL
from holographic_json_records import write, show

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-bulk-regulated-coincidence-v1'
POINTS = ((.06, .1, .4), (.25, -.2, .5), (.6, .2, .35))
SETTINGS = ((8, 6, 24), (12, 8, 36))
SPLITS = (.04, .02, .01, .005, .001)
COEFFICIENT = -math.sqrt(2)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inputs():
    names = ['scripts/holographic_bulk_regulated_coincidence.py',
             'scripts/holographic_bulk_continuum_preparation.py',
             'scripts/holographic_bulk_continuum_collar.py',
             'scripts/holographic_bulk_preparation_tail.py',
             'scripts/holographic_bulk_regulated_quantum_ward.py',
             'scripts/holographic_bulk_collar_smear_transport.py',
             'scripts/holographic_bulk_heat_preparation.py',
             'scripts/holographic_bulk_metric.py',
             'scripts/holographic_json_records.py',
             'docs/holographic_bulk_regulated_coincidence_argument_20261024.md',
             'docs/holographic_bulk_regulated_coincidence_protocol_20261024.md',
             'docs/holographic_bulk_finite_regulator_tt_domain_review_20261015.md']
    return {n: sha(ROOT/n) for n in names}


def relative(a, b, floor=1e-20):
    a, b = np.asarray(a), np.asarray(b)
    return float(np.linalg.norm(a-b)/max(np.linalg.norm(a), np.linalg.norm(b), floor))


class PolarizedPreparation(ContinuumPreparation):
    def initialize_point(self, z, x, y, tail):
        self.observation = z, x, y
        p, pz = cross_kernel(z, self.unique, self.weight)
        if z <= self.weight.radius:
            u, v, w = self.moments(z, tail)
        else:
            u, v, w = [np.zeros_like(self.unique) for _ in range(3)]
        self.matrices = [a[self.inverse].reshape(self.shape) for a in (p, pz, u, v, w)]
        self.laplace_w = -(self.k[:, None]**2+self.q[None, :]**2)*self.matrices[-1]

    def leg(self, shift=0., derivative=0):
        z, x, y = self.observation
        c, d = self.factors(x-shift, y)
        c = c*(-1j*self.k)**derivative
        cx = c*(1j*self.k)
        dy = d*(1j*self.q)
        p, pz, u, v, w = self.matrices
        cp = c@p
        psi = np.sum(cp*d, axis=1).real
        grad = math.sqrt(z)*np.stack((np.sum((c@pz)*d, axis=1).real+psi/(2*z),
                                      np.sum((cx@p)*d, axis=1).real,
                                      np.sum(cp*dy, axis=1).real))
        uu = np.sum((c@u)*d, axis=1).real
        gv = np.stack((np.sum((cx@v)*d, axis=1).real,
                       np.sum((c@v)*dy, axis=1).real))
        gw = np.stack((np.sum((cx@w)*d, axis=1).real,
                       np.sum((c@w)*dy, axis=1).real))
        lw = np.sum((c@self.laplace_w)*d, axis=1).real
        f0, gf0 = self.source(x-shift, y)
        dx, ell = x-shift-self.bx, .16
        if derivative == 0:
            polynomial, polynomial_x = np.ones_like(dx), np.zeros_like(dx)
        elif derivative == 1:
            polynomial, polynomial_x = dx/ell**2, np.full_like(dx, 1/ell**2)
        elif derivative == 2:
            polynomial, polynomial_x = dx*dx/ell**4-1/ell**2, 2*dx/ell**4
        else:
            raise ValueError('Only center derivatives 0,1,2 are part of this protocol')
        f = polynomial*f0
        gf = polynomial*gf0
        gf[0] += polynomial_x*f0
        reconstructed = (np.sum(c, axis=1)*np.sum(d, axis=1)).real
        # Frozen inverse-factor gate concerns the ordinary shifted source (derivative0).
        source_error = float(np.max(abs(reconstructed-f))*(2*math.pi*ell*ell))
        return dict(field=math.sqrt(z)*psi, gradient=grad, f=f, grad_f=gf,
                    U=uu, grad_V=gv, grad_W=gw, lap_W=lw,
                    inverse_source_error=source_error, derivative=derivative)

    def polar(self, a, b):
        z = self.observation[0]
        ua, ub, ga, gb = a['field'], b['field'], a['gradient'], b['gradient']
        product = ua*ub
        kinetic = z*z*np.sum(ga*gb, axis=0)-.75*product
        tensor = .5*(np.einsum('an,bn->abn', ga, gb)+np.einsum('an,bn->abn', gb, ga))
        tensor -= .5*np.einsum('ab,n->abn', np.eye(3)/z**2, kinetic)
        bulk = COEFFICIENT*np.einsum('abn,n->ab', tensor, self.weights)
        prep = np.zeros((3, 3))
        f, g = a['f'], b['f']
        div = f*b['lap_W']+g*a['lap_W']
        div += np.sum(a['grad_f']*b['grad_W']+b['grad_f']*a['grad_W'], axis=0)
        prep[0, 0] = COEFFICIENT*NORMAL*.5*np.sum(self.weights*(f*b['U']+g*a['U']+.5*div))
        for i in range(2):
            prep[0, i+1] = prep[i+1, 0] = COEFFICIENT*NORMAL*z*.5*np.sum(
                self.weights*(f*b['grad_V'][i]+g*a['grad_V'][i]))
        S = float(COEFFICIENT*np.sum(self.weights*product))
        return dict(bulk=bulk, preparation=prep, total=bulk+prep, S=S)


def serial(row):
    return {k: v.tolist() if isinstance(v, np.ndarray) else v for k, v in row.items()}


def case(config):
    point, setting = config
    source, order, tail = setting
    calc = PolarizedPreparation(source=source, order=order, radial_order=36, transition=64)
    calc.initialize_point(*point, tail)
    zero, one, two = [calc.leg(derivative=n) for n in range(3)]
    diagonal = calc.polar(zero, zero)
    a02, a11 = calc.polar(zero, two), calc.polar(one, one)
    predicted = {k: .25*(a02[k]-a11[k]) for k in diagonal}
    old_bulk, old_S = calc.stress(*point)
    old_prep = calc.preparation(*point, order=tail)[0] if point[0] <= calc.weight.radius else np.zeros((3, 3))
    diagonal_errors = dict(bulk=relative(diagonal['bulk'], old_bulk),
                           preparation=relative(diagonal['preparation'], old_prep),
                           total=relative(diagonal['total'], old_bulk+old_prep), S=relative(diagonal['S'], old_S))
    rows, inverse_errors = [], [zero['inverse_source_error']]
    symmetry = None
    for split in SPLITS:
        plus, minus = calc.leg(shift=split/2), calc.leg(shift=-split/2)
        value = calc.polar(plus, minus)
        inverse_errors += [plus['inverse_source_error'], minus['inverse_source_error']]
        estimate = {k: (value[k]-diagonal[k])/split**2 for k in diagonal}
        if split == .02:
            swapped = calc.polar(minus, plus)
            symmetry = max(relative(value[k], swapped[k]) for k in value)
        rows.append(dict(split=split, value=serial(value), estimate_a2=serial(estimate),
                         tensor_coefficient_error=relative(estimate['total'], predicted['total']),
                         S_coefficient_error=relative(estimate['S'], predicted['S']),
                         distance_from_diagonal=relative(value['total'], diagonal['total'])))
    return dict(point=point, setting=setting, diagonal=serial(diagonal),
                predicted_a2=serial(predicted), diagonal_errors=diagonal_errors,
                rows=rows, split_symmetry_error=symmetry,
                source_inverse_maximum=max(inverse_errors),
                derivative_source_inverse_errors=[one['inverse_source_error'], two['inverse_source_error']],
                original_source_centers=len(calc.weights), momentum_shape=list(calc.shape))


def main():
    start = time.monotonic()
    before = inputs()
    OUT.mkdir(parents=True, exist_ok=False)
    tasks = [(point, setting) for point in POINTS for setting in SETTINGS]
    print('Evaluating six independent continuous-source configurations.', flush=True)
    with ProcessPoolExecutor(max_workers=6, mp_context=multiprocessing.get_context('fork')) as pool:
        futures = [pool.submit(case, task) for task in tasks]
        rows = []
        for i, f in enumerate(futures):
            row = f.result()
            rows.append(row)
            write(OUT/f'case-{i:02d}.json', row)
    refinement = []
    for i in range(0, len(rows), 2):
        coarse, fine = rows[i:i+2]
        refinement.append(dict(point=fine['point'],
                               diagonal_total=relative(coarse['diagonal']['total'], fine['diagonal']['total']),
                               diagonal_S=relative(coarse['diagonal']['S'], fine['diagonal']['S']),
                               a2_total=relative(coarse['predicted_a2']['total'], fine['predicted_a2']['total']),
                               a2_S=relative(coarse['predicted_a2']['S'], fine['predicted_a2']['S'])))
    gates = dict(
        original_diagonal=max(max(r['diagonal_errors'].values()) for r in rows) < 1e-10,
        finest_tensor_coefficient=max(r['rows'][-1]['tensor_coefficient_error'] for r in rows) < 5e-4,
        finest_S_coefficient=max(r['rows'][-1]['S_coefficient_error'] for r in rows) < 5e-4,
        decreasing_tensor_remainder=all(r['rows'][-1]['tensor_coefficient_error'] < r['rows'][-2]['tensor_coefficient_error'] for r in rows),
        decreasing_S_remainder=all(r['rows'][-1]['S_coefficient_error'] < r['rows'][-2]['S_coefficient_error'] for r in rows),
        split_symmetry=max(r['split_symmetry_error'] for r in rows) < 1e-12,
        continuous_source_inverse=max(r['source_inverse_maximum'] for r in rows) < 1e-5,
        inputs_unchanged=inputs() == before,
    )
    report = dict(inputs=before, gates=gates, all_pass=all(gates.values()),
                  maximum_diagonal_error=max(max(r['diagonal_errors'].values()) for r in rows),
                  maximum_finest_tensor_error=max(r['rows'][-1]['tensor_coefficient_error'] for r in rows),
                  maximum_finest_S_error=max(r['rows'][-1]['S_coefficient_error'] for r in rows),
                  maximum_source_inverse_error=max(r['source_inverse_maximum'] for r in rows),
                  amplitude_refinements=refinement, workers=6, seconds=time.monotonic()-start,
                  artifacts={p.name:sha(p) for p in sorted(OUT.glob('*.json'))},
                  scope='Fixed-regulator polarized original source and center Taylor coefficient at finite continuous Fourier/source quadrature',
                  global_norm_proved_by_numerics=False,
                  tensor_response_evaluated=False,
                  regulator_removal_established=False,
                  original_selected_volume_and_surface_complete=False,
                  independent_bulk_entropy_complete=False)
    write(OUT/'report.json', report)
    show(report)
    if not report['all_pass']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()

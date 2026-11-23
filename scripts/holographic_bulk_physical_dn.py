#!/usr/bin/env python3
"""Physical AdS cutoff deformation and weighted scalar DN variation."""

import argparse
import json
import numpy as np

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-physical-dn-v1/report.json'
PROTOCOL = 'docs/holographic_bulk_physical_dn_protocol_20261012.md'


def grid(n):
    coordinate = 2*np.pi*np.arange(n)/n
    x, y = np.meshgrid(coordinate, coordinate, indexing='ij')
    modes = np.fft.fftfreq(n, d=1/n)
    kx, ky = np.meshgrid(modes, modes, indexing='ij')
    x, y, kx, ky = [v.ravel() for v in (x, y, kx, ky)]
    basis = np.exp(1j*(x[:, None]*kx+y[:, None]*ky))/n
    radius = np.sqrt(kx*kx+ky*ky)
    return x, y, kx, ky, radius, basis


def geometry(x, y, uniform=False):
    if uniform:
        return np.ones_like(x), np.zeros_like(x), np.zeros_like(x)
    return (np.cos(x)+.2*np.sin(y)+.15*np.cos(x+y),
            -np.sin(x)-.15*np.sin(x+y), .2*np.cos(y)-.15*np.sin(x+y))


def graph_operator(epsilon, wall, data, uniform=False):
    x, y, kx, ky, radius, basis = data
    omega, ox, oy = geometry(x, y, uniform)
    h, hx, hy = -wall*omega, -wall*ox, -wall*oy
    z = wall+epsilon*h
    if np.min(z) <= 0:
        raise ValueError('Graph crossed conformal boundary')
    jacobian = np.sqrt(1+epsilon**2*(hx*hx+hy*hy))
    values = basis*np.exp(-epsilon*h[:, None]*radius)
    normals = values*(radius+1j*epsilon*(hx[:, None]*kx+hy[:, None]*ky))/jacobian[:, None]
    inverse_values = np.linalg.solve(values, np.eye(len(x)))
    dn = normals@inverse_values
    root_jacobian = np.sqrt(jacobian)
    dn_half = root_jacobian[:, None]*dn/root_jacobian[None, :]
    weight = np.sqrt(z/wall)
    operator = weight[:, None]*dn_half*weight[None, :]
    residual = np.linalg.norm(values@inverse_values-np.eye(len(x)))/np.sqrt(len(x))
    return operator, float(residual)


def analytic(wall, data, uniform=False):
    x, y, kx, ky, radius, basis = data
    omega, _, _ = geometry(x, y, uniform)
    multiplication = basis.conj().T@(omega[:, None]*basis)
    shape = radius[:, None]*radius[None, :]-kx[:, None]*kx[None, :]-ky[:, None]*ky[None, :]
    result = (-wall*shape-.5*(radius[:, None]+radius[None, :]))*multiplication
    total = radius[:, None]+radius[None, :]
    product = -np.divide(radius[:, None]**2+radius[None, :]**2, total,
                         out=np.zeros_like(total), where=total > 0)*multiplication
    shape_only = -wall*shape*multiplication
    return result, product, shape_only


def induced_metric_error(step, wall, data):
    x, y = data[:2]
    omega, ox, oy = geometry(x, y)
    gradient = -wall*np.stack([ox, oy], axis=1)
    values = []
    for amplitude in (-step, step):
        z = wall*(1-amplitude*omega)
        values.append((wall/z)[:, None, None]**2*(np.eye(2)+amplitude**2*np.einsum('ni,nj->nij', gradient, gradient)))
    finite = (values[1]-values[0])/(2*step)
    expected = 2*omega[:, None, None]*np.eye(2)
    return float(np.linalg.norm(finite-expected)/np.linalg.norm(expected))


def case(n, wall=.04):
    data = grid(n)
    x, y, kx, ky, radius, basis = data
    field = np.cos(x)+.3*np.sin(2*y)+.2*np.cos(x-y)
    coefficients = basis.conj().T@field
    expected, product, shape_only = analytic(wall, data)
    target = expected@coefficients
    controls = []
    for step in (1e-3, 5e-4):
        low, rlow = graph_operator(-step, wall, data)
        high, rhigh = graph_operator(step, wall, data)
        finite = basis.conj().T@((high-low)@field/(2*step))
        controls.append(dict(step=step, error=float(np.linalg.norm(finite-target)/np.linalg.norm(target)),
                             solve_residual=max(rlow, rhigh)))
    step = 5e-4
    low, _ = graph_operator(-step, wall, data, True)
    high, _ = graph_operator(step, wall, data, True)
    uniform_error = np.linalg.norm(basis.conj().T@((high-low)@field/(2*step))+radius*coefficients)/np.linalg.norm(radius*coefficients)
    mask = (abs(kx) <= 2) & (abs(ky) <= 2)
    restricted = expected[np.ix_(mask, mask)]
    selected = {(int(a), int(b)): value/n for a, b, value in zip(kx, ky, target) if abs(a) <= 3 and abs(b) <= 3}
    return dict(n=n, controls=controls, uniform_error=float(uniform_error),
        induced_error=induced_metric_error(1e-4, wall, data),
        product_difference=float(np.linalg.norm((expected-product)@coefficients)/np.linalg.norm(target)),
        omitted_weight_difference=float(np.linalg.norm((expected-shape_only)@coefficients)/np.linalg.norm(target)),
        hermiticity_error=float(np.linalg.norm(restricted-restricted.conj().T)/np.linalg.norm(restricted)),
        modes={f'{a},{b}': [float(v.real), float(v.imag)] for (a, b), v in selected.items()})


def make_report():
    rows = [case(n) for n in (9, 13, 17)]
    keys = rows[1]['modes'].keys()
    refinement = float(np.sqrt(sum(np.linalg.norm(np.array(rows[1]['modes'][k])-rows[2]['modes'][k])**2 for k in keys)))
    fine = rows[-1]
    gates = dict(shape_derivative=fine['controls'][1]['error'] < 1e-5 and
        (fine['controls'][1]['error'] < fine['controls'][0]['error'] or max(r['error'] for r in fine['controls']) < 1e-7),
        spectral_resolution=refinement < 1e-10, uniform_limit=fine['uniform_error'] < 1e-6,
        induced_metric=fine['induced_error'] < 1e-6,
        wrong_extensions_detected=fine['product_difference'] > 1e-3 and fine['omitted_weight_difference'] > 1e-3,
        symmetry_and_solves=fine['hermiticity_error'] < 1e-10 and max(r['solve_residual'] for r in fine['controls']) < 1e-10)
    paths = [PROTOCOL, 'scripts/holographic_bulk_physical_dn.py',
        'tests/test_holographic_bulk_physical_dn.py', 'scripts/entropy_remainder_bounds.py',
        'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-cap-weyl-v1/report.json']
    return dict(rows=rows, mode_refinement=refinement, gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        scope='First physical wall-shape and weighted DN variation, periodic harmonic control. Not the actual-source quantum trace or full boundary tensor.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full physical DN replay matches')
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

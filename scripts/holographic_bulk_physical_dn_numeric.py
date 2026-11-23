#!/usr/bin/env python3
"""Post-review refinement of solved graph operators, not analytic targets."""

import argparse
import json
import numpy as np

import holographic_bulk_physical_dn as original
from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-physical-dn-numeric-v1/report.json'


def pack(values):
    return np.stack([values.real, values.imag], axis=-1).tolist()


def unpack(values):
    values = np.asarray(values)
    return values[..., 0]+1j*values[..., 1]


def case(n):
    data = original.grid(n)
    x, y, kx, ky, _, basis = data
    band = sorted((int(a), int(b), i) for i, (a, b) in enumerate(zip(kx, ky)) if abs(a) <= 2 and abs(b) <= 2)
    action_band = sorted((int(a), int(b), i) for i, (a, b) in enumerate(zip(kx, ky)) if abs(a) <= 3 and abs(b) <= 3)
    ids = [entry[2] for entry in band]
    action_ids = [entry[2] for entry in action_band]
    field = np.cos(x)+.3*np.sin(2*y)+.2*np.cos(x-y)
    rows = []
    for step in (1e-3, 5e-4):
        low, rl = original.graph_operator(-step, .04, data)
        high, rh = original.graph_operator(step, .04, data)
        derivative = (high-low)/(2*step)
        projected = basis[:, ids].conj().T@derivative@basis[:, ids]
        action = (basis.conj().T@(derivative@field)/n)[action_ids]
        rows.append(dict(step=step, action=pack(action),
            projected_derivative=pack(projected),
            hermiticity_error=float(np.linalg.norm(projected-projected.conj().T)/np.linalg.norm(projected)),
            solve_residual=max(rl, rh)))
    finite, residual = original.graph_operator(.1, .04, data)
    projected = basis[:, ids].conj().T@finite@basis[:, ids]
    return dict(n=n, rows=rows, finite_projected=pack(projected), finite_solve_residual=residual,
        finite_hermiticity=float(np.linalg.norm(projected-projected.conj().T)/np.linalg.norm(projected)))


def make_report():
    rows = [case(n) for n in (9, 13, 17)]
    a, b = [unpack(r['rows'][1]['action']) for r in rows[1:]]
    action_refinement = float(np.linalg.norm(a-b)/np.linalg.norm(b))
    a, b = [unpack(r['finite_projected']) for r in rows[1:]]
    finite_refinement = float(np.linalg.norm(a-b)/np.linalg.norm(b))
    gates = dict(actual_action_refinement=action_refinement < 1e-8,
        numerical_derivative_symmetry=max(r['hermiticity_error'] for r in rows[-1]['rows']) < 1e-8,
        finite_graph_symmetry=rows[-1]['finite_hermiticity'] < 1e-10,
        finite_graph_refinement=finite_refinement < 1e-8)
    paths = ['docs/holographic_bulk_physical_dn_numeric_protocol_20261012.md',
        'scripts/holographic_bulk_physical_dn_numeric.py', 'scripts/holographic_bulk_physical_dn.py',
        'scripts/entropy_remainder_bounds.py', 'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-physical-dn-v1/report.json']
    return dict(rows=rows, action_refinement=action_refinement, finite_refinement=finite_refinement,
        gates=gates, all_gates_pass=all(gates.values()),
        provenance={p: sha(ROOT/p) for p in paths},
        scope='Numerically solved low-mode graph derivatives and finite graph control, not unprojected spectral or physical vacuum convergence.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = json.loads(json.dumps(make_report()))
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full numerical graph follow-up replay matches')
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

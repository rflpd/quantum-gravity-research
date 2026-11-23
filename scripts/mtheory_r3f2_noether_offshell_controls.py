"""Test the sourced R3F2 Noether family on an off-shell product density."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import sympy as sp

from mtheory_r3f2_basis_controls import FORMULAS, TOKEN, contract, flux_entries
from mtheory_r3f2_noether_family_controls import COEFFICIENT_RELATIONS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/mtheory-r3f2-noether-offshell-v1/report.json'
PROTOCOL = ROOT / 'docs/mtheory_r3f2_noether_offshell_protocol.json'
FAMILY_PROTOCOL = ROOT / 'docs/mtheory_r3f2_noether_family_protocol.json'


def riemann_entries(x1, x2, y):
    entries = []
    for a in range(11):
        for b in range(11):
            for c in range(11):
                for d in range(11):
                    if all(index < 2 for index in (a, b, c, d)):
                        curvature = x1
                    elif all(2 <= index < 4 for index in (a, b, c, d)):
                        curvature = x2
                    elif all(4 <= index < 8 for index in (a, b, c, d)):
                        curvature = y
                    else:
                        curvature = 0
                    value = curvature * ((a == c) * (b == d)
                                         - (a == d) * (b == c))
                    if value:
                        entries.append(((a, b, c, d), int(value)))
    return entries


def evaluate(x1, x2, y, flux):
    riemann = riemann_entries(x1, x2, y)
    return np.array([contract(formula, riemann, flux)
                     for formula in FORMULAS], dtype=float)


def fit(design, target):
    solution, _, rank, singular = np.linalg.lstsq(
        design, target, rcond=1e-12)
    residual = design @ solution - target
    return dict(
        rank=int(rank),
        singular_values=[float(value) for value in singular],
        residual_l2=float(np.linalg.norm(residual)),
        residual_max=float(np.max(np.abs(residual))),
        relative_residual=float(np.linalg.norm(residual)
                                / (np.linalg.norm(target) + 1e-300)),
        coefficients=[float(value) for value in solution])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()

    protocol = json.loads(PROTOCOL.read_text())
    assert len(FORMULAS) == 30
    assert set(COEFFICIENT_RELATIONS) == set(range(1, 31))
    controls = [tuple(point) for point in protocol['controls']]
    flux = flux_entries()
    values = np.array([evaluate(x1, x2, 1, flux)
                       for x1, x2 in controls], dtype=float)
    baseline = values[0]

    symbols = sorted({name for relation in COEFFICIENT_RELATIONS.values()
                      for name in relation.replace('/', ' ').replace('*', ' ').replace('-', ' ').replace('+', ' ').split()
                      if name.startswith('b')}, key=lambda name: (len(name), name))
    sym = {name: sp.Symbol(name) for name in symbols}
    expressions = {index: sp.sympify(relation, locals=sym)
                   for index, relation in COEFFICIENT_RELATIONS.items()}
    response_columns = []
    for name in symbols:
        column = np.zeros(len(controls), dtype=float)
        for row, tensor_values in enumerate(values):
            column[row] = sum(float(sp.diff(expressions[index], sym[name]))
                              * tensor_values[index - 1]
                              for index in range(1, 31))
        column -= column[0]
        response_columns.append(column)
    family_matrix = np.column_stack(response_columns)
    target = np.array([8.0 * x1 * x2 for x1, x2 in controls], dtype=float)
    B5 = values[:, 4] - baseline[4]
    source_rank = int(np.linalg.matrix_rank(family_matrix, tol=1e-12))
    source_fit = fit(family_matrix, target)
    source_plus_constant_fit = fit(
        np.column_stack((family_matrix, np.ones(len(controls)))), target)

    assert source_rank == protocol['tolerances']['expected_family_rank']
    assert np.max(np.abs(B5 -
                         np.array([192.0 * (x1*x1 + x2*x2)
                                   for x1, x2 in controls]))) < 1e-12
    assert np.max(np.abs(target -
                         np.array([8.0 * x1 * x2
                                   for x1, x2 in controls]))) < 1e-12
    assert source_fit['relative_residual'] > 0.5
    assert source_plus_constant_fit['relative_residual'] > 0.4

    result = dict(
        passed=True,
        protocol=protocol,
        controls=dict(
            points=len(controls),
            values=[dict(x1=x1, x2=x2,
                         B21=[int(value) for value in values[row]])
                    for row, (x1, x2) in enumerate(controls)],
            internal_baseline=[int(value) for value in baseline]),
        sourced_family=dict(
            free_parameters=symbols,
            relation_count=len(expressions),
            response_matrix_shape=list(family_matrix.shape),
            response_matrix_rank=source_rank,
            response_matrix_rank_tolerance=1e-12),
        shapes=dict(
            target_4d_GB4=[float(value) for value in target],
            B21_5_after_baseline=[float(value) for value in B5],
            B21_5_expected='192*(x1^2+x2^2)',
            GB4_expected='8*x1*x2'),
        fits=dict(
            sourced_family=source_fit,
            sourced_family_plus_constant=source_plus_constant_fit),
        decision=dict(
            sourced_offshell_density_span_fails=True,
            sourced_family_rank=source_rank,
            sourced_family_relative_residual=source_fit['relative_residual'],
            sourced_family_plus_constant_relative_residual=
                source_plus_constant_fit['relative_residual'],
            implication='The complete published linear-in-F coefficient family has only two independent external density directions on this off-shell product control and cannot reproduce the 4D Gauss-Bonnet cross-shape. The mixed B21[5] direction is a sum of square curvatures, not the Gauss-Bonnet product shape. This is a density-shape boundary; omitted O(F^2), DF, metric-variation, field-redefinition and global compactification effects remain open.'),
        caveats=[
            'The product is an off-shell local tensor control, not a solution of the corrected 11D equations.',
            'Subtracting the internal-only baseline removes a reference contribution but does not perform metric variation.',
            'The sourced Noether family is incomplete at O(F^2) and in DF sectors.',
            'No complete action, black-hole solution, new physics or theory of everything is established.'],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, FAMILY_PROTOCOL)},
        numpy=np.__version__,
        sympy=sp.__version__,
        scope='Off-shell S2 x S2 x S4 x T3 density-shape control for the sourced partial R3F2 family.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()

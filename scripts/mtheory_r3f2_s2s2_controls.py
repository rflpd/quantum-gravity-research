"""Exact product inventory for the partial R3F2 basis on S2 x S2 x T3."""
import argparse
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/mtheory-r3f2-s2s2-v1/report.json'
PROTOCOL = ROOT / 'docs/mtheory_r3f2_s2s2_protocol.json'
SOURCE = ROOT / 'scripts/mtheory_r3f2_basis_controls.py'

import sys
sys.path.insert(0, str(ROOT / 'scripts'))
from mtheory_r3f2_basis_controls import FORMULAS, contract  # noqa: E402


MONOMIALS = [
    (3, 0, 0), (2, 1, 0), (2, 0, 1), (1, 2, 0), (1, 1, 1),
    (1, 0, 2), (0, 3, 0), (0, 2, 1), (0, 1, 2), (0, 0, 3)]
CONTROLS = [
    (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, -1, 0),
    (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1), (1, 1, 1)]


def riemann_entries(x, y1, y2):
    entries = []
    for a, b, c, d in itertools.product(range(11), repeat=4):
        if all(index < 4 for index in (a, b, c, d)):
            curvature = x
        elif all(4 <= index < 6 for index in (a, b, c, d)):
            curvature = y1
        elif all(6 <= index < 8 for index in (a, b, c, d)):
            curvature = y2
        else:
            curvature = 0
        value = curvature * ((a == c) * (b == d) - (a == d) * (b == c))
        if value:
            entries.append(((a, b, c, d), int(value)))
    return entries


def flux_entries():
    entries = []
    for permutation in itertools.permutations(range(4)):
        inversions = sum(
            permutation[i] > permutation[j]
            for i in range(4) for j in range(i + 1, 4))
        entries.append((tuple(4 + permutation[i] for i in range(4)),
                        (-1) ** inversions))
    return entries


def solve_exact(matrix, values):
    """Solve the square interpolation system with exact rational arithmetic."""
    size = len(values)
    augmented = [
        [Fraction(value) for value in row] + [Fraction(value)]
        for row, value in zip(matrix, values)]
    for column in range(size):
        pivot = next(index for index in range(column, size)
                     if augmented[index][column])
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        scale = augmented[column][column]
        augmented[column] = [value / scale for value in augmented[column]]
        for index in range(size):
            if index == column or not augmented[index][column]:
                continue
            scale = augmented[index][column]
            augmented[index] = [left - scale * right
                                for left, right in zip(augmented[index],
                                                       augmented[column])]
    return [row[-1] for row in augmented]


def polynomial_coefficients(values, controls):
    matrix = [[x ** a * y1 ** b * y2 ** c
               for a, b, c in MONOMIALS]
              for x, y1, y2 in controls]
    coefficients = []
    for term_values in values:
        coefficients.append(solve_exact(matrix, term_values))
    return coefficients


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    assert len(FORMULAS) == 30
    flux = flux_entries()
    values = [
        [contract(formula, riemann_entries(*control), flux)
         for formula in FORMULAS]
        for control in CONTROLS]
    by_term = [list(column) for column in zip(*values)]
    coefficients = polynomial_coefficients(by_term, CONTROLS)

    def nonzero_terms(term_coefficients):
        return [
            dict(monomial='X^%d Y1^%d Y2^%d f^2' % monomial,
                 coefficient=str(value))
            for monomial, value in zip(MONOMIALS, term_coefficients)
            if value]

    polynomial_rows = [
        dict(index=index + 1, coefficients=nonzero_terms(term_coefficients))
        for index, term_coefficients in enumerate(coefficients)]
    external_support = [
        index + 1 for index, term_coefficients in enumerate(coefficients)
        if any(value and monomial[0] > 0
               for monomial, value in zip(MONOMIALS, term_coefficients))]
    external_monomials = sorted({
        'X^%d Y1^%d Y2^%d f^2' % monomial
        for term_coefficients in coefficients
        for monomial, value in zip(MONOMIALS, term_coefficients)
        if value and monomial[0] > 0})
    assert external_support == [5, 29, 30]
    assert external_monomials == [
        'X^2 Y1^0 Y2^1 f^2', 'X^2 Y1^1 Y2^0 f^2', 'X^3 Y1^0 Y2^0 f^2']
    assert coefficients[4][0] == 0
    assert coefficients[4][1] == 192
    assert coefficients[4][2] == 192
    assert coefficients[28][0] == 1152
    assert coefficients[29][0] == 576
    result = dict(
        passed=True,
        protocol=protocol,
        basis=dict(term_count=len(FORMULAS), all_labels_pairwise_contracted=True),
        support=dict(
            flux_entries=len(flux),
            interpolation_matrix_rank=len(MONOMIALS),
            external_term_indices_1_based=external_support,
            external_monomials=external_monomials),
        controls={
            'X=%s,Y1=%s,Y2=%s' % control: row
            for control, row in zip(CONTROLS, values)},
        polynomial_coefficients=dict(
            monomials=['X^3 f^2', 'X^2 Y1 f^2', 'X^2 Y2 f^2',
                       'X Y1^2 f^2', 'X Y1 Y2 f^2', 'X Y2^2 f^2',
                       'Y1^3 f^2', 'Y1^2 Y2 f^2', 'Y1 Y2^2 f^2',
                       'Y2^3 f^2'],
            by_B21=polynomial_rows),
        reduction=dict(
            B21_5='192 X^2 (Y1+Y2) f^2 + internal-only terms',
            B21_29='1152 X^3 f^2 + internal-only terms',
            B21_30='576 X^3 f^2',
            external_shape_families=['X^3 f^2', 'X^2 (Y1+Y2) f^2'],
            no_external_XY1Y2_term=True,
            no_external_XY1_squared_or_XY2_squared_terms=True),
        decision=dict(
            published_basis_replayed=True,
            two_curvature_factors_add_new_external_shape=False,
            partial_external_shape_span_remains_two_dimensional=True,
            implication='On this S2 x S2 x T3 control, adding an independent internal curvature does not create an X Y1 Y2 or X Y_i^2 external shape in the published partial R3F2 basis; the missing completion remains the route for additional source directions.'),
        caveats=[
            'This is an exact local product contraction, not a compactification solution.',
            'The S2 x S2 flux normalization is not identified with the S4 normalization.',
            'Metric variation, flux quantization, source backreaction and the missing supersymmetric coefficients are absent.',
            'No new physics, black-hole solution or theory of everything is established.'],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, SOURCE)},
        scope='Exact S2 x S2 x T3 local inventory of the partial R3F2 basis; no dynamical equation.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()

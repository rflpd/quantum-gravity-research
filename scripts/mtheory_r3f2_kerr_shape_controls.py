"""Inventory the partial R3F2 basis on Kerr times internal harmonic flux."""
import argparse
import hashlib
import itertools
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/mtheory-r3f2-kerr-shapes-v1/report.json'
PROTOCOL = ROOT / 'docs/mtheory_r3f2_kerr_shape_protocol.json'
BASIS_SOURCE = ROOT / 'scripts/mtheory_r3f2_basis_controls.py'
JET_SOURCE = ROOT / 'scripts/mtheory_kerr_radion_jet_controls.py'
KERR_SOURCE = ROOT / 'scripts/sgb_kerr_source.py'
sys.path.insert(0, str(ROOT / 'scripts'))
from mtheory_r3f2_basis_controls import FORMULAS, TOKEN  # noqa: E402
from mtheory_kerr_radion_jet_controls import extended_gb  # noqa: E402
from sgb_kerr_source import metric_function  # noqa: E402


def sparse_entries(tensor, tolerance=1e-12):
    return [(index, float(tensor[index]))
            for index in np.ndindex(tensor.shape)
            if abs(tensor[index]) > tolerance]


def diagonal_contract(formula, riemann, flux, diagonal):
    factors = [(labels, riemann if kind == 'R' else flux)
               for kind, labels in TOKEN.findall(formula)]
    counts = {}
    for labels, _ in factors:
        for label in labels:
            counts[label] = counts.get(label, 0) + 1
    assert all(count == 2 for count in counts.values())
    pair_labels = list(counts)
    assignment = {}

    def recurse(remaining, value=1.0):
        if not remaining:
            metric = 1.0
            for label in pair_labels:
                metric *= diagonal[assignment[label]]
            return value * metric
        selected = max(
            range(len(remaining)),
            key=lambda index: (
                sum(label in assignment for label in remaining[index][0]),
                -len(remaining[index][1])))
        labels, support = remaining[selected]
        rest = remaining[:selected] + remaining[selected + 1:]
        total = 0.0
        for indices, factor_value in support:
            updates = []
            compatible = True
            for label, index in zip(labels, indices):
                if label in assignment and assignment[label] != index:
                    compatible = False
                    break
                if label not in assignment:
                    assignment[label] = index
                    updates.append(label)
            if compatible:
                total += recurse(rest, value * factor_value)
            for label in updates:
                del assignment[label]
        return total

    return float(recurse(factors))


def flux_tensor():
    flux = np.zeros((11,) * 4)
    for permutation in itertools.permutations(range(4)):
        inversions = sum(
            permutation[i] > permutation[j]
            for i in range(4) for j in range(i + 1, 4))
        flux[tuple(4 + permutation[i] for i in range(4))] = (-1) ** inversions
    return flux


def product_riemann(x, y):
    riemann = np.zeros((11,) * 4)
    for a, b, c, d in itertools.product(range(11), repeat=4):
        if all(index < 4 for index in (a, b, c, d)):
            curvature = x
        elif all(4 <= index < 8 for index in (a, b, c, d)):
            curvature = y
        else:
            curvature = 0.0
        riemann[a, b, c, d] = curvature * (
            (a == c) * (b == d) - (a == d) * (b == c))
    return riemann


def evaluate_basis(riemann, flux, diagonal):
    riemann_support = sparse_entries(riemann)
    flux_support = sparse_entries(flux)
    return [diagonal_contract(formula, riemann_support, flux_support, diagonal)
            for formula in FORMULAS]


def exact_product_checks():
    diagonal = np.ones(11)
    flat = [round(value) for value in evaluate_basis(
        product_riemann(1, 0), flux_tensor(), diagonal)]
    curved = [round(value) for value in evaluate_basis(
        product_riemann(1, 1), flux_tensor(), diagonal)]
    expected_flat = {29: 1152, 30: 576}
    expected_curved = {
        1: 192, 2: 96, 3: 96, 4: 288, 5: 2304, 6: -192,
        7: 96, 8: -96, 9: -48, 10: 48, 11: -96, 12: 144,
        13: 192, 14: 96, 15: 192, 16: 96, 17: -96, 18: 96,
        19: 48, 20: 72, 22: -48, 23: -24, 24: 120, 25: 96,
        26: 432, 27: 72, 28: 144, 29: 2304, 30: 1152}
    assert {index + 1: value for index, value in enumerate(flat) if value} == expected_flat
    assert {index + 1: value for index, value in enumerate(curved) if value} == expected_curved
    return dict(flat_nonzero={str(key): value for key, value in expected_flat.items()},
                curved_nonzero={str(key): value
                                for key, value in expected_curved.items()})


def kerr_frame_geometry(fn, spin, radius, cosine, s4_curvature):
    _, _, _, metric, _, _, lowered = extended_gb(
        fn, spin, radius, cosine, {}, b=0.0, zero_scalar=True,
        return_geometry=True)
    external_metric = metric[:4, :4]
    eigenvalues, eigenvectors = np.linalg.eigh(external_metric)
    assert (eigenvalues < 0).sum() == 1
    assert (eigenvalues > 0).sum() == 3
    coframe = np.diag(np.sqrt(np.abs(eigenvalues))) @ eigenvectors.T
    frame_vectors = np.linalg.inv(coframe)
    external = np.einsum(
        'ma,nb,pc,qd,mnpq->abcd', frame_vectors, frame_vectors,
        frame_vectors, frame_vectors, lowered[:4, :4, :4, :4],
        optimize='greedy')
    riemann = np.zeros((11,) * 4)
    riemann[:4, :4, :4, :4] = external
    for a, b, c, d in itertools.product(range(4, 8), repeat=4):
        riemann[a, b, c, d] = s4_curvature * (
            (a == c) * (b == d) - (a == d) * (b == c))
    diagonal = np.r_[np.sign(eigenvalues), np.ones(7)]
    return riemann, diagonal


def matrix_rank(matrix):
    singular = np.linalg.svd(matrix, compute_uv=False)
    if not len(singular) or singular[0] == 0:
        return 0, singular.tolist()
    tolerance = max(matrix.shape) * np.finfo(float).eps * singular[0]
    return int(np.sum(singular > tolerance)), [round(float(value), 12)
                                               for value in singular]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    assert len(FORMULAS) == 30
    exact = exact_product_checks()
    fn = metric_function()
    spin = 0.85
    r_plus = 1 + np.sqrt(1 - spin * spin)
    probes = [
        (1.2, .2), (2.0, -.6), (5.0, .7), (1.35, -.2), (2.5, .6),
        (4.0, -.7), (1.6, .45), (3.0, -.35), (6.0, .15)]
    flux = flux_tensor()
    rows = []
    flat_matrix = []
    curved_matrix = []
    for factor, cosine in probes:
        radius = factor * r_plus
        flat_riemann, diagonal = kerr_frame_geometry(
            fn, spin, radius, cosine, s4_curvature=0.0)
        curved_riemann, _ = kerr_frame_geometry(
            fn, spin, radius, cosine, s4_curvature=1.0)
        internal_riemann = product_riemann(0, 1)
        flat = evaluate_basis(flat_riemann, flux, diagonal)
        curved = evaluate_basis(curved_riemann, flux, diagonal)
        internal = evaluate_basis(internal_riemann, flux, np.ones(11))
        flat_matrix.append(flat)
        curved_matrix.append(np.array(curved) - np.array(internal))
        rows.append(dict(
            r_over_rplus=factor,
            cosine=cosine,
            radius=radius,
            flat=[round(value, 12) for value in flat],
            curved_minus_internal=[round(value, 12) for value in
                                   np.array(curved) - np.array(internal)]))
    flat_matrix = np.array(flat_matrix)
    curved_matrix = np.array(curved_matrix)
    flat_rank, flat_singular = matrix_rank(flat_matrix)
    curved_rank, curved_singular = matrix_rank(curved_matrix)
    flat_support = [index + 1 for index, value in enumerate(flat_matrix[0])
                    if abs(value) > 1e-10]
    flat_ratio_error = max(
        abs(row[28] - 2 * row[29]) / (abs(row[28]) + 1e-300)
        for row in flat_matrix)
    assert flat_support == [29, 30]
    assert flat_rank == 1
    assert flat_ratio_error < 1e-10
    result = dict(
        passed=True,
        protocol=protocol,
        exact_product_checks=exact,
        control=dict(
            spin=spin,
            r_plus=r_plus,
            points=len(rows),
            internal_flux='F4=f vol(S4), with f=1 in the reported shape values',
            frame='local orthonormal frame from the Lorentzian metric eigendecomposition'),
        rows=rows,
        reduction=dict(
            flat_external_support_1_based=flat_support,
            flat_external_shape_rank=flat_rank,
            flat_B29_to_B30_ratio_error=round(float(flat_ratio_error), 14),
            curved_external_shape_rank=curved_rank,
            flat_singular_values=flat_singular,
            curved_singular_values=curved_singular),
        decision=dict(
            flat_internal_basis_collapses_to_one_kerr_shape=True,
            curved_internal_shape_rank=curved_rank,
            coefficients_still_unresolved=True,
            implication='With flat internal geometry, only B21[29] and B21[30] survive and are one proportional Kerr curvature-cubed shape. Curving S4 creates a larger external shape space after the internal-only baseline is removed, but the partial basis still supplies no physical coefficient prediction.'),
        caveats=[
            'The Kerr metric is used as a fixed external probe; no corrected 11D solution is constructed.',
            'The orthonormal frame is a local numerical frame; the scalar contractions are frame invariant.',
            'Hyakutake determines only part of the R3F2 structure; no coefficients are fitted here.',
            'Metric variation, DF/F2 completion, Chern-Simons terms, flux quantization and global compactification are absent.',
            'No new physics or black-hole solution is established.'],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, BASIS_SOURCE,
                             JET_SOURCE, KERR_SOURCE)},
        numpy=np.__version__,
        scope='Lorentzian Kerr shape inventory for the published partial R3F2 basis; no dynamical field equation.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()

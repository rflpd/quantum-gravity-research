"""Evaluate the partial R3F2 basis on Kerr x S2 x S2 x T3."""
import argparse
import hashlib
import itertools
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/mtheory-r3f2-s2s2-kerr-v1/report.json'
PROTOCOL = ROOT / 'docs/mtheory_r3f2_s2s2_kerr_protocol.json'
BASIS_SOURCE = ROOT / 'scripts/mtheory_r3f2_basis_controls.py'
SHAPE_SOURCE = ROOT / 'scripts/mtheory_r3f2_kerr_shape_controls.py'
JET_SOURCE = ROOT / 'scripts/mtheory_kerr_radion_jet_controls.py'
KERR_SOURCE = ROOT / 'scripts/sgb_kerr_source.py'
sys.path.insert(0, str(ROOT / 'scripts'))
from mtheory_r3f2_basis_controls import FORMULAS, TOKEN  # noqa: E402
from mtheory_r3f2_kerr_shape_controls import (  # noqa: E402
    diagonal_contract, flux_tensor, sparse_entries)
from mtheory_kerr_radion_jet_controls import extended_gb  # noqa: E402
from sgb_kerr_source import metric_function  # noqa: E402


def evaluate_basis(riemann, flux, diagonal):
    riemann_support = sparse_entries(riemann)
    flux_support = sparse_entries(flux)
    return [diagonal_contract(formula, riemann_support, flux_support, diagonal)
            for formula in FORMULAS]


def product_riemann(external, y1, y2):
    riemann = np.zeros((11,) * 4)
    riemann[:4, :4, :4, :4] = external
    for a, b, c, d in itertools.product(range(11), repeat=4):
        if all(4 <= index < 6 for index in (a, b, c, d)):
            curvature = y1
        elif all(6 <= index < 8 for index in (a, b, c, d)):
            curvature = y2
        else:
            continue
        riemann[a, b, c, d] = curvature * (
            (a == c) * (b == d) - (a == d) * (b == c))
    return riemann


def kerr_frame_geometry(fn, spin, radius, cosine):
    gb4, _, _, metric, _, _, lowered = extended_gb(
        fn, spin, radius, cosine, {}, b=0.0, zero_scalar=True,
        return_geometry=True)
    eigenvalues, eigenvectors = np.linalg.eigh(metric[:4, :4])
    assert (eigenvalues < 0).sum() == 1
    assert (eigenvalues > 0).sum() == 3
    coframe = np.diag(np.sqrt(np.abs(eigenvalues))) @ eigenvectors.T
    frame_vectors = np.linalg.inv(coframe)
    external = np.einsum(
        'ma,nb,pc,qd,mnpq->abcd', frame_vectors, frame_vectors,
        frame_vectors, frame_vectors, lowered[:4, :4, :4, :4],
        optimize='greedy')
    diagonal = np.r_[np.sign(eigenvalues), np.ones(7)]
    return gb4, external, diagonal


def matrix_rank(matrix):
    singular = np.linalg.svd(matrix, compute_uv=False)
    if not len(singular) or singular[0] == 0:
        return 0, singular.tolist()
    tolerance = max(matrix.shape) * np.finfo(float).eps * singular[0]
    return int(np.sum(singular > tolerance)), [round(float(value), 12)
                                               for value in singular]


def relative_max(values, scale):
    return float(np.max(np.abs(values)) /
                 (np.max(np.abs(scale)) + 1e-300))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    assert len(FORMULAS) == 30
    fn = metric_function()
    spin = 0.85
    r_plus = 1 + np.sqrt(1 - spin * spin)
    probes = [
        (1.2, .2), (2.0, -.6), (5.0, .7), (1.35, -.2), (2.5, .6),
        (4.0, -.7), (1.6, .45), (3.0, -.35), (6.0, .15)]
    flux = flux_tensor()
    zero_external = np.zeros((4, 4, 4, 4))
    internal_a = np.array(evaluate_basis(
        product_riemann(zero_external, 1.0, 0.0), flux, np.ones(11)))
    internal_b = np.array(evaluate_basis(
        product_riemann(zero_external, 0.0, 1.0), flux, np.ones(11)))
    internal_both = np.array(evaluate_basis(
        product_riemann(zero_external, 1.0, 1.0), flux, np.ones(11)))
    rows = []
    flat_matrix = []
    mixed_a_matrix = []
    mixed_b_matrix = []
    mixed_both_matrix = []
    for factor, cosine in probes:
        radius = factor * r_plus
        gb4, external, diagonal = kerr_frame_geometry(
            fn, spin, radius, cosine)
        flat = np.array(evaluate_basis(
            product_riemann(external, 0.0, 0.0), flux, diagonal))
        mixed_a = np.array(evaluate_basis(
            product_riemann(external, 1.0, 0.0), flux, diagonal)) - internal_a
        mixed_b = np.array(evaluate_basis(
            product_riemann(external, 0.0, 1.0), flux, diagonal)) - internal_b
        mixed_both = np.array(evaluate_basis(
            product_riemann(external, 1.0, 1.0), flux, diagonal)) - internal_both
        flat_matrix.append(flat)
        mixed_a_matrix.append(mixed_a)
        mixed_b_matrix.append(mixed_b)
        mixed_both_matrix.append(mixed_both)
        rows.append(dict(
            r_over_rplus=factor,
            cosine=cosine,
            radius=radius,
            gb4=round(float(gb4), 15),
            flat_B29=round(float(flat[28]), 15),
            flat_B30=round(float(flat[29]), 15),
            mixed_a_B5=round(float(mixed_a[4]), 15),
            mixed_b_B5=round(float(mixed_b[4]), 15),
            mixed_both_B5=round(float(mixed_both[4]), 15),
            mixed_a_B29=round(float(mixed_a[28]), 15),
            mixed_b_B29=round(float(mixed_b[28]), 15),
            mixed_both_B29=round(float(mixed_both[28]), 15)))
    flat_matrix = np.array(flat_matrix)
    mixed_a_matrix = np.array(mixed_a_matrix)
    mixed_b_matrix = np.array(mixed_b_matrix)
    mixed_both_matrix = np.array(mixed_both_matrix)
    flat_rank, flat_singular = matrix_rank(flat_matrix)
    curved_rank, curved_singular = matrix_rank(
        np.column_stack([mixed_a_matrix, mixed_b_matrix]))
    flat_ratio_error = max(
        abs(row[28] - 2 * row[29]) / (abs(row[28]) + 1e-300)
        for row in flat_matrix)
    exchange_error = relative_max(mixed_a_matrix - mixed_b_matrix,
                                  mixed_a_matrix)
    # Every mixed row contains the same flat X^3 f^2 piece. Compare only the
    # curvature-induced increments so that the flat baseline is not counted
    # twice in the joint-control additivity test.
    a_increment = mixed_a_matrix - flat_matrix
    b_increment = mixed_b_matrix - flat_matrix
    both_increment = mixed_both_matrix - flat_matrix
    additivity_error = relative_max(
        both_increment - a_increment - b_increment, both_increment)
    supports = {
        name: [index + 1 for index, value in enumerate(matrix[0])
               if abs(value) > 1e-10]
        for name, matrix in (
            ('mixed_a', mixed_a_matrix), ('mixed_b', mixed_b_matrix),
            ('mixed_both', mixed_both_matrix))}
    assert flat_rank == 1
    assert flat_ratio_error < 1e-10
    assert curved_rank == 2
    assert exchange_error < 1e-12
    assert additivity_error < 1e-12
    extra_joint_support = sorted(set(supports['mixed_both'])
                                 - set(supports['mixed_a']))
    result = dict(
        passed=True,
        protocol=protocol,
        control=dict(
            spin=spin,
            r_plus=r_plus,
            points=len(rows),
            internal_flux='F4=f vol(S2) wedge vol(S2), f=1 in reported values',
            frame='local orthonormal frame from the Lorentzian metric eigendecomposition'),
        rows=rows,
        reduction=dict(
            flat_external_shape_rank=flat_rank,
            flat_B29_to_B30_ratio_error=round(float(flat_ratio_error), 14),
            curved_external_shape_rank=curved_rank,
            mixed_support_1_based=supports,
            Y1_Y2_exchange_relative_error=exchange_error,
            curvature_increment_additivity_relative_error=additivity_error,
            joint_extra_support_1_based=extra_joint_support,
            flat_singular_values=flat_singular,
            curved_singular_values=curved_singular),
        decision=dict(
            flat_internal_basis_collapses_to_one_kerr_shape=True,
            two_curvature_external_shape_rank=curved_rank,
            no_new_external_shape_beyond_B5_B29_B30=not extra_joint_support,
            joint_control_is_additive=additivity_error < 1e-12,
            coefficients_still_unresolved=True,
            implication='The two single-curvature S2 controls are exchange-symmetric. After removing the common flat Kerr baseline, the joint curvature control is additive and supplies no third external shape in this partial basis.'),
        caveats=[
            'The Kerr metric is a fixed external probe; no corrected 11D solution is constructed.',
            'The S2 x S2 flux normalization is not identified with the S4 normalization.',
            'Hyakutake determines only part of the R3F2 structure; no coefficients are fitted.',
            'Metric variation, DF/F2 completion, Chern-Simons terms, flux quantization and global compactification are absent.',
            'No new physics or black-hole solution is established.'],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, BASIS_SOURCE,
                             SHAPE_SOURCE, JET_SOURCE, KERR_SOURCE)},
        numpy=np.__version__,
        scope='Lorentzian Kerr S2 x S2 x T3 shape inventory for the partial R3F2 basis; no dynamical field equation.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()

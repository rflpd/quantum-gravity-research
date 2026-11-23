"""Directly compare the partial R3F2 shape span with Kerr GB4."""
import argparse
import hashlib
import itertools
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/mtheory-r3f2-gb-shape-match-v1/report.json'
PROTOCOL = ROOT / 'docs/mtheory_r3f2_gb_shape_match_protocol.json'
BASIS_SOURCE = ROOT / 'scripts/mtheory_r3f2_basis_controls.py'
SHAPE_SOURCE = ROOT / 'scripts/mtheory_r3f2_kerr_shape_controls.py'
JET_SOURCE = ROOT / 'scripts/mtheory_kerr_radion_jet_controls.py'
KERR_SOURCE = ROOT / 'scripts/sgb_kerr_source.py'
sys.path.insert(0, str(ROOT / 'scripts'))
from mtheory_r3f2_basis_controls import FORMULAS  # noqa: E402
from mtheory_r3f2_kerr_shape_controls import (  # noqa: E402
    diagonal_contract,
    evaluate_basis,
    flux_tensor,
    product_riemann,
    sparse_entries,
)
from mtheory_kerr_radion_jet_controls import extended_gb  # noqa: E402
from sgb_kerr_source import metric_function  # noqa: E402


def external_frame(lowered, metric):
    eigenvalues, eigenvectors = np.linalg.eigh(metric[:4, :4])
    assert (eigenvalues < 0).sum() == 1
    assert (eigenvalues > 0).sum() == 3
    coframe = np.diag(np.sqrt(np.abs(eigenvalues))) @ eigenvectors.T
    frame_vectors = np.linalg.inv(coframe)
    external = np.einsum(
        'ma,nb,pc,qd,mnpq->abcd', frame_vectors, frame_vectors,
        frame_vectors, frame_vectors, lowered[:4, :4, :4, :4],
        optimize='greedy')
    return external, np.r_[np.sign(eigenvalues), np.ones(7)]


def product_with_external(external, s4_curvature):
    riemann = np.zeros((11,) * 4)
    riemann[:4, :4, :4, :4] = external
    for a, b, c, d in itertools.product(range(4, 8), repeat=4):
        riemann[a, b, c, d] = s4_curvature * (
            (a == c) * (b == d) - (a == d) * (b == c))
    return riemann


def fit_shape(columns, target):
    design = np.column_stack(columns)
    solution, _, rank, singular = np.linalg.lstsq(design, target, rcond=None)
    residual = design @ solution - target
    return dict(
        coefficients=[float(value) for value in solution],
        rank=int(rank),
        singular_values=[float(value) for value in singular],
        residual_l2=float(np.linalg.norm(residual)),
        residual_max=float(np.max(np.abs(residual))),
        relative_residual=float(np.linalg.norm(residual)
                                / (np.linalg.norm(target) + 1e-300)))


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
    internal = evaluate_basis(product_riemann(0, 1), flux, np.ones(11))
    rows = []
    flat_b29 = []
    flat_b30 = []
    mixed_b5 = []
    mixed_b29 = []
    gb4_values = []
    for factor, cosine in probes:
        radius = factor * r_plus
        gb4, _, _, metric, _, _, lowered = extended_gb(
            fn, spin, radius, cosine, {}, b=0.0, zero_scalar=True,
            return_geometry=True)
        external, diagonal = external_frame(lowered, metric)
        flat = evaluate_basis(product_with_external(external, 0.0), flux,
                              diagonal)
        curved = evaluate_basis(product_with_external(external, 1.0), flux,
                                diagonal)
        mixed = np.array(curved) - np.array(internal)
        flat_b29.append(flat[28])
        flat_b30.append(flat[29])
        mixed_b5.append(mixed[4])
        mixed_b29.append(mixed[28])
        gb4_values.append(gb4)
        rows.append(dict(
            r_over_rplus=factor,
            cosine=cosine,
            radius=radius,
            gb4=round(float(gb4), 15),
            flat_B29=round(float(flat[28]), 15),
            flat_B30=round(float(flat[29]), 15),
            mixed_B5=round(float(mixed[4]), 15),
            mixed_B29=round(float(mixed[28]), 15),
            mixed_B30=round(float(mixed[29]), 15),
            mixed_B5_over_GB4=round(float(mixed[4] / gb4), 13)))
    flat_b29 = np.array(flat_b29)
    flat_b30 = np.array(flat_b30)
    mixed_b5 = np.array(mixed_b5)
    mixed_b29 = np.array(mixed_b29)
    gb4_values = np.array(gb4_values)
    ratio_error = mixed_b5 - 48 * gb4_values
    target = -7 * gb4_values
    curved_fit = fit_shape([mixed_b5, mixed_b29, np.ones(len(rows))], target)
    flat_fit = fit_shape([flat_b29, np.ones(len(rows))], target)
    flat_ratio_error = np.max(np.abs(flat_b29 - 2 * flat_b30)
                              / (np.abs(flat_b29) + 1e-300))
    assert np.max(np.abs(ratio_error) / (48 * np.abs(gb4_values))) < 1e-9
    assert curved_fit['rank'] == 3
    assert curved_fit['relative_residual'] < 1e-10
    assert abs(curved_fit['coefficients'][0] + 7 / 48) < 1e-10
    assert abs(curved_fit['coefficients'][1]) < 1e-10
    assert abs(curved_fit['coefficients'][2]) < 1e-10
    assert flat_fit['relative_residual'] > 0.1
    result = dict(
        passed=True,
        protocol=protocol,
        control=dict(
            spin=spin,
            r_plus=r_plus,
            points=len(rows),
            flux='F4=f vol(S4), f=1',
            internal_curvature='S4 curvature Y=1; T3 flat',
            target_equation='7*GB4 + c5*B21[5] + c29*B21[29] + C = 0'),
        rows=rows,
        exact_shape=dict(
            mixed_B21_5_over_GB4=48.0,
            maximum_relative_error=float(np.max(
                np.abs(ratio_error) / (48 * np.abs(gb4_values)))),
            flat_B29_to_B30_ratio=2.0,
            flat_B29_to_B30_max_relative_error=float(flat_ratio_error)),
        over_permissive_fits=dict(
            curved_S4=curved_fit,
            flat_internal=flat_fit),
        decision=dict(
            mixed_B21_5_matches_external_GB4=True,
            match_factor='B21[5]=48*K*f^2*GB4 to the recorded numerical replay tolerance on this Ricci-flat Kerr x S4 x T3 control',
            arbitrary_shape_cancellation_exists=True,
            flat_internal_shape_rescue_not_exact=True,
            coefficients_still_unresolved=True,
            implication='The curved-internal partial R3F2 basis contains a shape exactly aligned with the external Kerr Gauss-Bonnet invariant. This makes a coefficient-level rescue possible in this restricted shape test, but does not establish that the required coefficient exists in the complete supersymmetric action or that the metric equations are solved.'),
        caveats=[
            'The proportionality is a high-precision tensor-shape match on fixed Ricci-flat Kerr probes, not a derived 11D field equation.',
            'The S4 curvature and flux are local control parameters; flux quantization and global compactification are absent.',
            'The fit is deliberately over-permissive and uses arbitrary shape coefficients plus a constant.',
            'The partial R3F2 coefficients, DF/F2 completion and metric variation remain unavailable.',
            'No new physics or corrected black-hole solution is established.'],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, BASIS_SOURCE,
                             SHAPE_SOURCE, JET_SOURCE, KERR_SOURCE)},
        numpy=np.__version__,
        scope='Direct R3F2-to-GB4 shape comparison on fixed Kerr probes; no dynamical 11D equation.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()

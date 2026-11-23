"""Apply the sourced Noether family to the R3F2 internal-shape gate."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/mtheory-r3f2-noether-shape-v1/report.json'
PROTOCOL = ROOT / 'docs/mtheory_r3f2_noether_shape_protocol.json'
SHAPE_REPORT = ROOT / 'data/derived/mtheory-r3f2-gb-shape-match-v1/report.json'
FAMILY_REPORT = ROOT / 'data/derived/mtheory-r3f2-noether-family-v1/report.json'


def fit(design, target):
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
    shape = json.loads(SHAPE_REPORT.read_text())
    family = json.loads(FAMILY_REPORT.read_text())
    assert shape['passed'] and family['passed']
    rows = shape['rows']
    b5 = np.array([row['mixed_B5'] for row in rows], dtype=float)
    b29 = np.array([row['mixed_B29'] for row in rows], dtype=float)
    b30 = np.array([row['mixed_B30'] for row in rows], dtype=float)
    target = 10.0 * (7.0 / 144.0) * b5
    sourced_shape = -0.5 * b29 + b30
    sourced_shape_fit = fit(np.column_stack((sourced_shape,
                                              np.ones(len(rows)))), target)
    legal_fit = fit(np.ones((len(rows), 1)), target)
    over_permissive_fit = fit(np.column_stack((8.0 * b29,
                                                np.ones(len(rows)))), target)
    assert np.max(np.abs(sourced_shape)) < 1e-12
    assert legal_fit['rank'] == 1
    assert legal_fit['relative_residual'] > 0.8
    assert over_permissive_fit['relative_residual'] < 0.2
    result = dict(
        passed=True,
        protocol=protocol,
        sourced_family=dict(
            coefficient_relations=family['sourced_coefficient_family']['external_relations_used'],
            maximum_allowed_cubic_shape=float(np.max(np.abs(sourced_shape))),
            legal_shape_basis='constant only'),
        target=dict(
            definition='10*(7/144)*B21[5]',
            points=len(rows)),
        fits=dict(
            sourced_legal=legal_fit,
            over_permissive_comparison=over_permissive_fit,
            sourced_zero_shape_diagnostic=sourced_shape_fit),
        decision=dict(
            sourced_partial_shape_gate_fails=True,
            sourced_relative_residual=legal_fit['relative_residual'],
            over_permissive_relative_residual=over_permissive_fit['relative_residual'],
            B29_rescue_is_not_sourced=True,
            implication='After imposing the published linear-in-F Noether relations, the partial radion-matched R3F2 rescue cannot use an independent B21[29] shape. A constant-only fit leaves an 86.94% relative shape residual on the nine Kerr probes; the O(F^2), DF and metric-variation completion must be included before interpreting the result dynamically.'),
        caveats=[
            'The radion ratio is conditional on the fixed-coordinate S4 x T3 product control.',
            'The Noether family is incomplete at O(F^2) and in DF sectors.',
            'The constant-only fit is a restricted diagnostic, not a physical coefficient determination.',
            'No new physics, black-hole solution or theory of everything is established.'],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, SHAPE_REPORT,
                             FAMILY_REPORT)},
        numpy=np.__version__,
        scope='Sourced linear-in-F Noether shape gate for the partial R3F2 product rescue.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()

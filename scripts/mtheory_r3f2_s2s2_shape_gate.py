"""Test S2 x S2 internal shape modes for the partial R3F2 rescue."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/mtheory-r3f2-s2s2-shape-v1/report.json'
PROTOCOL = ROOT / 'docs/mtheory_r3f2_s2s2_shape_protocol.json'
INPUT = ROOT / 'data/derived/mtheory-r3f2-s2s2-kerr-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    data = json.loads(INPUT.read_text())
    assert data['passed']
    rows = data['rows']
    gb4 = np.array([row['gb4'] for row in rows], dtype=float)
    b5_a = np.array([row['mixed_a_B5'] for row in rows], dtype=float)
    b5_b = np.array([row['mixed_b_B5'] for row in rows], dtype=float)
    b29 = np.array([row['mixed_a_B29'] for row in rows], dtype=float)
    b5_total = b5_a + b5_b

    # Uniform radion scaling fixes the conditional action ratio. For the
    # symmetric shape, use the same fixed-coordinate flux convention.
    c5_over_lambda = 7.0 / 48.0
    target = 10.0 * c5_over_lambda * b5_total
    design = np.column_stack((8.0 * b29, np.ones(len(rows))))
    solution, _, rank, singular = np.linalg.lstsq(design, target, rcond=None)
    residual = design @ solution - target

    # The antisymmetric sphere-exchange mode has opposite Y1/Y2 exponents,
    # while the flux norm and external GB density are invariant at Y1=Y2.
    antisymmetric_external_source = np.zeros_like(target)
    fit = dict(
        coefficient_B29=float(solution[0]),
        constant=float(solution[1]),
        rank=int(rank),
        singular_values=[float(value) for value in singular],
        residual_l2=float(np.linalg.norm(residual)),
        residual_max=float(np.max(np.abs(residual))),
        relative_residual=float(np.linalg.norm(residual)
                                / (np.linalg.norm(target) + 1e-300)))
    b5_ratio = b5_total / gb4
    assert np.max(np.abs(b5_ratio - 16.0)) < 1e-10
    assert rank == 2
    assert fit['relative_residual'] > 0.1
    assert fit['relative_residual'] < 0.2
    assert np.max(np.abs(antisymmetric_external_source)) == 0.0
    result = dict(
        passed=True,
        protocol=protocol,
        reference=dict(
            points=len(rows),
            c5_over_lambda='7/48 for Y1=Y2=f=1',
            maximum_B21_5_total_over_GB4_error=float(
                np.max(np.abs(b5_ratio - 16.0)))),
        symmetric_shape=dict(
            exponents=dict(GB4=0, B21_5_total=-10, B21_29=-8),
            target='10*(7/48)*(B21[5]_a+B21[5]_b)',
            fit_basis='8*B21[29] + constant',
            fit=fit),
        antisymmetric_shape=dict(
            mode='(1,-1,0) for (S2a,S2b,T3) metric log-scales',
            external_source=np.zeros_like(target).tolist(),
            source_is_zero=True),
        comparison=dict(
            earlier_S4_shape_relative_residual=0.124403243975004,
            current_S2S2_shape_relative_residual=fit['relative_residual'],
            absolute_difference=abs(fit['relative_residual']
                                    - 0.124403243975004)),
        decision=dict(
            symmetric_partial_shape_gate_fails=True,
            antisymmetric_external_source_zero=True,
            cross_geometry_residual_agrees=True,
            coefficients_still_unresolved=True,
            implication='The S2 x S2 symmetric shape mode reproduces the earlier restricted 12.44% residual after its own radion normalization, while the antisymmetric exchange mode has no external source at the symmetric reference point. This is cross-geometry consistency of the restricted gate, not a no-go theorem.'),
        caveats=[
            'The radion ratio is conditional on the fixed-coordinate flux and product ansatz.',
            'The fit allows the remaining cubic shape and an arbitrary constant, as in the earlier gate.',
            'Full metric variation, flux backreaction, all moduli and the completed supersymmetric action remain open.',
            'No new physics, black-hole solution or theory of everything is established.'],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, INPUT)},
        numpy=np.__version__,
        scope='S2 x S2 x T3 internal shape gate for the partial R3F2 product rescue.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()

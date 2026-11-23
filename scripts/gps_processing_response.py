"""Synthetic clock-network response audit, not a calibrated JPL pipeline."""

import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def calculate():
    # Rows: three links to reference R, then the same satellites to ground H.
    # Clock convention for each row: satellite bias minus receiver bias.
    design = np.zeros((6, 4))
    design[:3, :3] = np.eye(3)
    design[3:, :3] = np.eye(3)
    design[3:, 3] = -1
    inverse = np.linalg.pinv(design)
    projector = design @ inverse
    equal = np.full(6, 0.09)
    # Arbitrary delays in seconds, not orbital geometry or observed values.
    unequal = np.array([0.08, 0.09, 0.10, 0.07, 0.11, 0.08])
    equal_fit, unequal_fit = inverse @ equal, inverse @ unequal
    expected_ground = np.mean(unequal[:3] - unequal[3:])
    np.testing.assert_allclose(equal_fit, [0.09, 0.09, 0.09, 0], atol=1e-15)
    np.testing.assert_allclose(unequal_fit[3], expected_ground, atol=1e-15)
    np.testing.assert_allclose(projector @ projector, projector, atol=1e-15)
    residual = unequal - design @ unequal_fit
    np.testing.assert_allclose(design.T @ residual, 0, atol=1e-15)
    # A physical edge pattern exactly equivalent to a clock change is absorbed.
    clock_change = np.array([0.1, -0.2, 0.3, 0.4])
    np.testing.assert_allclose(inverse @ (design @ clock_change), clock_change, atol=1e-15)
    # Same edge perturbations, altered illustrative observation weights.
    weights = np.array([1., 2., 3., 3., 2., 1.])
    root = np.sqrt(weights)
    weighted_fit = np.linalg.lstsq(root[:, None]*design, root*unequal, rcond=None)[0]
    if abs(weighted_fit[3] - unequal_fit[3]) < 1e-6:
        raise AssertionError('Control should expose weight-dependent response')
    return {
        'scope': 'Synthetic linear clock-only network, no empirical inference',
        'design': design.tolist(), 'rank': int(np.linalg.matrix_rank(design)),
        'equal_edge_response_seconds': equal.tolist(),
        'equal_fitted_clock_response_seconds': equal_fit.tolist(),
        'unequal_edge_response_seconds': unequal.tolist(),
        'unequal_fitted_clock_response_seconds': unequal_fit.tolist(),
        'unequal_weighted_fitted_clock_response_seconds': weighted_fit.tolist(),
        'unequal_residual_seconds': residual.tolist(),
        'checks': ['equal-link ground null', 'unequal-link analytic ground response',
                   'projector idempotence', 'residual orthogonality',
                   'clock-degenerate edge injection recovery', 'weight dependence'],
    }


if __name__ == '__main__':
    result = calculate()
    result['script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    out = ROOT / 'data/derived/gps-processing-response-v1'
    out.mkdir(exist_ok=False)
    (out / 'checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))

"""Identifiability of the published equal-response GPS approximation."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.linalg import solve_triangular


def main():
    root = Path(__file__).resolve().parents[1]
    source = root/'data/derived/gps-clock-replay-v1/descriptive.npz'
    receipt_path = source.with_name('checks.json')
    receipt = json.loads(receipt_path.read_text())
    assert hashlib.sha256(source.read_bytes()).hexdigest() == receipt['array_sha256']
    with np.load(source) as arrays:
        covariance = arrays['frequency_covariance']
        weights = arrays['weights']
    # Normalize units only; this sample covariance is NOT a spectral noise model.
    covariance = covariance/np.max(np.diag(covariance))
    lower = np.linalg.cholesky(covariance)
    common = np.ones(len(weights))
    whitened = solve_triangular(lower, common, lower=True)
    nuisance = whitened/np.linalg.norm(whitened)
    projection = np.eye(len(common))-np.outer(nuisance, nuisance)
    residual = projection@whitened
    fraction = float(residual@residual/(whitened@whitened))
    assert fraction < 1e-25
    # Different per-satellite coefficients supply a noncommon control only,
    # not a claim that actual physical response has this shape.
    contrast = np.zeros(len(common))
    contrast[0], contrast[1] = 1., -1.
    transformed = solve_triangular(lower, contrast, lower=True)
    assert np.linalg.norm(projection@transformed) > .01*np.linalg.norm(transformed)
    np.testing.assert_allclose(weights@common, 1., atol=1e-14)
    difference = np.column_stack([np.ones(len(common)-1), -np.eye(len(common)-1)])
    np.testing.assert_array_equal(difference@common, np.zeros(len(common)-1))
    assert np.linalg.matrix_rank(difference) == len(common)-1
    result = {
        'scope': 'Equal-response spatial approximation versus unrestricted common reference, not a physical exclusion or frequency likelihood',
        'satellites': len(common), 'response_plus_reference_rank': int(np.linalg.matrix_rank(np.column_stack([common, common]))),
        'reference_free_contrast_rank': int(np.linalg.matrix_rank(difference)),
        'normalized_covariance_condition': float(np.linalg.cond(covariance)),
        'projected_common_energy_fraction': fraction,
        'weighted_common_response': float(weights@common),
        'noncommon_control_survives': True,
        'source_receipt_sha256': hashlib.sha256(receipt_path.read_bytes()).hexdigest(),
        'array_sha256': receipt['array_sha256'],
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    out = root/'data/derived/gps-reference-rank-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()

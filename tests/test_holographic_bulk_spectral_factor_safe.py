import json
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_spectral_factor_bound import certificate
from holographic_bulk_spectral_factor_safe import finite_certificate


def test_relative_overflow_retains_absolute_certificate():
    matrix, left, right = np.array([[1e-160]]), np.array([[1e150]]), np.array([[1.]])
    original = certificate(matrix, left, right)
    assert np.isinf(original['relative_frobenius_upper'])
    result = finite_certificate(matrix, left, right)
    assert result['relative_bound_status'] == 'relative_bound_overflow'
    assert result['relative_frobenius_upper'] is None
    assert result['residual_frobenius_upper'] == original['residual_frobenius_upper']
    json.dumps(result, allow_nan=False)


def test_zero_denominator_and_ordinary_certificate():
    zero, one = np.zeros((1, 1)), np.ones((1, 1))
    assert finite_certificate(zero, zero, zero)['relative_bound_status'] == 'zero_target_norm_lower_bound'
    result = finite_certificate(one, zero, zero)
    assert result.pop('relative_bound_status') == 'finite'
    assert result == certificate(one, zero, zero)
    with pytest.raises(ValueError, match='overflow'):
        finite_certificate(one, np.array([[1e308]]), np.array([[1e308]]))

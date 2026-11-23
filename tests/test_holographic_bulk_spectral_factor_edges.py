from fractions import Fraction
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_spectral_factor_bound import norm_interval, residual_interval
from holographic_bulk_spectral_factor_safe import finite_certificate


@pytest.mark.parametrize('value', [0., np.nextafter(0., 1.), -np.nextafter(0., 1.)])
def test_zero_and_subnormal_norm_oracle(value):
    matrix = np.array([[value, -value]])
    exact_square = sum(Fraction(float(x))**2 for x in matrix.ravel())
    lo, hi = norm_interval(matrix)
    assert Fraction(lo)**2 <= exact_square <= Fraction(hi)**2
    result = finite_certificate(matrix, np.zeros((1, 1)), np.zeros((1, 2)))
    assert result['relative_bound_status'] == 'zero_target_norm_lower_bound'


def test_signed_half_subnormal_and_cancellation():
    tiny = np.nextafter(0., 1.)
    for a, b in [([.5], [tiny]), ([-.5], [tiny]), ([.5, -.5], [tiny, tiny])]:
        left, right = np.array([a]), np.array(b)[:, None]
        lo, hi = residual_interval(np.zeros((1, 1)), left, right)
        exact = -sum(Fraction(x)*Fraction(y) for x, y in zip(a, b, strict=True))
        assert Fraction(float(lo[0, 0])) <= exact <= Fraction(float(hi[0, 0]))


def test_relative_upper_against_rational_ratio():
    p = np.array([[.3, .2], [-.5, .75]])
    a = np.array([[.1, -.2], [.4, .6]])
    b = np.array([[.7, -.8], [.9, .1]])
    target = sum(Fraction(float(x))**2 for x in p.ravel())
    residual = sum((Fraction(float(p[i, j]))-sum(Fraction(float(a[i, k]))*Fraction(float(b[k, j])) for k in range(2)))**2
                   for i in range(2) for j in range(2))
    result = finite_certificate(p, a, b)
    assert result['relative_bound_status'] == 'finite'
    assert Fraction(result['relative_frobenius_upper'])**2*target >= residual


def test_norm_overflow_is_rejected_conservatively():
    with pytest.raises(ValueError, match='overflow'):
        norm_interval(np.array([[1e200]]))

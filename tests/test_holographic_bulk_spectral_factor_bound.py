from fractions import Fraction
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_spectral_factor_bound import residual_interval, norm_interval, certificate


@pytest.mark.parametrize('scale', [1., 1e-140, 1e140])
def test_residual_encloses_exact_rational_products(scale):
    rng = np.random.default_rng(139)
    left = rng.normal(size=(3, 4))*scale
    right = rng.normal(size=(4, 2))
    matrix = rng.normal(size=(3, 2))*scale
    low, high = residual_interval(matrix, left, right)
    squared = Fraction(0)
    for i in range(3):
        for j in range(2):
            exact = Fraction(float(matrix[i, j]))-sum(Fraction(float(left[i, k]))*Fraction(float(right[k, j])) for k in range(4))
            assert Fraction(float(low[i, j])) <= exact <= Fraction(float(high[i, j]))
            squared += exact*exact
    bound = certificate(matrix, left, right)['residual_frobenius_upper']
    assert squared <= Fraction(bound)**2


def test_norm_bounds_against_exact_rational_sum():
    matrix = np.array([[1e-140, -.3, 5.], [1e140, 0., -.7]])
    exact = sum(Fraction(float(x))**2 for x in matrix.ravel())
    low, high = norm_interval(matrix)
    assert Fraction(low)**2 <= exact <= Fraction(high)**2


def test_underflow_zero_rank_and_invalid_inputs():
    tiny = np.nextafter(0., 1.)
    matrix = np.array([[tiny]])
    low, high = residual_interval(matrix, matrix, matrix)
    exact = Fraction(tiny)-Fraction(tiny)**2
    assert Fraction(float(low[0, 0])) <= exact <= Fraction(float(high[0, 0]))
    low, high = residual_interval(matrix, np.zeros((1, 0)), np.zeros((0, 1)))
    assert low[0, 0] <= tiny <= high[0, 0]
    assert certificate(np.zeros((1, 1)), np.zeros((1, 1)), np.zeros((1, 1)))['relative_frobenius_upper'] is None
    with pytest.raises(ValueError, match='overflow'):
        residual_interval(np.ones((1, 1)), np.array([[1e308]]), np.array([[1e308]]))
    with pytest.raises(ValueError, match='finite binary64'):
        residual_interval(np.ones((1, 1), dtype=np.float32), matrix, matrix)

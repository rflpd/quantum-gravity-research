from pathlib import Path
import sys

import numpy as np
import pytest
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_exterior_tail_kernel import (
    rational_pairs, eigenvalues, majorant_constant, exterior_kernel_tail_squared)
from holographic_bulk_euclidean_closed_precision import closed_coefficients


def test_eigenvalue_pairs_exactly_follow_complete_kernel():
    t, r = sp.symbols('t r', positive=True)
    x = (1+t)**2/(4*t)
    root = (1-t*t)/(4*t)
    d = x*(x-1)
    # The logarithm in closed_functions is half the geodesic separation.
    g = (3*(2*x-3)/(32*sp.pi*x*x*root)-3*(4*d+3)/(64*sp.pi*d*d)
         +9*(2*x-1)*(r/2)/(64*sp.pi*root**5))
    def dx(f):
        return sp.cancel(-4*t*t/(1-t*t)*(sp.diff(f, t)-sp.diff(f, r)/t))
    gp, gpp = dx(g), dx(dx(g))
    g3 = -(2*d*d*gpp/3+8*d*(2*x-1)*gp/3+(8*d+1)*g)/2
    g5 = -(x-1)*(x*x*(x-1)*gpp/3+x*(8*x-5)*gp/3+(4*x-1)*g)
    for value, (a, b) in zip((-g, 2*(g3-g5), 2*g3), rational_pairs(t)):
        assert sp.cancel(sp.pi*value/t**2-a-r*b) == 0


@pytest.mark.parametrize('r', [.05, .4, 1., 3., 8., 15.])
def test_eigenvalues_against_independent_high_precision_kernel(r):
    g1, g2, g3, g4, g5 = closed_coefficients((1+np.cosh(r))/2)
    expected = np.array([-2*(g4-g3), 2*(g3-g5), 2*g3], dtype=float)
    np.testing.assert_allclose(eigenvalues(r), expected, rtol=2e-9, atol=1e-18)


def test_majorant_and_tail_formula_sanity():
    c = majorant_constant(1.)
    for r in np.linspace(1, 30, 90):
        assert np.max(np.abs(eigenvalues(r))) <= c*(1+r)*np.exp(-2*r)
    tail = [exterior_kernel_tail_squared(1., .4, d) for d in (2., 4., 8.)]
    assert 0 < tail[2] < tail[1] < tail[0]
    with pytest.raises(ValueError, match='crossing'):
        exterior_kernel_tail_squared(1., .4, .5)
    with pytest.raises(ValueError):
        majorant_constant(0.)

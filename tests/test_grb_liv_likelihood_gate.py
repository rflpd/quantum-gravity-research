"""Controls for the algebra behind the fixed-grid diagnostic."""
import sys
import unittest
from pathlib import Path
import numpy as np
from scipy.interpolate import UnivariateSpline

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from grb_liv_likelihood_gate import terms


class LikelihoodControls(unittest.TestCase):
    def test_polynomial_and_derivative_cancellation(self):
        x = np.linspace(1, 10, 25)
        y = np.sin(x)+0.03*np.cos(7*x)
        errors = np.full_like(x, .1)
        base = UnivariateSpline(x, y, w=1/errors)
        dense = np.linspace(1, 10, 101)
        for n in (1, 2):
            shifted = UnivariateSpline(x, y-(x/10)**n, w=1/errors)
            np.testing.assert_allclose(shifted(dense)+(dense/10)**n, base(dense), atol=1e-12)
            np.testing.assert_allclose(shifted.derivative()(dense)+n*dense**(n-1)/10**n,
                                       base.derivative()(dense), atol=1e-12)

    def test_variance_changes_likelihood_without_changing_mean(self):
        residual = np.zeros(5)
        small = sum(terms(residual, np.ones(5)))
        large = sum(terms(residual, np.full(5, 4.)))
        self.assertAlmostEqual(large-small, -5*np.log(2))

    def test_scalar_gaussian_reference(self):
        a, b = terms(np.array([2.]), np.array([4.]))
        self.assertAlmostEqual(a, -.5)
        self.assertAlmostEqual(b, -.5*np.log(8*np.pi))


if __name__ == '__main__':
    unittest.main()

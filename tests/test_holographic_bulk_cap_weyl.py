import sys
from pathlib import Path
import unittest

import numpy as np
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_weyl as subject


class CapWeylTests(unittest.TestCase):
    def test_transverse_dilation_derivative(self):
        ell, a, step = .16, np.array([0., .2, 2., 20.]), 1e-5
        s, y = subject.source.transverse(a, ell)
        low = subject.source.transverse(a, ell*np.exp(step))[0]
        high = subject.source.transverse(a, ell*np.exp(-step))[0]
        np.testing.assert_allclose((high-low)/(2*step), 2*s-y, rtol=1e-8)

    def test_minimal_scalar_product_action(self):
        z = sp.symbols('z', positive=True)
        psi, derivative = sp.symbols('psi derivative')
        phi = sp.sqrt(z)*psi
        dphi = psi/(2*sp.sqrt(z))+sp.sqrt(z)*derivative
        radial = (z*z*dphi*dphi-sp.Rational(3, 4)*phi*phi)/(2*z**3)
        surface_derivative = psi*derivative/(2*z)-psi*psi/(4*z*z)
        self.assertEqual(sp.simplify(radial-derivative**2/2-surface_derivative), 0)

    def test_transported_reference_scaling(self):
        sigma, f, v = sp.symbols('sigma f v')
        expression = (sp.exp(-sigma)-sp.exp(2*sigma))*(f+sigma*v)
        self.assertEqual(sp.diff(expression, sigma).subs(sigma, 0), -3*f)


if __name__ == '__main__':
    main = unittest.main()

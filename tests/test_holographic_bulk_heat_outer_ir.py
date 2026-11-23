import sys
import unittest
from pathlib import Path

import numpy as np
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_heat_outer as outer
import holographic_bulk_heat_outer_ir as infrared


class OuterInfraredTests(unittest.TestCase):
    def test_subtraction_matches_direct(self):
        cosine = np.array([.2, .8])
        for radius in (.1, 1., 10.):
            _, c0, sigma, _, _, _ = outer.mode_data(radius, .7, cosine, .04)
            zero = .04*(1-cosine*cosine)/2-cosine*cosine/(4*radius)
            angular_zero = -(2*cosine*cosine-1)*(.04+1/(2*radius))
            expected = np.array([sigma-zero, c0[0]-c0[1]-angular_zero])
            np.testing.assert_allclose(infrared.subtracted_modes(radius, .7, cosine, .04),
                                       expected, atol=2e-13, rtol=1e-10)

    def test_elliptic_angular_integrals(self):
        nu, h = s.symbols('nu h', real=True)
        sigma = -s.cos(nu)**2*(h+s.sin(nu)**2)
        delta = (h*(1-2*s.cos(nu)**2)+s.sin(nu)**2)*(h+s.sin(nu)**2)
        self.assertEqual(s.simplify(s.integrate(sigma, (nu, 0, 2*s.pi))+s.pi*(h+s.Rational(1, 4))), 0)
        self.assertEqual(s.simplify(s.integrate(delta, (nu, 0, 2*s.pi))
                                   -3*s.pi*(2*h+1)/4), 0)

    def test_invalid_momentum(self):
        with self.assertRaises(ValueError):
            infrared.slopes(0., .04, .08)


if __name__ == '__main__':
    unittest.main()

import sys
import unittest
from pathlib import Path

import numpy as np
from scipy.integrate import quad
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_heat_outer as outer


class HeatOuterTests(unittest.TestCase):
    def test_radial_primitives(self):
        wall, radius, p, cosine = .2, .7, 1.1, np.array([.3])
        c2, c0, _, radial_a, b0, total = outer.mode_data(radius, p, cosine, wall)
        q = total[0]
        for i in range(2):
            source_over_2z = lambda z: -np.exp(-q*(z-wall))*(b0[i, 0]+q/(2*z)+1/(2*z*z))
            integral = quad(source_over_2z, wall, np.inf, epsabs=1e-12)[0]
            moment = quad(lambda z: z*z*source_over_2z(z), wall, np.inf, epsabs=1e-12)[0]
            self.assertAlmostEqual(radial_a[i, 0], integral, delta=1e-11)
            half_initial = wall*(c2[i, 0]-radial_a[i, 0])
            self.assertAlmostEqual(c0[i, 0], -wall*half_initial-moment, delta=1e-11)

    def test_reduced_mode_coefficients(self):
        for radius in (.1, 1., 10.):
            c2, c0, sigma, _, _, _ = outer.mode_data(radius, .7, np.array([.2, .8]), .04)
            np.testing.assert_allclose(c2[0], .7**2*sigma, atol=1e-12)
            np.testing.assert_allclose(c2[1], 0., atol=1e-12)
            np.testing.assert_allclose(c0[1], -2*sigma, atol=1e-12)

    def test_explicit_lie_derivative(self):
        z, x, y, p = coords = s.symbols('z x y p', positive=True)
        coords = (z, x, y)
        sigma, ex, ey = s.symbols('sigma ex ey')
        phase = s.exp(s.I*p*x)
        vector = s.Matrix([z*sigma, ex-z*z*s.I*p*sigma/2, ey])*phase
        metric = s.eye(3)/z**2
        lie = s.Matrix(3, 3, lambda i, j: s.simplify(sum(
            vector[k]*s.diff(metric[i, j], coords[k])
            +metric[k, j]*s.diff(vector[k], coords[i])
            +metric[i, k]*s.diff(vector[k], coords[j]) for k in range(3))))
        self.assertTrue(all(lie[0, i] == 0 for i in range(3)))
        expected = s.Matrix([[-2*sigma+2*s.I*p*ex+z*z*p*p*sigma, s.I*p*ey],
                             [s.I*p*ey, -2*sigma]])
        self.assertEqual(s.simplify(z*z*lie[1:, 1:]/phase-expected), s.zeros(2))

    def test_zero_momentum_integral(self):
        value, _ = outer.coefficients(0., .04, .08)
        expected = np.pi/np.sqrt(2)*(.04/.08**2-np.sqrt(np.pi)/(.16))
        self.assertAlmostEqual(value[4]/expected, 1., delta=1e-10)


if __name__ == '__main__':
    unittest.main()

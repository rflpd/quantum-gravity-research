"""Independent checks of interior smoothing and the full cutoff Lie term."""

import sys
import unittest
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import j0, j1
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_heat_realspace as realspace


class HeatRegularPatchTests(unittest.TestCase):
    def test_heat_leg_against_independent_hankel_integral(self):
        z, wall, ell, dx, dy = 2., .04, .08, .2, .1
        radius = np.hypot(dx, dy)
        prefactor = np.sqrt(2*np.pi*z)/(2*np.pi)
        weight = lambda k: np.exp(-(z-wall)*k-ell*ell*k*k/2)
        field = prefactor*quad(lambda k: k*weight(k)*j0(k*radius), 0, np.inf, epsabs=1e-13)[0]
        normal = prefactor*quad(lambda k: k*(1/(2*z)-k)*weight(k)*j0(k*radius),
                                0, np.inf, epsabs=1e-13)[0]
        radial = -prefactor*quad(lambda k: k*k*weight(k)*j1(k*radius), 0, np.inf, epsabs=1e-13)[0]
        actual, gradient = realspace.smoothed_jet(z, np.array([dx]), np.array([dy]), wall, ell, 6)
        np.testing.assert_allclose(actual, [field], rtol=1e-10, atol=1e-13)
        np.testing.assert_allclose(gradient[:, 0], [normal, radial*dx/radius, radial*dy/radius],
                                   rtol=1e-9, atol=1e-13)

    def test_full_cutoff_normal_components(self):
        z, x, y, p = s.symbols('z x y p', positive=True)
        sigma, ex, ey = s.symbols('sigma ex ey')
        chi = s.Function('chi')(z)
        phase = s.exp(s.I*p*x)
        vector = chi*s.Matrix([z*sigma, ex-z*z*s.I*p*sigma/2, ey])*phase
        metric = s.eye(3)/z**2
        coords = (z, x, y)
        lie = s.Matrix(3, 3, lambda i, j: s.simplify(sum(
            vector[k]*s.diff(metric[i, j], coords[k])
            +metric[k, j]*s.diff(vector[k], coords[i])
            +metric[i, k]*s.diff(vector[k], coords[j]) for k in range(3))))
        expected = s.Matrix([2*z*s.diff(chi, z)*sigma,
                             s.diff(chi, z)*(ex-z*z*s.I*p*sigma/2),
                             s.diff(chi, z)*ey])
        self.assertEqual(s.simplify(z*z*lie[0, :].T/phase-expected), s.zeros(3, 1))

    def test_dropping_transition_normal_terms_fails_constraint(self):
        z, sigma = s.symbols('z sigma', positive=True)
        chi = s.Function('chi')(z)
        q = -2*sigma*chi*s.eye(2)
        # The zero-momentum radial-gauge constraint detects the omitted h_zz.
        ezz = -s.diff(s.trace(q), z)/(2*z)
        self.assertEqual(s.simplify(ezz-2*sigma*s.diff(chi, z)/z), 0)
        self.assertNotEqual(ezz, 0)

    def test_exact_axis_coefficient(self):
        t, v = s.symbols('t v', positive=True)
        field = t**s.Rational(-3, 2)/s.sqrt(2*s.pi)
        gradient2 = s.diff(field, t)**2
        tangent_stress = (gradient2-s.Rational(3, 4)*field**2/t**2)/s.sqrt(2)
        source = s.simplify(16*s.pi*tangent_stress*t**5)
        coefficient = s.integrate((v*v-v**4)*source/2, (v, 0, 1))
        self.assertEqual(s.simplify(coefficient-2*s.sqrt(2)/5), 0)


if __name__ == '__main__':
    unittest.main()

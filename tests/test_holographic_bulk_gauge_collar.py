"""Finite-wall ADM mixed-density checks; not a QES or entropy calculation."""
import unittest

import mpmath as mp
import sympy as sp


class GaugeCollarTests(unittest.TestCase):
    def test_full_adm_density_is_endpoint_derivative(self):
        z, e, h = sp.symbols('z e h', positive=True)
        A, f, g = [sp.Function(n)(z) for n in ('A', 'f', 'g')]
        a, b = e*A+h*f, e*A+h*g
        N = 1-e*z*sp.diff(A, z)
        density = sp.exp(a+b)/z**3 * (
            2*N+(2-2*z*sp.diff(a+b, z)
                 +2*z**2*sp.diff(a, z)*sp.diff(b, z))/N)
        mixed = sp.diff(density, e, h).subs({e: 0, h: 0})
        self.assertEqual(sp.simplify(mixed+4*sp.diff(A*(f+g)/z**2, z)), 0)

    def test_finite_width_integrals_and_missing_lapse_control(self):
        with mp.workdps(50):
            wall = mp.mpf('0.2')
            for width in map(mp.mpf, ('0.4', '0.2', '0.1')):
                # C2 profile joins zero at its upper endpoint; no internal wall.
                upper = wall+width
                def A(z):
                    u = (z-wall)/width
                    return -(1-u)**3/width
                def Ap(z):
                    u = (z-wall)/width
                    return 3*(1-u)**2/width**2
                for boundary_value in (0, 1):
                    def s(z):
                        u = (z-wall)/width
                        return (boundary_value+u)*(1-u)**3
                    def sd(z):
                        u = (z-wall)/width
                        return ((1-u)**3-3*(boundary_value+u)*(1-u)**2)/width
                    def density(z, full):
                        lapse = -z*Ap(z) if full else 0
                        return (8*A(z)*s(z)-4*z*(A(z)*sd(z)+Ap(z)*s(z))
                                +2*z*z*(Ap(z)+lapse/z)*sd(z))/z**3
                    ct = A(wall)*s(wall)/(4*mp.pi*wall**2)
                    full = -mp.quad(lambda z: density(z, True), [wall, upper])/(16*mp.pi)+ct
                    truncated = -mp.quad(lambda z: density(z, False), [wall, upper])/(16*mp.pi)+ct
                    expected = -mp.quad(lambda z: Ap(z)*sd(z)/z, [wall, upper])/(8*mp.pi)
                    self.assertLess(abs(full), mp.mpf('1e-40'))
                    self.assertLess(abs(truncated-expected), mp.mpf('1e-40'))
                    self.assertGreater(abs(truncated), mp.mpf('1e-4'))


if __name__ == '__main__':
    unittest.main()

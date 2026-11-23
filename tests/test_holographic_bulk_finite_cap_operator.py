"""Symbolic identities behind the finite-cap full-energy and wall checks."""
import unittest
import sympy as s


class FiniteCapOperatorTests(unittest.TestCase):
    def test_spatial_operator(self):
        z,x = s.symbols('z x',positive=True)
        chi = s.Function('chi')(z,x)
        field = s.sqrt(z)*chi
        operator = -s.diff(field,z,2)+s.diff(field,z)/z-s.diff(field,x,2)-s.Rational(3,4)*field/z**2
        self.assertEqual(s.simplify(operator/s.sqrt(z)+s.diff(chi,z,2)+s.diff(chi,x,2)),0)

    def test_canonical_boundary_term(self):
        z,x = s.symbols('z x',positive=True)
        chi = s.Function('chi')(z,x)
        field = s.sqrt(z)*chi
        energy = (s.diff(field,z)**2+s.diff(field,x)**2-s.Rational(3,4)*field**2/z**2)/z
        flat = s.diff(chi,z)**2+s.diff(chi,x)**2
        self.assertEqual(s.simplify(energy-flat-s.diff(chi**2/(2*z),z)),0)

    def test_uniform_sign_threshold(self):
        z,a = s.symbols('z a',positive=True)
        bound = s.Rational(3,2)/z**2-18/(z*z+a*a)
        self.assertEqual(s.simplify(bound-3*(a*a-11*z*z)/(2*z*z*(a*a+z*z))),0)

    def test_wall_kernel(self):
        z,w = s.symbols('z w',positive=True)
        # Swapping the collar's nested radial integrals gives this kernel.
        inner = s.integrate(z,(z,s.Symbol('v',positive=True),w))
        v = s.Symbol('v',positive=True)
        self.assertEqual(s.simplify(inner-(w*w-v*v)/2),0)


if __name__ == '__main__':
    unittest.main()

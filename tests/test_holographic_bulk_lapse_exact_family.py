"""Explain exact cancellation in the frozen lapse-action benchmark family."""
import unittest

import sympy as sp


class ExactLapseFamilyTests(unittest.TestCase):
    def test_nonlinear_action_is_endpoint_for_arbitrary_a(self):
        z = sp.symbols('z', positive=True)
        a, b = sp.Function('a')(z), sp.Function('b')(z)
        ap, bp = sp.diff(a, z), sp.diff(b, z)
        n = 1-z*bp
        density = sp.exp(a+b)/z**3*(2*n+(2-2*z*(ap+bp)+2*z*z*ap*bp)/n)
        self.assertEqual(sp.simplify(density+2*sp.diff(sp.exp(a+b)/z**2, z)), 0)


if __name__ == '__main__':
    unittest.main()

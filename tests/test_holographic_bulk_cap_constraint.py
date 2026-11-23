import sys
import unittest
from pathlib import Path

import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_constraint import psi


class CapConstraintTests(unittest.TestCase):
    def test_trace_product_identity(self):
        field, grad2 = s.symbols('field grad2')
        mass2 = -s.Rational(3, 4)
        box_square = 2*grad2+2*mass2*field**2
        trace = -grad2/2-3*mass2*field**2/2
        self.assertEqual(s.expand(trace+(box_square-3*field**2)/4), 0)

    def test_unsmoothed_homogeneous(self):
        t, z, x = s.symbols('t z x', real=True)
        F = (z/(z*z+x*x+(s.I*t+1)**2))**3
        box = z*z*(-s.diff(F,t,2)+s.diff(F,z,2)+s.diff(F,x,2))-z*s.diff(F,z)
        self.assertEqual(s.factor(box-3*F), 0)

    def test_subtraction(self):
        self.assertEqual(psi((0., .2, .1), 0.), 0.)
        self.assertNotEqual(psi((0., .2, .1), .02, source=12, order=16), 0.)


if __name__ == '__main__':
    unittest.main()

import sys
import unittest
from pathlib import Path

import sympy as s

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_lifting import geometry


class CapLiftingTests(unittest.TestCase):
    def test_leading_pole(self):
        (z,x,y),g,_,hess = geometry()
        f = (x*x+y*y+1)/z
        lift = 2*f*g-2*hess(f)
        self.assertTrue(all(s.simplify(s.limit(z*z*v,z,0,dir='+'))==0 for v in lift))
        self.assertEqual(s.simplify(-z*z*s.diff(f,z)),x*x+y*y+1)

    def test_linear_radial_term(self):
        (z,x,y),g,_,hess = geometry()
        lift = 2*z*g-2*hess(z)
        self.assertEqual(s.simplify(z*lift[0,0]),0)
        self.assertEqual(s.simplify(z*lift[1,1]),4)


if __name__ == '__main__':
    unittest.main()

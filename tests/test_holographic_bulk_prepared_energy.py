import sys
import unittest
from pathlib import Path

import sympy as s

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_prepared_energy import symbolic,excised


class PreparedEnergyTests(unittest.TestCase):
    def test_primitive(self):
        self.assertTrue(symbolic())

    def test_canonical_density(self):
        x,z,a = s.symbols('x z a',positive=True)
        D = x*x+z*z+a*a
        K2 = z**3/(2*s.pi*D**3)
        value = K2*(-9*a*a/D**2+(s.Rational(3,2)/z-3*z/D)**2+9*x*x/D**2-s.Rational(3,4)/z**2)/(2*z)
        target = 3/(8*s.pi*D**3)-9*a*a*z*z/(2*s.pi*D**5)
        self.assertEqual(s.factor(value-target),0)

    def test_cutoff_not_zero(self):
        self.assertLess(excised(.08,.4),0.)
        self.assertEqual(excised(0.,.4),0.)


if __name__ == '__main__':
    unittest.main()

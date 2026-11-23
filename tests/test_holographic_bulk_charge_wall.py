"""Necessary zero-heat wall offset under a fixed conformal boundary."""
import sys
from pathlib import Path
import unittest

import numpy as np
from scipy.integrate import quad
import sympy as s

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_charge_bridge import halfspace
from holographic_bulk_metric import source_grid


def primitive(w,a):
    return -3*w**3*(w*w+4*a*a)/(256*a*a*(w*w+a*a)**2.5)


def source_wall_offset(w,order=96):
    _,eta,weights = source_grid(order,2*order)
    return float(-32*np.pi*np.sqrt(2)*np.dot(weights,primitive(w,np.abs(eta))))


class ChargeWallTests(unittest.TestCase):
    def test_exact_primitive(self):
        z,a = s.symbols('z a',positive=True)
        p = -3*z**3*(z*z+4*a*a)/(256*a*a*(z*z+a*a)**s.Rational(5,2))
        integrand = 9*z*z*(z*z-4*a*a)/(256*(z*z+a*a)**s.Rational(7,2))
        self.assertEqual(s.simplify(s.diff(p,z)-integrand),0)
        self.assertEqual(s.limit(p,z,0),0)
        self.assertEqual(s.limit(p,z,s.oo),-3/(256*a*a))

    def test_independent_quadrature(self):
        for w,a in ((.02,.3),(.08,.6),(.8,.3)):
            integral = quad(lambda z:halfspace(z,a),0,w,epsabs=1e-13)[0]
            self.assertAlmostEqual(integral/primitive(w,a),1.,places=10)

    def test_source_offset_nonzero(self):
        for w in (.08,.04,.02):
            fine = source_wall_offset(w)
            self.assertGreater(fine,0)
            self.assertLess(abs(source_wall_offset(w,64)/fine-1),1e-8)


if __name__ == '__main__':
    unittest.main()

import sys
from pathlib import Path
import unittest

import numpy as np
import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_point_split as split


class PointSplitClosedTests(unittest.TestCase):
    def test_hypergeometric_reduction(self):
        lam = sp.Symbol('lambda',positive=True)
        hyper = sp.hyperexpand(sp.hyper([4,sp.Rational(5,2)],[3],-lam*lam/4))
        expected = (1+lam*lam/24)/(1+lam*lam/4)**sp.Rational(7,2)
        self.assertEqual(sp.simplify(hyper-expected),0)

    def test_closed_against_integral(self):
        for lam in (.25,.5,1.,2.,4.):
            closed = 3*lam*lam*(lam*lam+24)/(np.sqrt(2)*(lam*lam+4)**3.5)
            np.testing.assert_allclose(split.chi_parameter(lam)[0],closed,rtol=1e-12)

    def test_exact_value(self):
        lam = sp.Integer(2)
        closed = 3*lam**2*(lam**2+24)/(sp.sqrt(2)*(lam**2+4)**sp.Rational(7,2))
        self.assertEqual(sp.simplify(closed),sp.Rational(21,128))


if __name__ == '__main__':
    unittest.main()

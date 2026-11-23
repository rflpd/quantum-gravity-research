"""Reproduce the explicit off-shell exclusion in the physical scope audit."""
from fractions import Fraction
import unittest

import mpmath as mp
from scripts import weak_loop_curved_bulk as background


class PhysicalScopeTest(unittest.TestCase):
    def test_source_free_maxwell_residual_is_nonzero(self):
        x = Fraction(2, 5)
        a, b, c = 2+x+x*x/3, 1+x*x/7, 3-x/4+x*x/5
        ap, bp, cp = 1+2*x/3, 2*x/7, -Fraction(1, 4)+2*x/5
        field, field_prime = 1+x*x/3, 2*x/3
        exact = field_prime/field+(ap/a-bp/b-cp/c)/2
        self.assertEqual(exact, Fraction(1795838035, 3814449904))
        self.assertGreater(exact, Fraction(47, 100))
        with mp.workdps(50):
            def current(y):
                a, b, c, _ = background.profiles(y)
                field = mp.diff(lambda z: background.profiles(z)[3], y)
                return field*mp.sqrt(a/(b*c))
            point = mp.mpf(2)/5
            numerical = mp.diff(current, point)/current(point)
            expected = mp.mpf(exact.numerator)/exact.denominator
            self.assertLess(abs(numerical-expected), mp.mpf('1e-45'))


if __name__ == '__main__':
    unittest.main()

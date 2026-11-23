"""Limited checks for the rank-changing interchange argument, not its full proof."""
from fractions import Fraction
import unittest

import mpmath as mp


class RankChangingInterchangeTest(unittest.TestCase):
    def test_exact_positive_metric_margin(self):
        margin = Fraction(3, 8)-18*Fraction(1, 1000)
        self.assertEqual(margin, Fraction(357, 1000))
        self.assertGreater(margin, 0)
        self.assertLess(Fraction(3, 8)-18*Fraction(1, 10), 0)

    def test_hermitian_scalar_transcription(self):
        with mp.workdps(75):
            for x in map(mp.mpf, ('-.7', '.2', '2')):
                z = -1j*x
                original = ((z/mp.tan(z)-1)/(2*z*z), 1j*(1/mp.tan(z)-1/z),
                            -1j*mp.tan(z), -2*z/mp.tan(z), 2*z*mp.tan(z))
                hermitian = (-(x/mp.tanh(x)-1)/(2*x*x), -(1/mp.tanh(x)-1/x),
                             -mp.tanh(x), -2*x/mp.tanh(x), -2*x*mp.tanh(x))
                self.assertLess(max(abs(a-b) for a, b in zip(original, hermitian)), mp.mpf('1e-65'))
                for d in map(mp.mpf, ('-1', '.3', '1')):
                    p = x*mp.exp(-x*d)/mp.sinh(x)
                    original = ((z/mp.sin(z)*mp.exp(-1j*z*d)+1j*z*d-1)/(2*z*z),
                                1j/z*(z/mp.sin(z)*mp.exp(-1j*z*d)-1), mp.exp(-1j*z*d)/mp.cos(z))
                    hermitian = (-(p+x*d-1)/(2*x*x), -(p-1)/x, mp.exp(-x*d)/mp.cosh(x))
                    self.assertLess(max(abs(a-b) for a, b in zip(original, hermitian)), mp.mpf('1e-65'))

    def test_removable_scalar_limits(self):
        with mp.workdps(90):
            x = mp.mpf('1e-16')
            self.assertLess(abs(-(x/mp.tanh(x)-1)/(2*x*x)+mp.mpf(1)/6), mp.mpf('1e-30'))
            for d in map(mp.mpf, ('-1', '.3', '1')):
                p = x*mp.exp(-x*d)/mp.sinh(x)
                b, db, gf = -(p+x*d-1)/(2*x*x), -(p-1)/x, mp.exp(-x*d)/mp.cosh(x)
                self.assertLess(abs(b-(mp.mpf(1)/12-d*d/4)), mp.mpf('1e-15'))
                self.assertLess(abs(db-d), mp.mpf('1e-15'))
                self.assertLess(abs(gf-1), mp.mpf('1e-15'))


if __name__ == '__main__':
    unittest.main()

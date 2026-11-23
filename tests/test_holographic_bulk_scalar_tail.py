import sys
from pathlib import Path
import unittest

import mpmath as mp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_scalar_tail as tail


class ScalarTailTests(unittest.TestCase):
    def test_noninteger_moments(self):
        with mp.workdps(45):
            rows=tail.moments(mp.sqrt(5))
        self.assertLess(max(abs(r['residual']) for r in rows),1e-40)
        self.assertGreater(abs(rows[0]['front']),1e-3)

    def test_polynomial_tail(self):
        with mp.workdps(40):
            nu=mp.sqrt(5)
            for n in range(3):
                direct=mp.quad(lambda s:mp.exp(-nu*s)*(-mp.cosh(s))**n,[2,mp.inf])
                self.assertLess(abs(direct-tail.tail_moment(nu,n,2)),mp.mpf('1e-35'))

    def test_subtracted_pairing(self):
        with mp.workdps(45):
            row=tail.pairing(mp.mpf('.025'),mp.sqrt(5))
        self.assertLess(row['relative_error'],1e-25)
        self.assertLess(row['omitted_gaussian_bound'],1e-100)


if __name__=='__main__':
    unittest.main()

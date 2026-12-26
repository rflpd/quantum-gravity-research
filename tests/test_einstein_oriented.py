"""Fast checks for E56. Full certificate replays are separate."""
import json
import sys
import unittest
from pathlib import Path
from flint import arb as R, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_oriented as signed
import einstein_balance as balance


class Oriented(unittest.TestCase):
    def setUp(self):
        self.old = ctx.prec
        ctx.dps = 160

    def tearDown(self):
        ctx.prec = self.old

    def test_signed_modes(self):
        self.assertEqual(len(signed.extra(13)+signed.low(13)), 56)
        for j in (-2, 1):
            h = signed.harmonics(signed.T, j, 3)
            self.assertEqual(h[3](4), 4*j**3-48*j)
        for i, (m, f) in enumerate(signed.triangular([R(8)], 1, 2)):
            self.assertEqual(f.degree(), 4+2*i)
            self.assertTrue(f(8).contains(0))
            self.assertTrue(f.derivative()(8).contains(0))
            x = R(3) if i else signed.GAP
            self.assertTrue((x**m*f(x)).contains(1))
            if i:
                self.assertTrue(f(signed.GAP).contains(0))

    def test_comparison(self):
        self.assertTrue(balance.ratio(9, 0, 9, R(4)).contains(1))
        for m, n in ((1, 0), (2, 3), (5, 4), (9, 0)):
            self.assertLess(balance.ratio(9, m, n, R(3)),
                            balance.ratio(9, m, n, R(4)))
        for indices in ((9, 1, 1, 4), (9, 3, 8, 4), (9, 1, 0, 2)):
            with self.assertRaises(ValueError):
                balance.ratio(*indices)

    def test_controls(self):
        for n in (88, 90):
            src = json.loads((signed.ROOT/f'oriented-{n}.json').read_text())
            pts = balance.domain(src, n, 118)
            residual, _, _ = balance.parity(pts, R(3)/4)
            self.assertLess(residual, -6900)
            _, odd, cap = balance.parity(pts, R(11)/16)
            self.assertGreater(odd, R('1.23')*cap)
            self.assertLess(cap, 2362665)
            a, error, tol = balance.challenge(pts, 27, '22.5', '0.09', '0.0007')
            self.assertGreater(a-error, tol)

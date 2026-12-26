"""E61–62. Finite controls for the proofs, including adverse rounding and phases."""
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import sys
import unittest

from flint import arb as R, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_delay as d


class Delay(unittest.TestCase):
    def setUp(self):
        self.prec = ctx.prec
        ctx.dps = 65

    def tearDown(self):
        ctx.prec = self.prec

    def test_phase_reversal(self):
        for q in (2, 3, 4, 9, 17, 30, 101):
            phi = sum(gcd(q, i) == 1 for i in range(1, q))
            for k, sign in [(0, 1), (1, -1)]:
                self.assertLess(abs(2*d.endpoint(q, k)-sign*phi), R('1e-50'))
            self.assertLess(abs(d.endpoint(q, 0)+d.endpoint(q, 1)), R('1e-50'))

    def test_convolution(self):
        for q in (1, 2, 3):
            raw = [0]*(q*q*(q-1)+1)
            for draws in product(range(q), repeat=q*q):
                raw[sum(draws)] += 1
            self.assertEqual(tuple(raw), d.distribution(q))
        self.assertEqual(d.switch(3, 79, 1), 0)
        self.assertEqual(d.switch(3, 80, 1), Fraction(1, 3**9))
        self.assertEqual(d.switch(3, 99, 0), 1)
        self.assertEqual(d.switch(3, 98, 0), 1-Fraction(1, 3**9))
        # A delay uniformly distributed mod q kills the qth roots at l=0.
        for q in (2, 3, 5):
            dist = d.distribution(q)
            self.assertEqual({sum(dist[i::q]) for i in range(q)}, {q**(q*q-1)})

    def test_rounding_rejects_coherent_drift(self):
        h, n, k = 16, 12, 2
        cells = d.boxes(h, n, k, 23)
        cap = h.bit_length()*n.bit_length()*k
        data = [Fraction(49, 100)]*(h*n)
        self.assertGreater(sum(data), cap)  # nearest integer rounds all to 0
        out = d.balance(data, cells, cap)
        self.assertLessEqual(abs(sum(out)-sum(data)), cap)
        self.assertTrue(all(x in (0, 1) for x in out))
        self.assertLessEqual(max(sum(i in c for c in cells) for i in range(h*n)), cap)

    def test_first_block(self):
        data = d.example()
        self.assertEqual(len(data), 9*37)
        self.assertTrue(all(type(c) is int and c > 0 and 0 < y < 2 for _, y, c in data))
        for i in range(0, len(data), 37):
            row = data[i:i+37]
            self.assertTrue(all(v[1] > u[1] for u, v in zip(row, row[1:])))
            self.assertTrue(all(a[1].overlaps(b[1]) for a, b in zip(data[:37], row)))


if __name__ == '__main__':
    unittest.main()

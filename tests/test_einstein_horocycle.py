"""E94 finite controls for a modular circle difference."""
from fractions import Fraction
from pathlib import Path
import sys
import unittest
from flint import arb as R, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_horocycle as hor


class Horocycle(unittest.TestCase):
    def setUp(self):
        self.saved = ctx.prec
        ctx.dps = 70

    def tearDown(self):
        ctx.prec = self.saved

    def test_positive_spin_and_endpoint(self):
        n = 8
        vals, cost = hor.powers(n)
        exact = 2*((-R.pi()*17/(4*n*n)).exp()-(-2*R.pi()/(n*n)).exp())/n
        self.assertLess(abs(vals[1]-exact), R('1e-65'))
        first = hor.band(n, vals, cost, 0, Fraction(1,n*n))
        self.assertTrue(first.contains(exact**2))
        self.assertLess(first.rad(), R('1e-46'))

    def test_tail_and_finite_bands(self):
        n = 16
        short, long = hor.powers(n,3), hor.powers(n,6)
        for endpoints in hor.BANDS:
            coarse = hor.band(n,*short,*endpoints)
            fine = hor.band(n,*long,*endpoints)
            self.assertTrue(coarse.contains(fine))
            self.assertGreater(fine, R('0.0001'))

    def test_compact_power_counterexample(self):
        # A cosine with frequency floor(1/y) has power 1/4 at each sign.
        # It passes a single broad band and misses every band above 2.
        for n in (8,16,32):
            vals = {n*n:R(1)/2}
            self.assertEqual(hor.band(n,vals,R(0),0,2), R(1)/4)
            self.assertEqual(hor.band(n,vals,R(0),2,3), 0)

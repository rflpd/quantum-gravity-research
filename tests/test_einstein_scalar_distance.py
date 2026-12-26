"""Regression checks for E99 interval signs and truncation."""
from pathlib import Path
import sys
import unittest

from flint import arb as R, ctx

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_scalar_distance as dist


class ScalarDistance(unittest.TestCase):
    def setUp(self):
        self.saved = ctx.prec
        ctx.dps = 70

    def tearDown(self):
        ctx.prec = self.saved

    def test_paired_gap(self):
        gap,far,paired,distant = dist.separation()
        self.assertGreater(gap,2.2*10**8)
        self.assertLess(far,3210)
        self.assertGreater(distant,24*10**6)
        self.assertGreater(paired,26*10**6)

    def test_loss_of_resolution(self):
        with self.assertRaises(ArithmeticError):
            dist.separation(1)
        with self.assertRaises(ArithmeticError):
            dist.reference_bound(5)(R(1))

    def test_nested_tails(self):
        short = dist.reference_bound(40)
        full = dist.reference_bound(128)
        for y in (R('1.36'),R('1.52'),R(4)):
            self.assertTrue(short(y).contains(full(y)))

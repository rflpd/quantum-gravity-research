"""Scalar transform, normalization and interpolation checks for E100–103."""
from pathlib import Path
import sys
import unittest

from flint import acb as C, arb as R, ctx

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_theta_tail as theta


class ThetaTail(unittest.TestCase):
    def setUp(self):
        self.saved = ctx.prec
        ctx.dps = 85

    def tearDown(self):
        ctx.prec = self.saved

    def test_volume_and_scalar_tower(self):
        for n in (1,9):
            s=C.zeta_zero(n)
            for y in (R(1)/2,R(1),R(2)):
                direct,full,stripped=theta.compare(s,y)
                self.assertTrue(direct.overlaps(full))
                self.assertTrue(direct.overlaps(stripped))
                self.assertLess(abs(direct-stripped),R('1e-55'))
                self.assertFalse((direct-1/(s-1)).overlaps(full))

    def test_off_zero(self):
        direct,full,stripped=theta.compare(C('.75',14),R(1))
        self.assertLess(abs(direct-full),R('1e-55'))
        self.assertGreater(abs(direct-stripped),R('4e-6'))

    def test_interpolation_slack(self):
        length,perturb,slope,edge=theta.margins()
        self.assertLess(length,R('.853'))
        self.assertLess(perturb,R('.82'))
        self.assertGreater(slope,R('.002'))
        self.assertGreater(edge,R('2.84'))
        # Both spin-two preimages are in the forced spin-one window.
        self.assertLess(R(2).log()+(R(11)/8).acosh(),(R(11)/4).acosh())

    def test_spin_factors(self):
        # Direct circle pushforward, comparing two inverse images.
        h=R(2).log()
        v=R('.4')
        for u in ((h-v)/2,(h+v)/2):
            r=u.exp()
            t=(4/r**2+r**2)/2
            self.assertLess(abs(t-2*v.cosh()),R('1e-75'))
            self.assertLess((2*u).cosh(),R(11)/4)

    def test_bad_exponents(self):
        with self.assertRaises(ValueError):
            theta.power_sum(C('2.1'),R(1))
        with self.assertRaises(ValueError):
            theta.compare(C(1),R(1))

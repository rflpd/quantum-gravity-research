"""E53. Replay the small certificate and test failure modes."""
import sys
from pathlib import Path
import unittest

from flint import arb as R, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_common as common
from einstein_common import T


class Common(unittest.TestCase):
    def setUp(self):
        self.old = ctx.prec
        ctx.dps = 100

    def tearDown(self):
        ctx.prec = self.old

    def test_replay(self):
        scalar, zero, one = common.check(100)
        self.assertGreater(scalar, R('3.88e18'))
        self.assertGreater(zero, R('1.043e20'))
        self.assertGreater(one, R('1.392e20'))

    def test_nodes(self):
        self.assertEqual(len(common.roots(200)), 99)
        with self.assertRaises(ValueError):
            common.roots(199)

    def test_need_double_root(self):
        root = R(4)
        f = common.divide((T-root)**2*(T+1), [root])
        self.assertTrue(f(2).contains(3))
        with self.assertRaises(ArithmeticError):
            common.divide((T-root)*(T+1), [root])

    def test_half_line(self):
        f = (T-R(13)/4)**2
        common.sign(f+R('1e-8'), 3)
        with self.assertRaises(ArithmeticError):
            common.sign(f-R('1e-8'), 3)

    def test_vacuum_spin_sign(self):
        a = R(21)/4
        q = (-2*R.pi()).exp()
        expected = a*a-2*q*((a-1)**2-2)+q*q*(a-2)**2
        actual = common.vacuum(T**0, 2)
        self.assertTrue(actual.overlaps(expected))
        self.assertLess(abs(actual-expected), R('1e-90'))

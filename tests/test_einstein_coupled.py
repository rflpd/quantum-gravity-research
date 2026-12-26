"""E63–65. Finite controls for support, constants and angular intervals."""
from pathlib import Path
import sys
import unittest

from flint import arb as R, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from einstein_laguerre import constants
from einstein_delay import example
from einstein_delay_probe import enclosed
from einstein_coupled import check


class Coupled(unittest.TestCase):
    def setUp(self):
        self.prec = ctx.prec
        ctx.dps = 85

    def tearDown(self):
        ctx.prec = self.prec

    def test_interval_margin(self):
        inside, near, ceiling, spare = constants()
        self.assertGreater(inside-ceiling, R('0.013'))
        self.assertGreater(near, inside)
        self.assertGreater(spare, R(735))

    def test_denser_rounding(self):
        pts = example(factor=8)
        self.assertEqual(len(pts), 9*72)
        for j in range(23, 32):
            block = [(x, n) for i, x, n in pts if i == j]
            for (x, n), (d, c) in zip(block, enclosed(j, 1, factor=8), strict=True):
                self.assertTrue(d.contains(x))
                self.assertTrue(c.contains(n))
                self.assertGreater(n, 0)

    def test_moving_circle_margin(self):
        p, C = 2*R.pi(), R(21)*R.pi()/4
        gain = 16*R(2).log()*(R(21)/8).sqrt()
        self.assertGreater(gain, C/2+p/2+6)

    def test_sector(self):
        ctx.dps = 230
        diff = check(1023, repair=True)
        self.assertGreater(diff, R('6.69e-73'))
        self.assertLess(diff, R('6.70e-73'))

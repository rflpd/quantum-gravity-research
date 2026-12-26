import sys
import unittest
from pathlib import Path

from flint import arb as R, ctx
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_fluid as fluid
import einstein_radial as radial
import einstein_leading as leading


class Diagonal(unittest.TestCase):
    def test_leading(self):
        with ctx.workdps(300):
            self.assertTrue(all(x>0 for x in leading.certify()))

    def test_thermal_control(self):
        with ctx.workdps(580):
            fluid.floors()
            self.assertLess(fluid.remainder(320), fluid.remainder(256))
            old=ctx.cap
            weights=fluid.solve()
            self.assertEqual(ctx.cap,old)
            self.assertEqual(len(weights),100)
            self.assertTrue(min(weights)>R('1e20'))

    def test_repair(self):
        with ctx.workdps(250):
            vac,energy=radial.response()
            self.assertTrue(vac<0 and 67<energy<68)
            self.assertTrue(radial.costs()[0]>R('2.26e23'))
            self.assertLess(radial.tail(156,9),radial.tail(156,10))
            with self.assertRaises(AssertionError):
                radial.tail(4,9)

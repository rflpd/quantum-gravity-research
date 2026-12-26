import sys
import unittest
from pathlib import Path

from flint import arb as R, arb_poly as P, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from einstein_thermal import blocks, generate, verify, certify


class Thermal(unittest.TestCase):
    def test_interval(self):
        with ctx.workdps(90):
            self.assertGreater(certify(P([1,-4,5]),R(0),R(1)),1)
            # Positive endpoints hide a negative midpoint.
            with self.assertRaises(ValueError):
                certify(P([1,-6,6]),R(0),R(1))

    def test_full_seed(self):
        with ctx.workdps(590):
            packet=generate()
        with ctx.workdps(480):
            counts=verify(packet)
            self.assertEqual(len(counts),18)
            self.assertTrue(all(type(n) is int and n>10**18 for n in counts))
            packet['coeffs'][0]='0'
            with self.assertRaises(AssertionError):
                verify(packet)

    def test_block_cost(self):
        with ctx.workdps(90):
            self.assertLess(blocks(),R('1e-99'))

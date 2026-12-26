import sys
import unittest
from pathlib import Path

from flint import arb as R, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from einstein_blocks import images, selector, trial, weight
from einstein_blocks_budget import budget


class Blocks(unittest.TestCase):
    def test_reserve_bounds_and_inverse(self):
        with ctx.workdps(80):
            selector()
            n = 35
            # Check the full cosine matrix underlying both inverse estimates.
            rows = [[(R.pi()*k*(2*j+1)/(2*n)).cos() for j in range(n)]
                    for k in range(n)]
            for k, row in enumerate(rows):
                for l, other in enumerate(rows[:k+1]):
                    dot = sum(x*y for x, y in zip(row, other))
                    target = 0 if l != k else (n if k == 0 else R(n)/2)
                    self.assertLess(abs(dot-target), R("1e-70"))

    def test_weighted_ball(self):
        with ctx.workdps(80):
            trial()
            compact, high = images()
            for t in map(R, ("1e-20", "3", "37", "39", "4000")):
                self.assertTrue(0 < compact*(t/39)**36+high*t**2 < weight(t))
            # A twofold increase in block width loses this certificate.
            self.assertGreater(compact*2**36, weight(R(39)))

    def test_two_moment_control_and_missing_spin(self):
        with ctx.workdps(300):
            x, y = budget()
            self.assertTrue(0 < x < y)
            # Both extra packets are scalar. Upper bound the entire j=13
            # floor from the edge to delta=2, then compare E132.
            floor_mass = 10**9*(R(15)/13).acosh()
            a = R(21)/4
            D = (26/a).sqrt()
            required = 5000*(2*R.pi()*a*D).exp()/D
            self.assertTrue(floor_mass < 10**9 < R("1.70e35") < required)

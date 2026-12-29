"""Small controls for interpreting angular and joint-distribution checks."""
from pathlib import Path
import sys
import unittest

from flint import acb, arb, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import einstein_thermal_transport as transport


class ReviewControls(unittest.TestCase):
    def test_direct_periodicity_does_not_transfer_to_the_image(self):
        with ctx.workdps(90):
            rows = transport.read()
            p = 2 * arb.pi()

            def direct(x, y):
                # Compute the vacuum as a product, independently of the grid code.
                q = acb(-p*y, p*x).exp()
                vacuum = (p*y*21/4).exp() * abs(1-q)**2
                return vacuum + sum(n * (-p*t*y).exp() * (2*j*x).cos_pi()
                                    for t, j, n in rows)

            y = arb(1)/2
            scale = direct(arb(0), y)
            self.assertGreater(scale, 0)

            def pair(i):
                x = arb(i)/96
                d = x*x + y*y
                return direct(x, y)/scale, direct(-x/d, y/d)/(d.sqrt()*scale)

            a, sa = pair(-1)
            b, sb = pair(95)
            self.assertLess(abs(a-b), arb("1e-60"))
            self.assertLess(abs(a-sa), arb("2e-48"))
            self.assertGreater(abs(b-sb), 450000)

    def test_equal_marginals_can_hide_disjoint_joint_support(self):
        # Rows label spin and columns label energy. Each cell counts half-units.
        left = ((1, 0), (0, 1))
        right = ((0, 1), (1, 0))
        for table in (left, right):
            self.assertEqual(list(map(sum, table)), [1, 1])
            self.assertEqual(list(map(sum, zip(*table))), [1, 1])
        with ctx.workdps(70):
            # Encode the two energies by orthogonal vectors (1, ±1)/sqrt(2).
            # Each spin block carries probability 1/2. Trace distance sums
            # half the trace norms of the differences across spin blocks.
            def distance_lower(a, b):
                total = arb(0)
                for u, v in zip(a, b, strict=True):
                    r, s = (acb(x-y)/4 for x, y in zip(u, v, strict=True))
                    total += transport.trace_lower([[r+s, r-s], [r-s, r+s]])
                return total/2

            self.assertTrue(distance_lower(left, left).is_zero())
            self.assertGreater(distance_lower(left, right), arb("0.999999"))


if __name__ == "__main__":
    unittest.main()

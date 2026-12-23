import cmath
import unittest
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import einstein_resolution as er


class Resolution(unittest.TestCase):
    def test_revival_units(self):
        # Same spin. Δ offsets 0 and 1 share a phase, offset 1/2 cancels.
        def harmonic(offset, k):
            v = offset / 2
            return cmath.exp(-2j * cmath.pi * (2*k) * v)

        self.assertAlmostEqual(harmonic(1, 1), 1)
        self.assertAlmostEqual(harmonic(.5, 1), -1)
        for size in (2, 3, 17):
            phases = [m/size for m in range(size)]
            for k in range(1, size):
                self.assertAlmostEqual(sum(harmonic(x, k) for x in phases), 0)
            mean_kernel = sum(abs(sum(harmonic(x, k) for k in range(size)))**2
                              for x in phases) / size**2
            self.assertAlmostEqual(mean_kernel, 1)

    def test_margin_and_enlargement(self):
        self.assertLess(er.SQRT2_LO**2, 2)
        self.assertGreater(er.SQRT2_HI**2, 2)
        left, right = er.ENDPOINTS
        self.assertEqual(right[0] - left[0], Q(102, 100))
        for x, u in er.ENDPOINTS:
            self.assertTrue(0 < u < 1 and x + Q(3, 2) > 0)
            self.assertGreater(er.margin_lower(x, u), Q(1, 25))
        # Enlarging the band without recomputing a valid contour fails.
        self.assertLess(er.margin_lower(*left, theta=Q(21, 10)), 0)

    def test_separated_bounds(self):
        self.assertEqual(er.separated_scaled_band(Q(0)), 1)
        for limit, target in ((Q(1, 3), Q(3, 4)), (Q(1, 5), Q(4, 5))):
            # Bound positive first term below by one and both negative
            # terms at the right endpoint, valid on the entire interval.
            lower = er.separated_scaled_band(limit) - 1/(1-limit) + 1
            self.assertGreater(lower, target)
            self.assertLessEqual(1/(1-limit) + Q(1, 2), 2)

    def test_frozen(self):
        cases = dict(er.frozen())
        for b in (2, 3, 6):
            self.assertEqual(cases[b], ("spacing",)*3)
        for b in range(7, 13):
            self.assertEqual(cases[b], ("spacing", "join", "join"))

    def test_band_endpoint_and_controls(self):
        h2 = Q(21, 2*12**2)
        self.assertEqual(er.diagnose(h2, Q(1, 4)), "join")
        # With the original E22 cutoff both steps lie below 1/(2√3).
        self.assertLess(12*max(h2, Q(1, 16)), 1)
        self.assertEqual(er.diagnose(Q(1, 36), Q(1, 3)), "undecided")
        self.assertEqual(er.diagnose(Q(1, 32), Q(1, 4), Q(2)), "undecided")
        self.assertEqual(er.diagnose(Q(1, 32), Q(1, 4)), "join")
        self.assertEqual(er.diagnose(Q(21, 2*14**2), Q(1, 5)), "undecided")


if __name__ == "__main__":
    unittest.main()

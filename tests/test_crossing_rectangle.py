"""Check the published bound and the interpolation conventions."""
from fractions import Fraction as Q
from math import cos, pi, sqrt
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from crossing_rectangle import check_constants, uniform_bound


class RectangleTests(unittest.TestCase):
    def test_constants_and_table(self):
        check_constants()
        for n, ceiling in ((24, "9.42e-5"), (32, "1.88e-9"), (40, "3.62e-14")):
            bound = uniform_bound(n, Q(2**29, 4**n))
            self.assertGreater(bound, 0)
            self.assertLess(bound, Q(ceiling))

    def test_node_noise(self):
        # n=5 gives an exact integer norm. n=6 must round upward.
        for n, norm in [(5, 3), (6, 4)]:
            self.assertEqual(uniform_bound(n, 1)-uniform_bound(n, 0), norm**2)
        for n, noise in ((1, 0), (4, -1), (3, 0.1)):
            with self.assertRaises(ValueError):
                uniform_bound(n, noise)

    def test_root_aliasing_and_amplification(self):
        # Floating diagnostics independent of the rational estimate.
        for n in (4, 7, 12):
            angles = [(2*k+1)*pi/(2*n) for k in range(n)]
            for i in range(21):
                angle = i*pi/20
                weights = [(1+2*sum(cos(j*t)*cos(j*angle)
                                    for j in range(1, n))) / n for t in angles]
                self.assertLessEqual(sum(map(abs, weights)), sqrt(2*n-1)+1e-12)
                for j in range(4*n+1):
                    value = sum(w*cos(j*t) for w,t in zip(weights, angles))
                    self.assertLessEqual(abs(value), 1+1e-12)
                    if j < n:
                        self.assertAlmostEqual(value, cos(j*angle), places=11)

    def test_rounding_including_spin_boundary(self):
        for n in (2, 3, 5):
            scale = 4**n
            for spin in range(-2*n, 2*n+1):
                low = max(Q(11, 4), abs(spin))
                for t in (low, min(low+Q(1, 17), 2*n), 2*n):
                    tick = -(-t*scale // 1)
                    rounded = Q(tick, scale)
                    self.assertTrue(low <= t <= rounded <= 2*n)
                    self.assertLess(rounded-t, Q(1, scale))


if __name__ == "__main__":
    unittest.main()

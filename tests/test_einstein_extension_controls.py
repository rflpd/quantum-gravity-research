"""Exact controls for the shared positive tail test."""
from fractions import Fraction as Q
import unittest


def residuals(a, b, additions):
    return a + len(additions), b + sum(additions)


class ExtensionControls(unittest.TestCase):
    def test_two_individual_signs_are_insufficient(self):
        a, b = -2, -5
        self.assertTrue(a < 0 and b < 0)
        self.assertGreater(b - 3*a, 0)
        # Lowering the minimum to 5/2 changes the conclusion.
        self.assertEqual(residuals(a, b, [Q(5, 2)]*2), (0, 0))

    def test_boundary_and_interior(self):
        for b, points in [(-6, [3, 3]), (-7, [3, 4])]:
            self.assertLessEqual(b - 3*(-2), 0)
            self.assertTrue(all(t >= 3 for t in points))
            self.assertEqual(residuals(-2, b, points), (0, 0))
            self.assertEqual(b == -6, all(t == 3 for t in points))

    def test_ratio_can_miss_a_zero(self):
        # (f,g)=(0,-1) must be checked even when every defined ratio is 3.
        terms = [(1, 3), (1, 3), (0, -1)]
        self.assertEqual({Q(g, f) for f, g in terms if f}, {3})
        self.assertEqual(min(g-3*f for f, g in terms), -1)
        self.assertEqual(tuple(map(sum, zip(*terms))), (2, 5))

    def test_convert_only_after_cancellation(self):
        fixed = [2**60, 1, -(2**60)]
        a, b = map(float, fixed[:2])
        self.assertEqual((a+b)+float(fixed[2]), 0)
        self.assertEqual(float(sum(fixed)), 1)


if __name__ == '__main__':
    unittest.main()

"""Small exact controls for the two integer recovery guides."""
from fractions import Fraction as Q
from itertools import product
import unittest


def det(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            -b[0]*(a[1]*c[2]-a[2]*c[1])
            +c[0]*(a[1]*b[2]-a[2]*b[1]))


class RecoveryControls(unittest.TestCase):
    def test_same_energy_rank_and_replacement(self):
        # Three observations with only two angular functions at fixed t.
        def column(t, spin):
            return (1, t, 2*Q(spin, t)**2-1)

        a, b, c = [column(3, j) for j in range(3)]
        d = column(4, 0)
        self.assertEqual(column(3, -1), b)
        self.assertEqual(det(a, b, c), 0)
        self.assertNotEqual(det(a, b, d), 0)
        # c = -3a + 4b. Replace b with c and the volume quadruples.
        self.assertEqual(c, tuple(-3*x+4*y for x, y in zip(a, b)))
        self.assertEqual(det(a, c, d), 4*det(a, b, d))

    def test_simultaneous_rounding(self):
        # Solve x+y = u, y = v. Each individual error fits a 5/4 margin.
        def cost(u, v):
            return max(abs(u-v), abs(v))

        half = Q(1, 2)
        self.assertLess(max(cost(half, 0), cost(0, 1)), Q(5, 4))
        corners = product((-half, half), (-1, 1))
        self.assertEqual(max(cost(u, v) for u, v in corners), Q(3, 2))

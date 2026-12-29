"""Small exact controls for the scope of a spin exclusion."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from einstein_spin_vertices import vertices


class SpinVertices(unittest.TestCase):
    def test_absent_spins_and_pair_parity(self):
        # Preserve count and sum of J^2. Splitting totals equally between
        # positive and negative spins requires even nonzero-spin totals.
        self.assertEqual(set(vertices([0, 8, 0], 1)), {(0, 8, 0), (6, 0, 2)})
        self.assertIn((3, 0, 1), set(vertices([0, 4, 0], 1)))
        self.assertIn((Fraction(3, 2), 0, Fraction(1, 2)), set(vertices([0, 2, 0], 1)))

    def test_single_level_exclusion_fails_for_two(self):
        old = (0, 16, 0)
        pairs = list(product(vertices(old, 1), repeat=2))

        def score(a, b):
            return a[1] + b[1] - 8

        self.assertEqual(min(score(a, b) for a, b in pairs if old in (a, b)), 8)
        self.assertEqual(min(score(a, b) for a, b in pairs), -8)
        # A paired integer zero in the interior of one segment.
        a, b = (12, 0, 4), (6, 8, 2)
        for v in (a, b):
            self.assertEqual((sum(v), v[1] + 4*v[2]), (16, 16))
            self.assertEqual((v[1] % 2, v[2] % 2), (0, 0))
        self.assertEqual(score(a, b), 0)

    def test_separate_optima_cannot_be_combined(self):
        # To make both rows vanish would require J=1 and J=2 counts
        # both zero, impossible with second moment 8.
        vs = list(vertices([0, 8, 0], 1))
        self.assertEqual([min(v[j] for v in vs) for j in (1, 2)], [0, 0])
        self.assertEqual({v[1] + 4*v[2] for v in vs}, {8})

    def test_global_moments_allow_transfer_between_levels(self):
        old = ((1, 0), (0, 1))
        moved = old[::-1]
        self.assertEqual(tuple(map(sum, zip(*old))), tuple(map(sum, zip(*moved))))
        self.assertEqual(tuple(map(sum, old)), tuple(map(sum, moved)))
        self.assertNotIn(moved[0], list(vertices(old[0], 1)))
        self.assertLess(moved[0][0], old[0][0])

    def test_boundaries_and_degenerate_support(self):
        self.assertEqual(list(vertices([0, 1, 0, 0], 2)), [(0, 1, 0, 0)])
        self.assertEqual(list(vertices([1, 2, 3], 2)), [(1, 2, 3)])
        self.assertEqual(set(vertices([1, 2], 0)), {(3, 0), (0, 3)})
        for bad in ([], [-1], [1.0]):
            with self.assertRaises(ValueError):
                list(vertices(bad, 0))

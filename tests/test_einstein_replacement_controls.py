"""Small exact comparisons of additions, replacements and shared source counts."""
from fractions import Fraction as Q
from itertools import product
import unittest


def score(moved, extra=0):
    # Rebuild the final population, including the receiving state at weight one.
    retained = sum((1 - x) * w for x, w in zip(moved, (7, 4, 3), strict=True))
    return -6 + retained + sum(moved) + extra


def bound(gains, caps, budget, price):
    return price * budget + sum(
        cap * max(0, gain - price) for gain, cap in zip(gains, caps, strict=True)
    )


class ReplacementControls(unittest.TestCase):
    def test_additions_fail_but_fractional_replacement_attains_bound(self):
        original = (0, 0, 0)
        self.assertEqual(score(original), 8)
        self.assertEqual(score(original, extra=1), 9)
        moved = (1, Q(2, 3), 0)
        self.assertEqual(score(moved), 0)
        self.assertEqual(sum(moved), Q(5, 3))
        self.assertEqual(bound((6, 3, 2), (1, 1, 1), sum(moved), 3), 8)
        self.assertLess(bound((6, 3, 2), (1, 1, 1), Q(3, 2), 3), 8)

    def test_rounded_solution_misses_an_integer_alternative(self):
        self.assertEqual(score((1, 1, 0)), -1)
        exact = [x for x in product(range(2), repeat=3) if score(x) == 0]
        self.assertEqual(exact, [(1, 0, 1)])
        # If the third source must stay fixed, even two moves cannot hit zero.
        self.assertFalse(any(x[2] == 0 for x in exact))

    def test_two_destinations_share_one_source(self):
        # Two sources with capacities one and two. The first has two routes.
        gains = (6, 5, 2)
        moves = list(product(range(2), range(2), range(3)))
        for budget in range(4):
            allowed = [x for x in moves if x[0] + x[1] <= 1 and sum(x) <= budget]
            best = max(sum(a*b for a, b in zip(gains, x, strict=True)) for x in allowed)
            upper = min(bound((6, 2), (1, 2), budget, p) for p in (0, 2, 6))
            self.assertEqual(best, upper)
            if budget == 2:
                self.assertEqual(best, 8)
                self.assertEqual(min(bound(gains, (1, 1, 2), 2, p) for p in gains), 11)

    def test_signed_gains_do_not_force_a_move(self):
        self.assertEqual(bound((-4, -2), (2, 1), 3, 0), 0)

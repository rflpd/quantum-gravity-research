"""Exact small cases for one score constrained by several shared budgets."""
from fractions import Fraction as Q
import unittest


def dot(a, b):
    return sum(u*v for u, v in zip(a, b, strict=True))


def score(x, y):
    return 3 - 2*x - 2*y


def check(rows, bounds, multipliers):
    """Return residual coefficients and margin for the two-column example."""
    residual = tuple(-2 + dot(col, multipliers) for col in zip(*rows, strict=True))
    margin = 3 - dot(bounds, multipliers)
    valid = min(multipliers) >= 0 and min(residual) >= 0 and margin > 0
    return valid, residual, margin


class SharedBudgetControls(unittest.TestCase):
    def test_different_multipliers_per_axis_miss_a_repair(self):
        rows = ((1, -1), (-1, 1))
        for index, weights in enumerate(((2, 0), (0, 2))):
            valid, residual, margin = check(rows, (1, 1), weights)
            self.assertEqual((residual[index], margin), (0, 1))
            self.assertEqual(residual[1-index], -4)
            self.assertFalse(valid)
        pair = (Q(3, 4), Q(3, 4))
        self.assertTrue(all(dot(row, pair) <= 1 for row in rows))
        self.assertEqual(score(*pair), 0)
        self.assertLess(score(1, 1), 0)
        # The required sum is a half-integer, even though (1,1) crosses zero.
        required_sum = -Q(score(0, 0), score(1, 0) - score(0, 0))
        self.assertEqual(required_sum.denominator, 2)

    def test_common_margin_and_attaining_pair(self):
        rows = ((2, 1), (1, 2))
        weights = (Q(2, 3),)*2
        pair = (Q(2, 3),)*2
        self.assertEqual(check(rows, (2, 2), weights), (True, (0, 0), Q(1, 3)))
        self.assertEqual(tuple(dot(row, pair) for row in rows), (2, 2))
        self.assertEqual(score(*pair), Q(1, 3))

    def test_asymmetric_rows_keep_both_nonzero_slack_terms(self):
        rows = ((4, 1), (0, 2))
        bounds = (3, 1)
        weights = (Q(1, 2), 1)
        valid, residual, margin = check(rows, bounds, weights)
        self.assertTrue(valid)
        self.assertEqual(residual, (0, Q(1, 2)))
        pair = (Q(1, 2), Q(1, 4))
        slack = tuple(b - dot(row, pair) for b, row in zip(bounds, rows))
        self.assertGreater(min(slack), 0)
        self.assertEqual(score(*pair), margin + dot(residual, pair) + dot(weights, slack))

    def test_zero_margin_allows_equality(self):
        rows = ((2, 1), (1, 2))
        bounds = (Q(9, 4),)*2
        self.assertEqual(check(rows, bounds, (Q(2, 3),)*2), (False, (0, 0), 0))
        pair = (Q(3, 4),)*2
        self.assertEqual(tuple(dot(row, pair) for row in rows), bounds)
        self.assertEqual(score(*pair), 0)

    def test_negative_multiplier_can_fake_a_bound(self):
        rows = ((-1, 0), (0, -1))
        self.assertEqual(check(rows, (0, 0), (-2, -2)), (False, (0, 0), 3))
        pair = (1, 1)
        self.assertTrue(all(dot(row, pair) <= 0 for row in rows))
        self.assertLess(score(*pair), 0)

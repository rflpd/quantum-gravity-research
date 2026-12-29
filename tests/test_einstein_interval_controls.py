"""Exact controls for optimizing under conditional or averaged spin moments."""
from fractions import Fraction as Q
from itertools import combinations
import unittest


SPINS = range(4)


def minimum_odd(mean):
    """One normalization and one moment give vertices on at most two spins."""
    costs = []
    for i, j in combinations(SPINS, 2):
        if i*i <= mean <= j*j:
            w = Q(mean-i*i, j*j-i*i)
            costs.append((1-w)*(i % 2) + w*(j % 2))
    return min(costs)


def integral(line, left, right):
    slope, intercept = line
    return slope*(right**2-left**2)/2 + intercept*(right-left)


class IntervalControls(unittest.TestCase):
    def test_conditional_and_global_constraints(self):
        half, threshold = Q(1, 2), Q(1, 20)
        total = Q(0)
        # Each line is evaluated at J squared. Endpoint attainability
        # extends by mixing endpoint populations because the mean is affine.
        for lo, hi, slope, offset in [
            (Q(0), half, Q(0), Q(0)), (half, Q(1), Q(1, 5), Q(-4, 5))
        ]:
            for j in SPINS:
                self.assertLessEqual(slope*j*j + offset, j % 2)
            for x in (lo, hi):
                mean = 2 + 4*x
                self.assertEqual(minimum_odd(mean), slope*mean + offset)
            total += integral((4*slope, 2*slope + offset), lo, hi)
        self.assertEqual(total, Q(1, 10))
        self.assertLess(minimum_odd(2+4*half), threshold)
        self.assertGreater(total, threshold)
        global_mean = integral((Q(4), Q(2)), Q(0), Q(1))
        self.assertEqual(minimum_odd(global_mean), 0)

    def test_omitted_spin_breaks_interpolation(self):
        # The line through spins 0 and 1 fits both, but is no lower bound.
        violations = [j for j in SPINS if j*j > j % 2]
        self.assertEqual(violations, [2, 3])

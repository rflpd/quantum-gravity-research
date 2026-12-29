"""Exact examples for coupled changes and reporting a bound on a region."""
from fractions import Fraction as Q
from itertools import product
import unittest


class TransferControls(unittest.TestCase):
    def test_rebuild_the_dependent_term(self):
        def score(x):
            return 1 - 3*x + 2*x

        self.assertEqual(score(Q(1, 3)), Q(2, 3))
        self.assertEqual(min(score(x) for x in (-Q(1, 2), Q(1, 2))), Q(1, 2))
        self.assertEqual(score(1), 0)

    def test_box_extremum_and_cancellation(self):
        # K maps (x,y) to (x+y,2x-y). Combine terms before taking magnitudes.
        for a in ((-3, 0), (-3, -Q(3, 2))):
            def change(x, y):
                return a[0]*x + a[1]*y + 2*(x+y) + Q(1, 2)*(2*x-y)

            dx, dy = change(1, 0), change(0, 1)
            loss = abs(dx)/2 + abs(dy)/3
            vertices = product((-Q(1, 2), Q(1, 2)), (-Q(1, 3), Q(1, 3)))
            self.assertEqual(min(change(*v) for v in vertices), -loss)
            self.assertEqual(dx, 0)

    def test_outside_point_can_absorb_the_entire_margin(self):
        # f = scale * D at an interior and an exterior point.
        scale = (2, 10)
        coeff = (-3, 1)
        for n in (1, 4, 32):
            def error(x):
                return ((2-x)/Q(3, 2))**n

            inside = error(1)  # monotone on [1,2]
            outside = error(Q(1, 2))
            terms = [c*s*d for c,s,d in zip(coeff, scale, (inside, outside))]
            margin = abs(sum(terms))
            self.assertEqual(outside, 1)
            self.assertLessEqual(margin/16, max(inside, outside))
            self.assertLessEqual(margin-abs(terms[1]), 0)
            if n == 32:
                self.assertGreater(margin/16, Q(1, 2))
                self.assertLess(inside, Q(1, 100000))

    def test_subtract_outside_cost_and_keep_the_scale(self):
        # The in-region coefficient is -3 and its scale is 2.
        for sign in (-1, 1):
            inside = sign*Q(1, 3)
            outside = -sign*Q(1, 10)
            margin = abs(-3*2*inside + 10*outside)
            self.assertEqual((margin-1)/6, abs(inside))

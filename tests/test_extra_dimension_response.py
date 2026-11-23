import itertools
import math
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import extra_dimension_response as r


class ExtraDimensionTests(unittest.TestCase):
    def test_closed_form_and_positive_response(self):
        for x0, j in itertools.product(r.GRID, (1, 2, 3)):
            x = x0*j
            self.assertAlmostEqual(r.response(x), 1/math.tanh(x/2), places=13)
            self.assertGreater(r.response(x), 1)
            self.assertEqual(r.response(x, "uniform"), 1)

    def test_mode_bound_and_minimum_count(self):
        for x in r.GRID:
            n = r.terms_needed(x)
            self.assertLessEqual(r.tail(x, n), r.TOL)
            self.assertGreater(r.tail(x, n-1), r.TOL)
            for j in (1, 2, 3):
                self.assertAlmostEqual(r.response(j*x)-r.tower(j*x, n), r.tail(j*x, n), delta=1e-14)

    def test_image_representation_independent_bound(self):
        for x0, j in itertools.product(r.GRID, (1, 2, 3)):
            x = j*x0
            value, bound = r.image_response(x)
            self.assertGreaterEqual(r.response(x)-value, -1e-14)
            self.assertLessEqual(r.response(x)-value, bound+1e-14)

    def test_single_fit_and_third_prediction(self):
        for x in r.GRID:
            row = r.comparison(x)
            model = row["single_mode"]
            for j in (1, 2):
                prediction = model["amplitude"]*math.exp(-j/model["lambda_over_r0"])
                self.assertAlmostEqual(prediction, row["excesses"][j-1], places=13)
            self.assertGreater(row["held_out_gap"], 0)
            self.assertLess(row["held_out_fraction_of_excess"], .25)
            self.assertAlmostEqual(r.log_discriminator(row["excesses"][0], row["excesses"][1],
                                                      model["third_excess"]), 0, places=13)

    def test_radius_recovery(self):
        for x in r.GRID:
            for estimate in r.comparison(x)["radius_over_r0_from_first_two"]:
                self.assertAlmostEqual(estimate, 1/x, places=13)

    def test_error_interval_exact_corners(self):
        bound = r.interval_halfwidth(r.EPS)
        for x in r.GRID:
            ds = [r.excess(j*x) for j in (1, 2, 3)]
            baseline = r.log_discriminator(*ds)
            shifts = [r.log_discriminator(*(d*(1+s*r.EPS) for d, s in zip(ds, signs)))-baseline
                      for signs in itertools.product((-1, 1), repeat=3)]
            self.assertAlmostEqual(min(shifts), -bound, places=13)
            self.assertAlmostEqual(max(shifts), bound, places=13)
        self.assertTrue(r.comparison(1)["excludes_single_for_fixed_1pct_intervals"])
        self.assertFalse(r.comparison(4)["excludes_single_for_fixed_1pct_intervals"])

    def test_force_derivative_and_force_tail(self):
        for x in r.GRID:
            h = 1e-4
            derivative = (r.response(x-2*h)-8*r.response(x-h)+8*r.response(x+h)-r.response(x+2*h))/(12*h)
            self.assertAlmostEqual(r.force_response(x), r.response(x)-x*derivative, delta=3e-11)
            n = r.terms_needed(x)
            finite = 1+2*math.fsum((1+k*x)*math.exp(-k*x) for k in range(1, n+1))
            self.assertAlmostEqual(r.force_response(x)-finite, r.force_tail(x, n), delta=1e-14)

    def test_long_distance_and_profile_limits(self):
        x = 3*max(r.GRID)
        self.assertLess(r.excess(x), 2e-5)
        self.assertLess(abs(r.excess(x)/(2*math.exp(-x))-1), 1e-5)
        # Fourier overlaps of a uniform source vanish at every nonzero mode.
        for n in range(1, 5):
            overlap = math.sin(2*math.pi*n)/(2*math.pi*n)
            self.assertAlmostEqual(overlap, 0, places=14)

    def test_invalid_domain(self):
        for x in (0, -1, math.inf, math.nan, True):
            with self.assertRaises(ValueError):
                r.response(x)
        for n in (-1, .5, True):
            with self.assertRaises(ValueError):
                r.tail(1, n)
        for epsilon in (-.1, 1, math.inf):
            with self.assertRaises(ValueError):
                r.interval_halfwidth(epsilon)
        with self.assertRaises(ValueError):
            r.match_single(1, 2)
        with self.assertRaises(ValueError):
            r.response(1, "unknown")


if __name__ == "__main__":
    unittest.main()

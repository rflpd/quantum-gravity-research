"""E69–71. Analytic bounds, rational cusp controls and failure cases."""
from pathlib import Path
import sys
import unittest
from flint import arb as R, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from einstein_cusp import analytic_bounds, high_control, null_control, scalar_check


class Cusp(unittest.TestCase):
    def test_exact_lattice(self):
        with ctx.workdps(210):
            for off in (0, 1):
                right, wrong, norm = null_control(off, R(2+off)/2)
                self.assertLess(right, R('2e-79'))
                self.assertGreater(wrong, R('4e-21'))
                self.assertLess(norm, R('9e22'))

    def test_constants(self):
        with ctx.workdps(50):
            bound, ratio, mass, err = analytic_bounds()
            self.assertTrue(0 < bound < 1200)
            self.assertTrue(0 < ratio < R('2e-8'))
            self.assertGreater(mass, R('8e29'))
            self.assertTrue(0 < err < R('5e-76'))

    def test_rational_response(self):
        with ctx.workdps(48):
            for q in (1, 2, 3):
                v = high_control(512, q)
                self.assertLess(abs(v-1/R(q)), R('.006'))
                self.assertGreater(abs(6*v), R('1.9'))
                self.assertLess(abs(6*v-6/R(q)), abs(5*v-6/R(q)))
            # A cutoff of order 1/y retains a non-negligible low part.
            self.assertLess(high_control(64, 1, 64**2), R('.02'))

    def test_threshold(self):
        with ctx.workdps(50):
            a, lower, upper = scalar_check()
            self.assertTrue(57 < lower < a < upper < 58)
            self.assertLess(abs(a-R('57.3085052')), R('1e-7'))

from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_relative_entropy as relative


class RelativeEntropyTests(unittest.TestCase):
    def test_primary_coefficient(self):
        self.assertAlmostEqual(relative.coefficient(1.5), 16/35, places=14)

    def test_invalid_dimensions_and_angles(self):
        for delta in (0., 1., np.nan):
            with self.assertRaises(ValueError):
                relative.coefficient(delta)
        for angle in (-.1, .5, np.nan):
            with self.assertRaises(ValueError):
                relative.bulk_quadratic(1.5, angle)

    def test_kernel_limits_and_detailed_balance(self):
        self.assertEqual(float(relative.thermal_kernel(0.)), 1.)
        self.assertEqual(float(relative.divided_factor(0.)), 1.)
        self.assertAlmostEqual(float(relative.thermal_kernel(.7)), float(relative.thermal_kernel(-.7)))
        self.assertAlmostEqual(float(relative.divided_factor(-.7)/relative.divided_factor(.7)), np.exp(-.7))

    def test_momentum_symmetries(self):
        self.assertAlmostEqual(relative.spectral_density(1.5, .7, .3), relative.spectral_density(1.5, .7, -.3))
        self.assertAlmostEqual(relative.spectral_density(1.5, .7, .3), relative.spectral_density(1.5, -.7, .3))

    def test_exact_replica_prediction(self):
        result = relative.boundary_coefficients()
        self.assertEqual(result['leading'], '16/35')
        self.assertEqual(result['radius_relative_coefficient'], '-2/3')

    def test_wick_counts(self):
        rows = relative.cycle_counts()
        self.assertEqual(rows[0]['counts'], {'0': 1, '2': 2})
        self.assertEqual(rows[1]['counts'], {'0': 1, '2': 6, '3': 8})
        self.assertEqual(sum(rows[2]['counts'].values()), 105)

    def test_explicit_matrix_contractions(self):
        result = relative.oscillator_control(.1, 12)
        self.assertLess(result['relative_error'], 1e-8)
        self.assertLess(result['trace_error'], 1e-12)

    def test_zero_angle_keeps_coefficient_but_zero_entropy(self):
        result = relative.bulk_quadratic(1.5, 0.)
        self.assertEqual(result['relative_entropy'], 0.)
        self.assertAlmostEqual(result['scaled'], 16/35, places=8)


if __name__ == '__main__':
    unittest.main()

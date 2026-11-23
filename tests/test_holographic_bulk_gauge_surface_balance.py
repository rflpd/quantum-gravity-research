import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_gauge_surface_balance as balance


class GaugeBalanceTests(unittest.TestCase):
    def test_actual_cross_current_contains_source(self):
        row = balance.local(np.array([1.2, 1.8, 2.3]), np.array([.3, -.5, .8]), 24, 48)
        np.testing.assert_allclose(row['cross'], -row['source_zeta'], rtol=1e-12, atol=1e-18)
        self.assertTrue(np.all(np.abs(row['source_zeta']) > 1e-12))

    def test_finite_four_face_balance(self):
        row = balance.integrated(24, 40, 80)
        self.assertLess(row['relative_error'], 1e-5)
        for name in ('chi1', 'chi2'):
            self.assertEqual(set(row['faces'][name]), {'inner', 'outer', 'lower_y', 'upper_y'})
            self.assertAlmostEqual(row['boundaries'][name], sum(row['faces'][name].values()))
        self.assertGreater(row['omitted_second_charge_relative_error'], 1e-3)
        self.assertGreater(row['omitted_stress_relative_error'], 1e-3)


if __name__ == '__main__':
    unittest.main()

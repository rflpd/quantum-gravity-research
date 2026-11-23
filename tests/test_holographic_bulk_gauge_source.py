import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_gauge_source as gauge


class GaugeSourceTests(unittest.TestCase):
    def test_general_vector_source_identity(self):
        rows = gauge.symbolic_controls()
        for name in ('descendant', 'conformal'):
            self.assertEqual(rows[name]['identity_residual'], ['0']*3)
            self.assertTrue(rows[name]['omitted_source_nonzero'])
            self.assertTrue(rows[name]['reversed_charge_nonzero'])

    def test_descendant_is_sourced_not_vacuum(self):
        row = gauge.symbolic_controls()['descendant']
        self.assertEqual(row['descendant_einstein_residual'], ['0']*9)
        self.assertEqual(row['trace'], '0')
        self.assertFalse(row['theta_nonzero'])
        self.assertGreater(np.linalg.norm(row['source_at_point']), 1e-4)

    def test_conformal_potential_is_not_dropped(self):
        self.assertTrue(gauge.symbolic_controls()['conformal']['theta_nonzero'])

    def test_zero_surface_metric_does_not_kill_charge(self):
        row = gauge.symbolic_controls()['bifurcation']
        self.assertEqual(row['residual'], '0')
        self.assertEqual(row['scaled_charge'], row['expected_scaled_charge'])
        self.assertNotEqual(row['delta_Q'], '0')
        self.assertNotEqual(row['contraction_theta'], '0')

    def test_actual_source_charge_sign_and_refinement(self):
        values = gauge.second_charge_density(np.array([-.4, 0., .7]), 40, 80)
        self.assertTrue(np.all(values < 0))
        fine = gauge.second_charge_density(np.array([-.4, 0., .7]), 64, 128)
        np.testing.assert_allclose(values, fine, rtol=1e-6, atol=1e-15)

    def test_coarse_grid_failure_is_retained(self):
        coarse = gauge.second_charge_density(.7, 24, 48)
        medium = gauge.second_charge_density(.7, 40, 80)
        self.assertGreater(abs(coarse/medium-1), 1e-6)


if __name__ == '__main__':
    unittest.main()

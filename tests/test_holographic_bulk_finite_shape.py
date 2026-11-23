import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_finite_shape as shape


class FiniteShapeTests(unittest.TestCase):
    def test_exact_area_pullback(self):
        row = shape.symbolic_controls()
        self.assertEqual(row['full_flow_residual'], '0')
        self.assertEqual(row['normal_plus_endpoint_residual'], '0')
        self.assertNotEqual(row['omitted_second_metric'], '0')

    def test_ambient_curvature_in_jacobi(self):
        row = shape.symbolic_controls()
        self.assertEqual(row['normal_jacobi_residual'], '0')
        self.assertNotEqual(row['curvature_omission'], '0')

    def test_direct_regular_source_metric(self):
        for y in (0., .7):
            g, h, v, dv = shape.ambient(0., 0., y)
            f, _, _ = shape.scalar_jet(0., 0., y)
            np.testing.assert_allclose(h+dv.T@g+g@dv, -shape.K*f*g, rtol=1e-12, atol=1e-15)

    def test_actual_linear_qes_force(self):
        row = shape.local_ledger(np.array([0., .4, .9, 2.]))
        np.testing.assert_allclose(row['linear_qes_residual'], 0., atol=1e-15)
        self.assertTrue(np.all(np.abs(row['curvature_force']) > 1e-8))
        np.testing.assert_allclose(row['gauge_residual'], 0., atol=1e-15)

    def test_finite_endpoints_and_shape_counting(self):
        row = shape.integral_case((40, 80, 96, 2))
        self.assertLess(row['relative_error']['gauge'], 1e-8)
        self.assertLess(row['relative_error']['stationary_shape'], 1e-8)
        self.assertGreater(row['negative_controls']['omitted_tangential_endpoint'], 1e-6)
        self.assertGreater(row['negative_controls']['double_counted_second_charge'], .01)


if __name__ == '__main__':
    unittest.main()

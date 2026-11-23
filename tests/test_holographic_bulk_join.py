import sys
import unittest
import json
from fractions import Fraction
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_join as join


class JoinTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = join.source_controls()
        cls.kernels = join.kernel_controls()
        cls.coarse = join.composite_join(16, .08)
        cls.fine = join.composite_join(24, .08)
        cls.uniform = [join.rectangle_join(n, .08) for n in (64, 96)]

    def test_source_plane_values(self):
        self.assertTrue(all(r['plane_value_relative_error'] < 1e-7 for r in self.sources))

    def test_source_plane_gradients(self):
        self.assertTrue(all(r['plane_gradient_relative_error'] < 1e-7 for r in self.sources))

    def test_independent_gradient_differentiation(self):
        self.assertTrue(all(r['differentiated_gradient_relative_error'] < 1e-12 for r in self.sources))

    def test_source_refinement(self):
        self.assertTrue(all(r['global96_relative_error'] < 1e-7 for r in self.sources))

    def test_coarse_source_failure_retained(self):
        self.assertGreater(self.sources[-1]['global32_relative_error'], 1e-7)

    def test_source_time_reflection(self):
        self.assertEqual(join.source_jet(0, 2.1, .2)[1][0], 0)
        a, da = join.source_jet(.2, 2.1, .2)
        b, db = join.source_jet(-.2, 2.1, .2)
        self.assertAlmostEqual(a, b)
        np.testing.assert_allclose(da, db*np.array([-1, 1, 1]), rtol=1e-13)

    def test_complex_source_conjugation(self):
        a, da = join.source_jet(.08j, 2.1, .2)
        b, db = join.source_jet(-.08j, 2.1, .2)
        self.assertAlmostEqual(a, b.conjugate())
        np.testing.assert_allclose(da, db.conjugate(), rtol=1e-13)

    def test_complex_endpoint_time_gradient_retained(self):
        self.assertGreater(abs(join.source_jet(.08j, 2.1, .2)[1][0]), 1e-8)

    def test_kernel_high_precision(self):
        self.assertTrue(all(r['relative_error'] < 1e-10 for r in self.kernels))

    def test_kernel_trace(self):
        self.assertTrue(all(r['trace_relative_error'] < 1e-10 for r in self.kernels))

    def test_archived_kernel_translation(self):
        point = (.3, 1.7, -.2)
        actual = join.ward.bitensor(*join.kernel_geometry(point, .12, join.ward.EXTERNAL), (1, 1))
        np.testing.assert_allclose(actual, join.ward.kernel(point, .12), rtol=1e-13)

    def test_join_trace(self):
        for key in ('initial', 'endpoint'):
            self.assertLess(join.observation_trace(self.fine[key]), 1e-10)

    def test_local_join_time_parity(self):
        positive = join.join_density(2.1, .2, .08)
        negative = join.join_density(2.1, .2, .08, (-.2, 2.4, .35))
        parity = np.array([1, -1, -1, 1, 1, 1])
        for a, b in zip(positive, negative):
            np.testing.assert_allclose(a, b*parity, rtol=1e-12, atol=1e-16)

    def test_distinct_finite_regulator_endpoints(self):
        self.assertGreater(join.refinement(self.fine, {'initial': self.fine['endpoint']}, 'initial'), .01)

    def test_composite_spatial_convergence(self):
        for key in ('initial', 'endpoint'):
            self.assertLess(join.refinement(self.coarse, self.fine, key), 1e-5)

    def test_uniform_quadrature_failure_retained(self):
        self.assertGreater(join.refinement(*self.uniform, 'endpoint'), 1e-5)

    def test_causal_support_inside_rectangle(self):
        for support, domain in zip(join.causal_box(), join.RECTANGLE):
            self.assertGreater(support[0], domain[0])
            self.assertLess(support[1], domain[1])

    def test_invalid_source_domain(self):
        for r in (1, 0, np.nan, np.inf):
            with self.assertRaises(ValueError):
                join.source_jet(0, r, .2)

    def test_invalid_regulator(self):
        for e in (0, -1, np.nan, np.inf):
            with self.assertRaises(ValueError):
                join.kernel_geometry((0, 2, .2), e)

    def test_polar_invariant(self):
        self.assertTrue(all(r['invariant_error'] < 1e-13 for r in join.polar_controls()))

    def test_polar_jacobian(self):
        self.assertTrue(all(r['jacobian_relative_error'] < 1e-13 for r in join.polar_controls()))

    def test_window_preserves_causal_ball(self):
        t, r, _ = join.OBSERVATION
        null = np.arccosh(1/np.sqrt(1-(r*r-1)*np.sinh(t)**2))
        self.assertEqual(join.polar_window(null), 1.)
        self.assertEqual(join.polar_window(.8), 0.)
        self.assertTrue(0 < join.polar_window(.65) < 1)

    def test_source_hessian_differentiation(self):
        self.assertTrue(all(r['differentiated_relative_error'] < 1e-8 for r in join.hessian_controls()))

    def test_source_scalar_equation(self):
        self.assertTrue(all(r['scalar_relative_error'] < 1e-10 for r in join.hessian_controls()))

    def test_constant_finite_parts(self):
        for j in range(3):
            self.assertEqual(join.finite_part_moments(0, j)[0], Fraction(2, 1-2*j))

    def test_linear_finite_parts(self):
        for j in range(3):
            a, b = join.finite_part_moments(1, j)
            self.assertEqual((a+b)/2, Fraction(2, 3-2*j))

    def test_quadratic_finite_parts(self):
        for j in range(3):
            a, b, c = join.finite_part_moments(2, j)
            self.assertEqual(3*a/8+b/2+c/8, Fraction(2, 5-2*j))

    def test_finite_part_refinement(self):
        a, b = join.finite_part_join(12, 64), join.finite_part_join(20, 96)
        self.assertLess(join.refinement(a, b, 'components'), 1e-6)

    def test_finite_part_trace(self):
        self.assertLess(join.finite_part_join(20, 96)['trace_relative_error'], 1e-8)

    def test_small_time_prediction(self):
        rows = join.small_time_controls()
        self.assertTrue(all(a['relative_error'] > b['relative_error'] for a, b in zip(rows, rows[1:])))
        self.assertLess(rows[-1]['relative_error'], .002)

    def test_actual_cap_face_broadcast_and_endpoint(self):
        row = join.cap_ward(16)
        self.assertEqual(len(row['faces']), 6)
        self.assertTrue(np.isfinite(row['volume']))
        self.assertLess(row['imaginary_residue'], 1e-12)
        self.assertGreater(row['frozen_join_relative_error'], .01)

    def test_saved_row_replay(self):
        join.verify_report(json.loads(json.dumps(self.fine)), self.fine)

    def test_original_metadata_failure_retained(self):
        legacy = dict(self.fine, panels=join.PANELS)
        with self.assertRaisesRegex(AssertionError, 'Report type changed'):
            join.verify_report(json.loads(json.dumps(legacy)), legacy)


if __name__ == '__main__':
    unittest.main()

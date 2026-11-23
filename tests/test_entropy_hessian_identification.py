from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_hessian_identification as hessian


class HessianIdentificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.algebra = hessian.algebra_control()

    def test_kernel_limits_and_large_frequencies(self):
        self.assertEqual(hessian.g_kernel(1.), 1.)
        self.assertEqual(hessian.k_kernel(0.), 1.)
        z = np.array([0., 1e-9, .1, 1., 100., 2000.])
        k = hessian.k_kernel(z)
        np.testing.assert_array_equal(k, hessian.k_kernel(-z))
        self.assertTrue(np.all((k >= 0) & (k <= 1)))
        self.assertTrue(np.all(np.diff(k) <= 0))
        x = np.array([.01, .9, 1., 1.000000001, 2., 100.])
        np.testing.assert_allclose(np.sqrt(x)*hessian.g_kernel(x), hessian.k_kernel(np.log(x)), rtol=1e-13)

    def test_invalid_kernel_inputs(self):
        for value in (0., -1., float('nan'), float('inf')):
            with self.assertRaises(ValueError):
                hessian.g_kernel(value)
        for value in (float('nan'), float('inf'), -float('inf')):
            with self.assertRaises(ValueError):
                hessian.k_kernel(value)

    def test_restricted_density_and_integral(self):
        for row in self.algebra['rows']:
            self.assertLess(row['direct_error'], 2e-11)
            self.assertLess(row['integral_error'], 2e-11)

    def test_complex_tomita_orientation(self):
        rows = self.algebra['rows']
        self.assertLess(max(r['tomita_form_error'] for r in rows), 2e-11)
        self.assertLess(max(r['tomita_invariance_error'] for r in rows), 2e-11)
        self.assertGreater(max(r['wrong_antilinear_error'] for r in rows), 1e-6)

    def test_noninvariance_and_wrong_shortcuts(self):
        rows = self.algebra['rows']
        self.assertTrue(all(r['modular_noninvariance'] > 1e-6 for r in rows[1:-1]))
        self.assertGreater(max(r['wrong_Riesz_error'] for r in rows), 1e-6)
        self.assertGreater(max(r['wrong_function_compression_error'] for r in rows), 1e-6)

    def test_positive_galerkin_variation(self):
        self.assertGreaterEqual(np.min(self.algebra['resolvent_increments']), -2e-12)
        for row in self.algebra['rows']:
            for value in row['resolvents']:
                self.assertLess(value['variational_error'], 2e-11)
                self.assertLess(value['solve_residual'], 2e-11)

    def test_bounded_L2_identity(self):
        self.assertLess(self.algebra['bounded_kernel_error'], 2e-11)
        self.assertLessEqual(self.algebra['bounded_kernel_D2'], self.algebra['relative_L2_upper_bound'])

    def test_symbolic_sector_and_measure(self):
        self.assertEqual(set(hessian.sector_algebra().values()), {'0'})

    def test_scalar_sector_normalization(self):
        for setting in ((.5, .7, .08), (1.5, .7, .04), (.5, -.7, .02)):
            row = hessian.scalar_control(*setting)
            self.assertLess(row['relative_error'], 2e-11)
            self.assertAlmostEqual(row['wrong_normalization_relative_error'], 1., places=12)
            self.assertFalse(row['quadrature_accuracy_claimed'])

    def test_physical_strip_required(self):
        with self.assertRaises(ValueError):
            hessian.scalar_control(0., 0., .9)

    def test_scope_flags_and_replay(self):
        rows = hessian.physical_certificates()
        self.assertEqual(len(rows), 9)
        for row in rows:
            self.assertFalse(row['rigorous_floating_quadrature_error_bound'])
            self.assertFalse(row['certified_numeric_interval_for_full_entropy'])
        with self.assertRaises(AssertionError):
            hessian.domain.compare(dict(novelty_established=False), dict(novelty_established=True))


if __name__ == '__main__':
    unittest.main()

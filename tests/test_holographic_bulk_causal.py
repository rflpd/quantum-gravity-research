import sys
import unittest
from pathlib import Path

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_causal as causal


class CausalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rindler = causal.rindler_controls()
        cls.canonical = causal.canonical_controls()
        cls.projector = causal.projector_discontinuity_controls()

    def test_realtime_source_receipts(self):
        self.assertEqual(causal.realtime_source()['version_date'], '2008-07-23')

    def test_scalar_modular_pole(self):
        self.assertTrue(all(r['scalar_relative_error'] < 1e-30 for r in self.rindler))

    def test_boost_derivative(self):
        self.assertTrue(all(r['boost_relative_error'] < 1e-30 for r in self.rindler))

    def test_tensor_modular_pole(self):
        self.assertTrue(all(r['tensor_relative_error'] < 1e-25 for r in self.rindler))
        self.assertTrue(all(r['tensor_norm'] > 1e-8 for r in self.rindler))

    def test_hessian_constructor_nonzero(self):
        with mp.workdps(30):
            coords = list(map(mp.mpf, ('0', '2', '.3')))
            h = causal.covariant_hessian_minus_metric(lambda t, r, y: mp.mpf(1), coords)
            self.assertEqual(h[0, 0], 3)
            self.assertAlmostEqual(float(h[1, 1]), -1/3)
            self.assertEqual(h[2, 2], -4)

    def test_regulated_discontinuity(self):
        self.assertTrue(all(r['regulated'][-1]['relative_error'] < 1e-2 for r in self.rindler))

    def test_regulator_convergence(self):
        for row in self.rindler:
            errors = [r['relative_error'] for r in row['regulated']]
            self.assertTrue(all(a > b for a, b in zip(errors, errors[1:])))

    def test_wightman_order(self):
        self.assertTrue(all(r['reversed_order_relative_error'] > 1 for r in self.rindler))

    def test_pointwise_zero_fails(self):
        self.assertTrue(all(abs(complex(*r['pole'])) > 1e-8 for r in self.rindler))

    def test_fold(self):
        self.assertTrue(all(c['fixed_error'] < 1e-7 for r in self.canonical['cases'] for c in r['checks']))

    def test_fold_orientation(self):
        for beta in (None, 2.):
            for time in (.3, 1.1):
                self.assertLess(abs(causal.fold(time, beta)+causal.fold(-time, beta)), 1e-14)

    def test_preparation_cancellation_in_commutator(self):
        self.assertTrue(all(max(c['state_difference'], c['interacting_error']) < 1e-7
                            for r in self.canonical['cases'] for c in r['checks']))

    def test_preparation_required_in_wightman(self):
        result = self.canonical['equal_time_wightman']
        self.assertGreater(result['difference'], 1e-3)
        self.assertLess(abs(complex(*result['fixed_state'])), 1e-10)

    def test_canonical_half_and_sign(self):
        self.assertTrue(all(min(r['reversed_sign_difference'], r['omitted_half_difference']) > 1e-6
                            for r in self.canonical['cases']))

    def test_actual_projector_nonzero(self):
        self.assertTrue(all(abs(r['analytic_limit']) > 1e-4 for r in self.projector))

    def test_actual_projector_continuation(self):
        self.assertTrue(all(r['checks'][-1]['relative_error'] < 1e-6 for r in self.projector))
        for row in self.projector:
            errors = [r['relative_error'] for r in row['checks']]
            self.assertTrue(all(a > b for a, b in zip(errors, errors[1:])))

    def test_actual_full_kernel_equation(self):
        self.assertTrue(all(r['full_kernel_equation_error'] < 1e-40 for r in self.projector))

    def test_exclude_horizon_and_source_poles(self):
        for rho in (1, 0, -1, mp.inf, mp.nan):
            with self.assertRaises(ValueError):
                causal.geometry(rho, 0)
        for tau in (0, 2*mp.pi, -1, mp.nan):
            with self.assertRaises(ValueError):
                causal.tau_check(tau)
        with self.assertRaises(ValueError):
            causal.regulated_integral(0, 2, 0, 1, 0)


if __name__ == '__main__':
    unittest.main()

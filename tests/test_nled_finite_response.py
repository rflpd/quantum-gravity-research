from fractions import Fraction as F
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import nled_finite_response as finite

LEDGER = finite.ROOT/'data/derived/nled-finite-v1/finite_20260918T220208261867Z.json'
LEDGER_HASH = '69917816b3b1da598e2e3fe1251e428531eb9452995afc7d0250475f6512651f'
FAILED = finite.ROOT/'data/derived/nled-finite-v1/finite_20260918T220035462090Z.json'
FAILED_HASH = 'a6f60ef3eedb3d9f5598e02860739ebb12717a149194ef06d1d232568cc49f31'


class NLEDFiniteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = finite.load_config()
        for path, expected in ((LEDGER, LEDGER_HASH), (FAILED, FAILED_HASH)):
            if finite.digest(path.read_bytes()) != expected:
                raise ValueError('Immutable finite-response fixture changed')
        cls.result = json.loads(LEDGER.read_text())['result']

    def test_frozen_inputs(self):
        with patch.object(finite, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                finite.load_config()

    def test_exact_integral_and_endpoint_holdout(self):
        root, a, b = F(2, 3), F(2, 125), F(3, 125)
        row = finite.exact_response(root, a, b)
        self.assertTrue(row['checks_pass'])
        self.assertEqual(row['Kgg'], finite.candidate(root, a, b))
        self.assertNotEqual(row['without_surface'], row['Kgg'])
        self.assertEqual(row['Kgg']-row['without_surface'], -row['surface']/5)
        self.assertTrue(all(n >= 2 for n in row['density']))

    def test_fresh_high_precision_integral_and_moving_horizon(self):
        row = finite.high_precision_checks('2/3', '1/200', '3/500', self.config['calculation'])
        self.assertTrue(row['checks_pass'])
        self.assertLess(row['integral_error'], 1e-22)
        self.assertLess(row['horizon_slope_error'], 1e-22)

    def test_fresh_radial_solve_holdout(self):
        config = dict(self.config['calculation'], solvers=['DOP853'], horizon_offsets=[0.0002], radii=[3, 5])
        row = finite.radial_checks('2/3', '1/200', '3/500', config)
        self.assertTrue(row['checks_pass'])
        self.assertLess(row['maximum_error'], 1e-8)

    def test_rational_series_recurrence_and_zero_horizon_value(self):
        series, residuals = finite.horizon_series('2/3', '2/125', '3/125', 7)
        np.testing.assert_array_equal(series[0], [F(0), F(0)])
        self.assertTrue(all(value == 0 for row in residuals for value in row))
        source = finite.source_powers('2/3', '2/125', '3/125')
        np.testing.assert_array_equal(series[1], sum(source.values())/(1-F(4, 9)))

    def test_source_is_full_operator_variation(self):
        with mp.workdps(65):
            root, a, b = map(finite.logarithm.number, ('2/3', '1/200', '3/500'))
            eta = root*root
            powers = finite.source_powers('2/3', '1/200', '3/500')
            for r in (mp.mpf('1.5'), mp.mpf('3.25')):
                p = mp.matrix(finite.rn_column(r, root)[0].tolist())
                dV = mp.matrix([[mp.diff(lambda eps:finite.logarithm.full_potential(1/r, eta, eps*a, eps*b)[i, j], 0)
                                 for j in range(2)] for i in range(2)])
                derivative = mp.matrix([mp.diff(lambda q:-a*eta/(5*q**6)*finite.rn_column(q, root)[1][i], r)
                                        for i in range(2)])
                expected = mp.matrix([sum(finite.logarithm.number(v[i])*r**n for n, v in powers.items())
                                      for i in range(2)])
                self.assertLess(max(abs(v) for v in dV*p-derivative-expected), mp.mpf('1e-55'))

    def test_Dirac_sign_and_known_special_cases(self):
        for root in ('1/4', '1/2', '3/4', '2/3'):
            eta, a = F(root)**2, F(1, 100)
            restricted = finite.candidate(root, a, 0)
            full = finite.candidate(root, a, 7*a/4)
            self.assertLess(restricted, 0)
            self.assertGreater(full, 0)
            self.assertEqual(full, a*eta*(150-90*eta+24*eta*eta)/25)
            self.assertEqual(finite.candidate(root, 0, 0), 0)
            self.assertEqual(finite.exact_response(root, 0, a)['surface'], 0)
        self.assertEqual(finite.candidate('1/2', '1/100', '7/400'), F(129, 10000))

    def test_metric_electric_source_tail_must_be_subtracted(self):
        with mp.workdps(60):
            root = mp.mpf('0.5')
            eta, mu, source_e = root*root, 1+root*root, mp.mpf('0.3')
            K = finite.logarithm.number(finite.candidate('1/2', '1/100', '7/400'))
            # x^3 H from the full RN source plus a decaying gravitational master.
            scaled_H = lambda x:(1-mu*x+eta*x*x)*(4-3*root*source_e*x+root*eta*source_e*x**3-K*x**5)
            coefficient = mp.diff(scaled_H, 0, 5)/mp.factorial(5)
            self.assertLess(abs(coefficient-(-K+root*eta*eta*source_e)), mp.mpf('1e-55'))
            self.assertGreater(abs(coefficient+K), mp.mpf('1e-4'))
            metric_background = lambda x:-mp.mpf('0.01')*eta*x**6/5*4
            self.assertEqual(mp.diff(metric_background, 0, 5), 0)

    def test_formal_extremal_check_is_not_extremal_solution(self):
        row = finite.formal_source_comparison({'Rplus':'7/5', 'kappa':'3/7', 'e':'2/3', 'c2':'1/300'})
        self.assertTrue(row['checks_pass'])
        self.assertFalse(row['controlled_extremal_solution'])
        with self.assertRaisesRegex(ValueError, 'nonextremal'):
            finite.candidate(1, '1/100', 0)

    def test_failed_precision_run_retained(self):
        report = json.loads(FAILED.read_text())
        self.assertEqual(report['status'], 'CHECK_FAILURES_PRESERVED')
        self.assertFalse(report['result']['all_calculation_checks_pass'])
        self.assertEqual(sum(not row['high_precision']['checks_pass'] for row in report['result']['cases']), 12)
        self.assertTrue(all(row['radial']['checks_pass'] for row in report['result']['cases']))

    def test_saved_checks_and_negative_controls(self):
        self.assertEqual(len(self.result['cases']), 15)
        integrations = 0
        for row in self.result['cases']:
            self.assertTrue(row['checks_pass'])
            self.assertIsNot(row['omitted_endpoint_rejected'], False)
            self.assertIsNot(row['omitted_tail_rejected'], False)
            for run in row['radial']['runs']:
                integrations += 1
                self.assertEqual(len(run['samples']), 3)
        self.assertEqual(integrations, 60)
        self.assertEqual(len(self.result['formal_source_comparisons']), 3)

    def test_scope_still_conditional(self):
        self.assertTrue(self.result['finite_fixed_master_basis_gg_checked'])
        self.assertFalse(self.result['novelty_claim'])
        for key in ('full_finite_Love_matrix', 'gauge_worldline_contact_matching', 'full_EFT_remainder_bound',
                    'lifetime', 'observational_sensitivity'):
            self.assertIsNone(self.result[key])

    def test_invalid_domain(self):
        for root, a, b in ((0, 1, 1), ('3/2', 1, 1), ('1/2', -1, 1)):
            with self.assertRaises(ValueError):
                finite.candidate(root, a, b)
        with self.assertRaises(ValueError):
            finite.horizon_series('1/2', 0, 0, 0)


if __name__ == '__main__':
    unittest.main()

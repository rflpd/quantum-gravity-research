import json
import math
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import strong_field_background as background


class StrongFieldBackgroundTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = background.load_config()
        cls.c = cls.config['calculation']
        cls.result, cls.timings = background.calculate(cls.config)

    def test_frozen_inputs_and_sources(self):
        with patch.object(background, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                background.load_config()

    def test_fixed_scope_and_unknowns(self):
        self.assertTrue(self.result['all_calculation_checks_pass'])
        self.assertEqual(len(self.result['field_checks']), 4)
        self.assertEqual(len(self.result['recipes']), 12)
        self.assertLessEqual(self.result['workers'], 4)
        self.assertFalse(self.result['novelty_claim'])
        self.assertFalse(self.result['coupled_tidal_equation_reproduced'])
        for key in ('complete_validity', 'lifetime', 'far_zone_tidal_response'):
            self.assertIsNone(self.result[key])
            self.assertTrue(all(row[key] is None for row in self.result['recipes']))
        json.dumps(self.result, allow_nan=False)

    def test_regular_kernel_and_weak_coefficients(self):
        self.assertEqual(background.regular_kernel(0), 0)
        z = 1e-8
        self.assertAlmostEqual(background.regular_kernel(z)/(z*z), 1/45, places=15)
        weak = self.result['field_checks'][0]['weak_corner']
        self.assertLess(abs(weak['H_over_chi2_45']-1), 1e-4)
        self.assertLess(abs(weak['F_over_chi2_75']-1), 1e-4)

    def test_independent_proper_time_and_radial_quadratures(self):
        for row in self.result['field_checks']:
            for key in ('H_relative_error', 'F_relative_error', 'last_radial_pair_relative_error'):
                self.assertLess(row[key], 1e-8)
            self.assertEqual([x['order'] for x in row['radial_fixed']], [48, 96, 192])
            self.assertGreater(row['H'], 0)
            self.assertGreater(row['F'], 0)

    def test_radial_integral_obeys_einstein_source_identity(self):
        chi, h = 1., 1e-3
        F = background.radial_F(chi)[0]
        derivative = (background.radial_F(chi+h)[0]-background.radial_F(chi-h)[0])/(2*h)
        expected = 3*background.magnetic_H(chi)
        self.assertLess(abs(F+2*chi*derivative-expected)/expected, 1e-6)

    def test_weak_field_einstein_coefficient(self):
        # Integrating r^-8 energy density gives 1/5, with the 3 in F.
        self.assertAlmostEqual(3*(1/45)/5, 1/75, places=17)
        g, eta, chi, r, kappa = .3, .5, .01, 1., 1.
        Q = math.sqrt(2*eta)*r/kappa
        mass4 = g*g*Q*Q/(chi*chi*r**4)
        c2 = 1/(1440*math.pi**2*mass4)
        from_action = -4*kappa*kappa*g**4*Q**4*c2/(5*r**6)
        from_field = -(g*g/(12*math.pi**2))*eta*chi*chi/75
        self.assertLess(abs(from_action/from_field-1), 1e-14)

    def test_beta_matrix_is_only_a_source_consistency_control(self):
        np.testing.assert_allclose(background.inner_beta2(1), background.extremal_beta(2), rtol=1e-15)
        np.testing.assert_allclose(background.inner_beta2(1), np.array([[8,-18],[-18,29]])/5, rtol=1e-15)
        np.testing.assert_array_equal(background.inner_beta2(0), np.zeros((2,2)))
        self.assertLess(np.linalg.det(background.inner_beta2(1)), 0)

    def test_bad_extrapolations_are_detected(self):
        self.assertTrue(self.result['weak_truncation_strong_field_rejected'])
        self.assertTrue(self.result['four_pi_weak_loop_rejected'])
        rows = [row for row in self.result['recipes'] if row['g'] == 4*math.pi]
        self.assertTrue(all(row['diagnostics']['loop'] == 1 for row in rows))
        self.assertTrue(all(not row['necessary_screen_pass']['action'] for row in rows))

    def test_near_extremal_nonuniformity_is_not_hidden(self):
        rows = [row for row in self.result['recipes'] if row['g'] == .3]
        self.assertTrue(rows[0]['all_necessary_pass'])
        self.assertTrue(all(not row['necessary_screen_pass']['horizon_gap'] for row in rows[1:]))
        for row in rows:
            self.assertAlmostEqual(row['diagnostics']['horizon_gap'],
                                   row['delta_rplus_over_rplus']/(1-row['eta']), places=10)
            self.assertLess(row['f1_horizon'], 0)

    def test_charge_field_and_curvature_normalization(self):
        for row in self.result['recipes']:
            reconstructed = row['g']*math.sqrt(2*row['eta'])/(row['kappa_m']*row['m_rplus'])
            self.assertAlmostEqual(reconstructed/row['chi'], 1, places=14)
            eta = row['eta']
            K = 48*((1+eta)/2)**2-96*((1+eta)/2)*eta+56*eta**2
            self.assertAlmostEqual(math.sqrt(K)/row['m_rplus']**2,
                                   row['diagnostics']['curvature'], places=18)

    def test_inner_source_has_a_finite_validity_interval(self):
        for row in self.result['recipes']:
            lo, hi = row['inner_source_radius_interval_over_rplus']
            self.assertEqual(lo, 3)
            self.assertAlmostEqual(row['chi']/hi**2, 10, places=12)
            self.assertGreater(hi, lo)

    def test_invalid_domains(self):
        for value in (-1, 0, float('inf'), float('nan')):
            with self.assertRaises(ValueError):
                background.magnetic_H(value)
        for value in (-1, float('nan')):
            with self.assertRaises(ValueError):
                background.regular_kernel(value)
        for ell in (1, 2.5):
            with self.assertRaises(ValueError):
                background.extremal_beta(ell)
        field = self.result['field_checks'][-1]
        for eta in (0, 1, -1):
            with self.assertRaises(ValueError):
                background.recipe(.3, eta, field, self.c)


if __name__ == '__main__':
    unittest.main()

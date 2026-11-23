import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import lightfront_response as response


class LightfrontResponseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = response.load_config()
        cls.c = cls.config['calculation']
        cls.result, cls.timings = response.calculate(cls.config)

    def test_frozen_inputs(self):
        with patch.object(response, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                response.load_config()

    def test_fixed_batch_and_uncomputed_claims(self):
        self.assertTrue(self.result['all_checks_pass'])
        self.assertEqual(len(self.result['vertex_rows']), 144)
        self.assertEqual(len(self.result['mass_rows']), 8)
        self.assertEqual(len(self.result['flat_checks']['spectral']), 16)
        self.assertEqual(len(self.result['flat_checks']['laplace']), 3)
        self.assertEqual(len(self.result['pulse_rows']), 6)
        self.assertLessEqual(self.result['workers_used'], 6)
        self.assertFalse(self.result['novelty_claim'])
        for key in ('curved_coincident_contact_terms', 'self_consistent_metric_solution', 'black_hole_QNM_shift'):
            self.assertIsNone(self.result[key])
        json.dumps(response.serial(self.result), allow_nan=False)

    def test_absolute_prefactor_and_hermite(self):
        for row in self.result['vertex_rows']:
            self.assertLess(row['scaled_error'], mp.mpf('1e-32'))
            self.assertLess(row['Hermite_scaled_error'], mp.mpf('1e-11'))
            if row['observer_polarization'] != row['source_polarization']:
                self.assertLess(abs(row['closed_integrand']), mp.mpf('1e-32'))

    def test_missing_normalizations_are_detected(self):
        self.assertTrue(all(self.result['negative_controls_detected'].values()))
        for row in self.result['vertex_rows']:
            if row['h'] == 0 or row['source_polarization'] == 'cross':
                self.assertLess(row['omitted_longitudinal_error'], mp.mpf('1e-32'))

    def test_mass_contour_and_damped_original_integral(self):
        self.assertEqual(sum(row['damped_xi_integral'] is not None for row in self.result['mass_rows']), 2)
        for row in self.result['mass_rows']:
            self.assertLess(row['scaled_error'], mp.mpf('1e-32'))

    def test_massless_spatial_kernel_is_not_zero(self):
        with mp.workdps(50):
            self.assertLess(abs(response.mass_function(0)-mp.mpf(1)/30), mp.mpf('1e-45'))
            value = response.kernel(0, mp.mpf('.5'), 2, 0, 'cross')
            self.assertLess(abs(value+4/(15*mp.pi**2)), mp.mpf('1e-45'))
            self.assertGreater(abs(value), mp.mpf('.01'))

    def test_flat_cut_sign_and_threshold(self):
        for row in self.result['flat_checks']['spectral']:
            self.assertLess(row['scaled_error'], mp.mpf('1e-32'))
            if row['q'].imag == 0:
                if row['q'].real < -4:
                    self.assertGreater(mp.im(row['from_lightfront_finite_part']), 0)
                else:
                    self.assertLess(abs(mp.im(row['from_lightfront_finite_part'])), mp.mpf('1e-32'))

    def test_finite_part_laplace_and_small_argument(self):
        for row in self.result['flat_checks']['laplace']:
            self.assertLess(row['scaled_error'], mp.mpf('1e-32'))
        with mp.workdps(50):
            r = mp.mpf('1e-40')
            self.assertLess(abs(response.finite_part_ratio(r)/r**3-mp.mpf(1)/6), mp.mpf('1e-35'))

    def test_flat_frequency_reparametrization(self):
        rows = self.result['flat_checks']['spectral']
        for first, second in zip(rows[::2], rows[1::2]):
            self.assertEqual(first['q'], second['q'])
            self.assertLess(abs(first['from_lightfront_finite_part']-second['from_lightfront_finite_part']), mp.mpf('1e-32'))

    def test_local_phase_matches_independent_action(self):
        self.assertFalse(self.result['local_matching']['global_curved_integral_performed'])
        for row in self.result['local_matching']['rows']:
            self.assertLess(row['absolute_phase_error'], mp.mpf('1e-30'))

    def test_delayed_pulse_convergence_and_flat_difference(self):
        for row in self.result['pulse_rows']:
            self.assertEqual([x['order'] for x in row['rows']], [24, 48, 96])
            self.assertEqual(row['source_U_support'], [mp.mpf('.25'), mp.mpf('.75')])
            for field in row['last_pair_relative_errors'].values():
                self.assertLess(max(field.values()), mp.mpf('1e-8'))
            if row['h'] == 0:
                self.assertTrue(all(value == 0 for value in row['rows'][-1]['curved_minus_flat_delta_stress'].values()))
            self.assertIsNone(row['full_physics_error_bound'])

    def test_kernel_mass_dimension(self):
        with mp.workdps(50):
            first = response.kernel(1, mp.mpf('.5'), 2, 1, 'plus')
            second = response.kernel(mp.mpf('.25'), 1, 1, mp.mpf('.5'), 'plus')
            self.assertLess(abs(second-first/32), mp.mpf('1e-45'))

    def test_invalid_domains(self):
        for h, U, omega in ((-1, 1, 1), (1, 0, 1), (1, 2, 1), (1, 1, 0)):
            with self.assertRaises(ValueError):
                response.background(h, U, omega)
        for z in (complex(1, 1), -1, 'nan'):
            with self.assertRaises(ValueError):
                response.mass_function(z)
        with self.assertRaises(ValueError):
            response.flat_subtracted(1+1j, 1)
        with self.assertRaises(ValueError):
            response.kernel(1, 1, 1, -1, 'plus')
        with self.assertRaises(ValueError):
            response.kernel(1, 1, 1, 1, 'invalid')


if __name__ == '__main__':
    unittest.main()

import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import separated_stress_response as response


class SeparatedStressResponseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = response.load_config()
        response.load_sources()
        cls.result = response.calculate(cls.config)

    def test_frozen_inputs(self):
        with patch.object(response, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                response.load_sources()

    def test_all_fixed_rows_and_null_claims(self):
        self.assertTrue(self.result['all_checks_pass'])
        self.assertEqual(len(self.result['point_rows']), 18)
        self.assertEqual(len(self.result['control_rows']), 2)
        self.assertEqual(len(self.result['smearing_rows']), 4)
        for key in ('full_distributional_contact_terms', 'full_gravitational_response', 'black_hole_QNM_shift'):
            self.assertIsNone(self.result[key])
        self.assertFalse(self.result['novelty_claim'])
        json.dumps(response.serial(self.result), allow_nan=False)

    def test_geometry_and_flat_limit(self):
        with mp.workdps(50):
            flat = response.geometry(0, mp.mpf('1/2'))
            self.assertEqual(flat['Delta'], 1)
            self.assertEqual(flat['Rp'], 0)
            g = response.geometry(1, mp.mpf('1/2'))
            for a, b, H in zip(g['a'], g['b'], (1, -1)):
                self.assertLess(abs(b*b+H*a*a-1), mp.mpf('1e-45'))
            z, _ = response.world(0, (1, -1, 2, 3), (0, 0, 1, 1))
            self.assertEqual(z, 3)

    def test_massless_tail_is_not_zero_noise(self):
        self.assertTrue(self.result['massless_strict_timelike_tail_zero'])
        with mp.workdps(50):
            fp = response.scalar_jet(-1, 0)[1]
            self.assertEqual(mp.im(fp*fp), 0)
            self.assertGreater(mp.re(fp*fp), 0)

    def test_closed_shear_matches_full_wick_tensor(self):
        with mp.workdps(50):
            observer = (1/mp.sqrt(2), -1/mp.sqrt(2), 0, 0)
            closed = response.shear_complex(1, 1, 1)
            for name, P in response.POLARIZATIONS.items():
                N = response.stress_source_projection(1, 1, observer, name)
                projected = sum(P[a][b]*N[a+2][b+2]/2 for a in range(2) for b in range(2))
                self.assertLess(abs(-2*mp.im(projected)-closed[name]), mp.mpf('1e-45'))
            N = response.stress_source_projection(1, 1, observer, 'cross')
            self.assertEqual(N[2][2]-N[3][3], 0)

    def test_stress_conservation_control_is_not_trivially_passing(self):
        flat, curved = self.result['control_rows']
        self.assertFalse(flat['omitted_trace_detected'])
        self.assertTrue(curved['omitted_trace_detected'])
        self.assertGreater(curved['omitted_trace_max_absolute_residual'], mp.mpf('1e-3'))
        for row in (flat, curved):
            self.assertLess(row['residuals']['separated_stress_Ward'], mp.mpf('1e-30'))

    def test_causality_kg_and_independent_normalization(self):
        for row in self.result['control_rows']:
            for value in row['residuals'].values():
                self.assertLess(value, mp.mpf('1e-30'))
        past = response.shear_real(1, 1, np.array([-1., -.5]))
        self.assertTrue(all(np.all(value == 0) for value in past.values()))

    def test_flat_polarizations_and_real_complex_agreement(self):
        for row in self.result['point_rows']:
            self.assertLess(row['double_scaled_error'], mp.mpf('1e-11'))
            if row['h'] == 0:
                self.assertEqual(row['complex_K_retarded']['plus'], row['complex_K_retarded']['cross'])

    def test_smear_normalization_and_disjoint_supports(self):
        for row in self.result['smearing_rows']:
            self.assertEqual([x['order'] for x in row['rows']], [24, 48, 96])
            self.assertGreater(row['separation_interval'][0], 0)
            self.assertLess(max(row['last_pair_relative_errors'].values()), 1e-8)
            self.assertAlmostEqual(row['rows'][-1]['bump_normalization'], .44399381616808115, places=14)
            self.assertIsNone(row['full_physics_error_bound'])

    def test_mass_dimension_of_response(self):
        with mp.workdps(50):
            first = response.shear_complex(1, 1, 1)
            second = response.shear_complex('1/4', '1/2', 2)
            for p in first:
                self.assertLess(abs(second[p]-first[p]/256), mp.mpf('1e-45'))

    def test_invalid_parameters_and_excluded_distributions(self):
        for value in (True, 'nan', 'inf', complex(1, 2)):
            with self.assertRaises(ValueError):
                response.finite(value)
        for h, U in ((-1, 1), (1, 0), (1, 4)):
            with self.assertRaises(ValueError):
                response.geometry(h, U)
        for z, mass in ((0, 1), (1, -1)):
            with self.assertRaises(ValueError):
                response.scalar_jet(z, mass)
        for h, mass, t in ((-1, 1, 1), (1, -1, 1), (1, 1, 0), (1, 1, 5), (1, 1, float('nan'))):
            with self.assertRaises(ValueError):
                response.shear_real(h, mass, t)

    def test_overlapping_smears_rejected(self):
        setting = {**self.config['calculation']['smearing'], 'half_width': '1'}
        with self.assertRaisesRegex(ValueError, 'disjoint'):
            response.smear_row(1, 1, setting)


if __name__ == '__main__':
    unittest.main()

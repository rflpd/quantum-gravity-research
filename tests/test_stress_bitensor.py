from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import stress_bitensor as bit


class StressBitensorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = bit.load_config()
        cls.c = cls.config['calculation']
        cls.massless = bit.run_setting((cls.c['settings'][2], cls.c))

    def test_frozen_input_guard(self):
        with patch.object(bit, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                bit.load_config()

    def test_all_components_and_both_endpoint_ward(self):
        row = self.massless
        self.assertTrue(row['checks_pass'])
        self.assertEqual(row['tensor_components'], 256)
        self.assertEqual([w['endpoint'] for w in row['ward_rows']], [0, 1, 0, 1])
        for w in row['ward_rows']:
            self.assertLess(w['max_scaled_residual'], mp.mpf('1e-26'))
            self.assertGreater(w['omitted_connection_max_residual'], mp.mpf('1e-4'))

    def test_independent_mixed_derivatives(self):
        self.assertLess(max(self.massless['mixed_jet_errors']), mp.mpf('1e-45'))

    def test_connection_and_inverse(self):
        with mp.workdps(50):
            point = bit.coordinates(self.c['observer'])
            g, inv, gamma = bit.geometry(1, point)
            self.assertLess(bit.maxabs(g @ inv-np.eye(4)), mp.mpf('1e-45'))
            self.assertEqual(gamma[2, 0, 0], point[2])
            self.assertEqual(gamma[3, 0, 0], -point[3])
            self.assertEqual(gamma[1, 0, 2], -point[2])

    def test_mass_terms_are_needed_off_axis(self):
        with mp.workdps(70):
            observer, source = map(bit.coordinates, (self.c['observer'], self.c['source']))
            pair = bit.tensors(1, 1, observer, source)
            for endpoint, point in enumerate((observer, source)):
                derivatives = bit.derivative_tensors(1, 1, observer, source, endpoint, mp.mpf('1e-8'))
                _, inv, gamma = bit.geometry(1, point)
                correct = bit.divergence(pair[0], derivatives[:, 0], inv, gamma, endpoint)
                wrong = bit.divergence(pair[1], derivatives[:, 1], inv, gamma, endpoint)
                self.assertLess(bit.maxabs(correct), mp.mpf('1e-26'))
                self.assertGreater(bit.maxabs(wrong), mp.mpf('1e-3'))

    def test_massive_exchange_and_pair_symmetries(self):
        with mp.workdps(50):
            o, s = map(bit.coordinates, (self.c['observer'], self.c['source']))
            N = bit.tensors(1, 1, o, s)[0]
            exchanged = bit.tensors(1, 1, s, o)[0].transpose(2, 3, 0, 1)
            conjugate = np.array([mp.conj(v) for v in N.flat], dtype=object).reshape(N.shape)
            self.assertLess(bit.maxabs(exchanged-conjugate), mp.mpf('1e-45'))
            self.assertLess(bit.maxabs(N-N.transpose(1, 0, 2, 3)), mp.mpf('1e-45'))

    def test_full_tensor_reduces_to_previous_source_shear(self):
        with mp.workdps(50):
            self.assertLess(max(bit.source_shear_reduction().values()), mp.mpf('1e-45'))

    def test_no_spacelike_commutator_before_causal_mask(self):
        with mp.workdps(50):
            observer, source = list(bit.coordinates(self.c['observer'])), bit.coordinates(self.c['source'])
            observer[1] = mp.mpf('2/3')
            N = bit.tensors(1, 1, observer, source)[0]
            self.assertEqual(max(abs(mp.im(v)) for v in N.flat), 0)

    def test_complex_mode_order_makes_false_tail(self):
        row = self.massless
        self.assertEqual(row['unrestricted_commutator_max'], 0)
        self.assertEqual(row['expected_zero_timelike_or_spacelike_retarded_max'], 0)
        self.assertGreater(abs(row['projections']['cross']['wrong_imaginary_part_order']), mp.mpf('.01'))
        self.assertEqual(abs(row['projections']['cross']['retarded']), 0)

    def test_mode_coordinate_map_and_longitudinal_piece(self):
        for group in self.massless['mode_checks'].values():
            for row in group:
                for key in ('jacobian_metric_residual', 'mode_transform_residual', 'trace_residual', 'lorenz_residual'):
                    self.assertLess(row[key], mp.mpf('1e-45'))
        self.assertGreater(self.massless['mode_checks']['plus'][0]['no_longitudinal_lorenz_residual'], mp.mpf('.1'))
        self.assertLess(self.massless['mode_checks']['cross'][0]['no_longitudinal_lorenz_residual'], mp.mpf('1e-45'))

    def test_spectral_normalization_and_closed_threshold(self):
        with mp.workdps(50):
            for s in self.c['spectral_s_mass1']:
                row = bit.spectral_row(s, 1, self.c['sphere_rules'])
                self.assertLess(row['maximum_scaled_error'], mp.mpf('1e-11'))
                for r in row['rules']:
                    self.assertEqual(r['Im_C_T'], 2*r['Im_C_O'])
                    if mp.mpf(s) <= 4:
                        self.assertEqual(r['rho_T'], 0)
            row = bit.spectral_row(1, 0, self.c['sphere_rules'])
            self.assertLess(row['maximum_scaled_error'], mp.mpf('1e-11'))
            self.assertGreater(row['reference_rho_T'], 0)

    def test_mass_dimension(self):
        with mp.workdps(50):
            o, s = map(bit.coordinates, (self.c['observer'], self.c['source']))
            first = bit.tensors(1, 1, o, s)[0]
            second = bit.tensors(mp.mpf('1/4'), mp.mpf('1/2'), [2*x for x in o], [2*x for x in s])[0]
            self.assertLess(bit.maxabs(second-first/256), mp.mpf('1e-45'))

    def test_reject_excluded_geometry_and_mode_parameters(self):
        for h, point, omega, pol in ((1, (2, 0, 0, 0), 2, 'plus'), (1, (0, 0, 0, 0), 0, 'plus'),
                                    (1, (0, 0, 0, 0), 2, 'invalid')):
            with self.assertRaises(ValueError):
                bit.graviton_mode(h, point, omega, pol)
        with self.assertRaises(ValueError):
            bit.coordinates((1, 2, 3))
        with self.assertRaises(ValueError):
            bit.retarded_tensor(np.zeros((4, 4, 4, 4)), 0, 1)
        with self.assertRaises(ValueError):
            bit.spectral_row(-1, 1, self.c['sphere_rules'])


if __name__ == '__main__':
    unittest.main()

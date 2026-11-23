from fractions import Fraction as F
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import quartic_phase_matching as quartic


class QuarticPhaseMatchingTests(unittest.TestCase):
    def test_frozen_inputs_and_disk(self):
        self.assertEqual(quartic.load_config()['resources']['selected_papers_max'], 1)
        with patch.object(quartic, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                quartic.load_config()
        with patch.object(quartic.shutil, 'disk_usage') as disk:
            disk.return_value.free = 1
            with self.assertRaisesRegex(ValueError, 'reserve'):
                quartic.load_config()

    def test_epsilon_orientation_and_indices(self):
        self.assertEqual(quartic.epsilon((0, 1, 2, 3)), 1)
        self.assertEqual(quartic.epsilon((1, 0, 2, 3)), -1)
        self.assertEqual(quartic.epsilon((0, 0, 2, 3)), 0)
        for bad in ((0, 1, 2), (0, 1, 2, 4), (True, 1, 2, 3)):
            with self.assertRaises(ValueError):
                quartic.epsilon(bad)

    def test_null_tensor_symmetries_and_dual(self):
        tensor = quartic.null_riemann([[1, 0], [0, -1]], 0)
        row = quartic.tensor_checks(tensor)
        self.assertTrue(row['Riemann_symmetries_and_Bianchi'])
        self.assertTrue(row['Ricci_flat'])
        self.assertTrue(row['dual_squared_equals_minus_one'])
        self.assertEqual([row['C'], row['Cdual'], row['R3']], [0, 0, 0])
        nonvacuum = quartic.null_riemann([[1, 0], [0, 1]], 0)
        self.assertFalse(quartic.tensor_checks(nonvacuum)['Ricci_flat'])

    def test_invariant_first_variation_and_frequency(self):
        background = quartic.null_riemann([[1, 0], [0, -1]], 0)
        plus = quartic.null_riemann([[F(1, 2), 0], [0, F(-1, 2)]], 1)
        cross = quartic.null_riemann([[0, F(1, 2)], [F(1, 2), 0]], 1)
        self.assertEqual(quartic.variation(background, plus), [8, 0])
        variation = quartic.variation(background, cross)
        self.assertEqual(variation[0], 0)
        self.assertEqual(abs(variation[1]), 8)
        self.assertEqual(quartic.variation(background, quartic.add({}, plus, F(4))), [32, 0])

    def test_published_coefficient_conversion(self):
        self.assertEqual(quartic.source_coefficients(), [F(11, 9676800), F(1, 9676800)])

    def test_exact_absolute_matching(self):
        row = quartic.setting(1, [1, 0], 1, ['-2', '-1', '1', '2'])
        self.assertTrue(row['pass'])
        self.assertEqual(row['phase_coefficients_times_pi_m4_over_G'], [[F(1, 4725), 0], [0, F(11, 4725)]])
        self.assertEqual(row['xi_beta_integral'], F(1, 630))
        self.assertTrue(row['wrong_norm_negative_control_detected_or_flat'])
        self.assertTrue(row['missing_dual_half_negative_control_detected_or_flat'])

    def test_rotation_and_curvature_scaling(self):
        row = quartic.setting('1/3', ['3/5', '4/5'], 2, ['-1', '1'])
        self.assertTrue(row['pass'])
        self.assertEqual(row['phase_coefficients_times_pi_m4_over_G'], [[F(4, 42525), 0], [0, F(44, 42525)]])
        self.assertEqual(quartic.rotate(quartic.PLUS, 0, 1), [[-1, 0], [0, 1]])

    def test_invalid_geometric_inputs(self):
        with self.assertRaises(ValueError):
            quartic.rotate(quartic.PLUS, '1/2', '1/2')
        for index in (-1, 2, True):
            with self.assertRaises(ValueError):
                quartic.null_riemann(quartic.PLUS, index)
        with self.assertRaises(ValueError):
            quartic.null_riemann([[0, 1], [0, 0]], 0)
        with self.assertRaises(ValueError):
            quartic.setting(1, [1, 0], 0, [1])

    def test_full_batch_and_null_claims(self):
        result = quartic.calculate(json.loads(quartic.CONFIG.read_text()))
        self.assertTrue(result['all_checks_pass'])
        self.assertEqual(len(result['settings']), 16)
        self.assertEqual(sum(len(r['amplitude_checks']) for r in result['settings']), 128)
        for key in ('full_contact_terms', 'full_curved_Ward_identity', 'global_causal_contour',
                    'subleading_curvature_operator_matching', 'physical_gravitational_QNM_shift'):
            self.assertIsNone(result[key])
        json.dumps(quartic.serial(result), allow_nan=False)


if __name__ == '__main__':
    unittest.main()

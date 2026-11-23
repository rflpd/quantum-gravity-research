from fractions import Fraction as F
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import scalar_loop_normalization as loop


class ScalarLoopTests(unittest.TestCase):
    def setUp(self):
        context = mp.workdps(70)
        context.__enter__()
        self.addCleanup(context.__exit__, None, None, None)

    def test_frozen_inputs_and_disk(self):
        self.assertEqual(loop.load_config()['resources']['new_stored_source_bytes_max'], 0)
        with patch.object(loop, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                loop.load_config()
        with patch.object(loop.shutil, 'disk_usage') as disk:
            disk.return_value.free = 1
            with self.assertRaisesRegex(ValueError, 'reserve'):
                loop.load_config()

    def test_gaussian_wick_and_projection_factors(self):
        for p in ([[0, 1], [1, 0]], [[1, 0], [0, -1]], [[0, 2], [2, 0]]):
            row = loop.gaussian_normalization(p)
            self.assertEqual(row['tensor_channel_coefficient_without_pi_squared'], F(1, 16))
            self.assertEqual(row['delta_contraction'], 2*row['norm_squared'])
            self.assertEqual(row['proper_time_power'], -3)
        for p in ([[0, 0], [0, 0]], [[1, 0], [0, 1]], [[0, 1], [0, 0]], [[1]]):
            with self.assertRaises(ValueError):
                loop.gaussian_normalization(p)

    def test_vertex_conservation_and_improvement_decoupling(self):
        config = json.loads(loop.CONFIG.read_text())['calculation']
        for pair in config['momentum_pairs']:
            for xi in config['improvement_xi']:
                self.assertTrue(loop.ward_row(pair, xi)['pass'])

    def test_vertex_rejects_unphysical_inputs(self):
        for p in ([1, 0], [1, 1, 0, 0], [-1, 0, 0, 0], [True, 0, 0, 0]):
            with self.assertRaises(ValueError):
                loop.stress_vertex(p, [1, 0, 0, 0], 1)
        with self.assertRaises(ValueError):
            loop.tt_project([[F(0)]*4 for _ in range(4)], [1, 1, 0, 0])

    def test_local_subtractions_and_exact_coefficients(self):
        self.assertEqual(loop.j_subtracted(0), 0)
        self.assertEqual(loop.j_subtracted(-1), F(1, 4))
        rows = loop.coefficient_rows(8)
        self.assertTrue(all(row['pass'] for row in rows))
        self.assertEqual(rows[0]['Pi_times_pi_squared_over_m4_coefficient'], F(-1, 13440))
        self.assertEqual(rows[1]['Pi_times_pi_squared_over_m4_coefficient'], F(1, 241920))
        for n in (0, -1, True, 33):
            with self.assertRaises(ValueError):
                loop.coefficient_rows(n)

    def test_bubble_cut_lips_and_conjugacy(self):
        a, b = loop.bubble_parameter(-8, frequency_sign=1), loop.bubble_parameter(-8, frequency_sign=-1)
        self.assertGreater(a.imag, 0)
        self.assertEqual(a, mp.conj(b))
        self.assertLess(abs(a.imag-mp.pi*loop.tensor_density(8)), mp.mpf('1e-60'))
        z = mp.mpc(-5, '.25')
        self.assertTrue(mp.almosteq(loop.bubble_parameter(mp.conj(z)), mp.conj(loop.bubble_parameter(z))))

    def test_bubble_mass_scaling_and_invalid_inputs(self):
        self.assertTrue(mp.almosteq(loop.bubble_parameter(1, 2), 16*loop.bubble_parameter(1)))
        for bad in ('nan', 'inf', True):
            with self.assertRaises(ValueError):
                loop.bubble_parameter(bad)
        with self.assertRaises(ValueError):
            loop.bubble_parameter(1, 0)
        for sign in (0, True, 1.0):
            with self.assertRaises(ValueError):
                loop.bubble_parameter(1, frequency_sign=sign)

    def test_phase_space_absolute_coefficient(self):
        for s in (3, 4, 5, 16):
            row = loop.phase_space_row(s)
            self.assertLess(row['absolute_residual'], mp.mpf('1e-60'))
            self.assertEqual(row['identical_particle_factor'], mp.mpf('.5'))
            self.assertEqual(row['Wightman_projected'], 2*row['Wightman_tensor'])

    def test_kubo_retarded_sign_and_reality(self):
        a = loop.kubo_row(2, mp.mpc(1, '.5'), mp.mpf('1e-25'))
        b = loop.kubo_row(2, mp.mpc(-1, '.5'), mp.mpf('1e-25'))
        self.assertTrue(a['pass'] and b['pass'])
        self.assertGreater(a['analytic_retarded_transform'].imag, 0)
        self.assertEqual(a['analytic_retarded_transform'], mp.conj(b['analytic_retarded_transform']))
        with self.assertRaises(ValueError):
            loop.kubo_row(2, 1, mp.mpf('1e-25'))

    def test_half_line_factor_not_silently_fixed(self):
        result = loop.contour_audit()
        self.assertEqual(result['derived_whole_line_Imn_prefactor_over_iG_over_pi'], F(1, 4))
        self.assertEqual(result['printed_over_required'], 2)
        self.assertFalse(result['source_whole_half_line_consistency_pass'])

    def test_full_frozen_batch(self):
        result = loop.calculate(json.loads(loop.CONFIG.read_text()))
        self.assertTrue(result['all_checks_pass'])
        self.assertEqual(len(result['parameter_cases']), 19)
        self.assertEqual(len(result['on_shell_Ward_checks']), 9)
        self.assertIsNone(result['curved_kernel'])
        self.assertIsNone(result['full_curved_Ward_identity'])
        self.assertIsNone(result['physical_gravitational_QNM_shift'])
        json.dumps(loop.serial(result), allow_nan=False)


if __name__ == '__main__':
    unittest.main()

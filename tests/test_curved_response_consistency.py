from fractions import Fraction as F
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import audit_curved_response_sources as sources
import curved_response_consistency as audit


class CurvedResponseTests(unittest.TestCase):
    def setUp(self):
        context = mp.workdps(60)
        context.__enter__()
        self.addCleanup(context.__exit__, None, None, None)

    def test_frozen_inputs_and_disk(self):
        self.assertEqual(len(sources.load_config()['sources']), 4)
        with patch.object(sources, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                sources.load_config()
        with patch.object(sources.shutil, 'disk_usage') as disk:
            disk.return_value.free = 1
            with self.assertRaisesRegex(ValueError, 'reserve'):
                sources.load_config()

    def test_literal_polarizations_and_prefactor(self):
        p, q = [[0, 1], [1, 0]], [[1, 0], [0, -1]]
        self.assertEqual(audit.flat_contraction(p, p), F(1, 4))
        self.assertEqual(audit.flat_contraction(q, q), F(1, 4))
        self.assertEqual(audit.flat_contraction(p, q), 0)
        self.assertEqual(audit.flat_contraction(q, p), 0)
        self.assertEqual(audit.flat_contraction(p, p, F(1)), 4)

    def test_invalid_polarization(self):
        for value in ([[1, 0], [0, 1]], [[0, 1], [0, 0]], [[1]], [[True, 0], [0, -1]]):
            with self.assertRaises(ValueError):
                audit.flat_contraction(value, [[0, 1], [1, 0]])

    def test_residue_integral_exact(self):
        identity = audit.threshold_identity()
        self.assertEqual(identity['integral_minus1_plus1'], F(16, 15))
        self.assertEqual(identity['coefficient_s_squared_beta_fifth'], F(1, 30))
        self.assertEqual(identity['exponential_t_squared_coefficient_per_a_squared'], F(-1, 2))

    def test_threshold_support(self):
        for s in (1, 3, 4):
            row = audit.threshold_row(s)
            self.assertEqual(row['integrated_offshell_phase_shape'], 0)
            self.assertEqual(row['AMP_tensor_density'], 0)
            self.assertIsNone(row['phase_shape_over_printed_shape'])
            self.assertTrue(row['pass'])

    def test_angular_momentum_power_for_both_TT_polarizations(self):
        for p in ([[0, 1], [1, 0]], [[1, 0], [0, -1]]):
            self.assertEqual(audit.angular_TT_average(p), F(4, 15))

    def test_density_and_quadrature_agree(self):
        for s in (5, 8, 16, 100):
            row = audit.threshold_row(s)
            self.assertTrue(row['pass'])
            self.assertAlmostEqual(float(row['phase_shape_over_printed_shape']), (s-4)**2/30)

    def test_mass_scaling_and_no_constant_normalization_fix(self):
        a, b = audit.threshold_row(5), audit.threshold_row(20, 2)
        self.assertTrue(mp.almosteq(b['integrated_offshell_phase_shape'], 16*a['integrated_offshell_phase_shape']))
        self.assertNotEqual(a['phase_shape_over_printed_shape'], audit.threshold_row(8)['phase_shape_over_printed_shape'])

    def test_threshold_invalid_inputs(self):
        for bad in ('nan', 'inf', -1, 0, True):
            with self.assertRaises(ValueError):
                audit.threshold_row(bad)
            with self.assertRaises(ValueError):
                audit.threshold_row(5, bad)

    def test_tidal_geometry_and_independent_radial_equation(self):
        result = audit.photon_orbit_geometry()
        self.assertEqual(result['ray_norm'], 0)
        self.assertEqual(result['R_uu'], 0)
        self.assertEqual(result['tidal_radial_polar'], [[F(-1, 3), F(0)], [F(0), F(1, 3)]])
        self.assertEqual(result['effective_V_second'], F(-2, 3))
        self.assertEqual(result['coordinate_growth_squared'], F(1, 27))
        self.assertTrue(result['pass'])

    def test_geometry_frequency_scaling_not_a_prediction(self):
        row = audit.scale_row(10, 900)
        self.assertEqual(row['eta_omega_sigma_over_mass_squared'], F(1801, 1800))
        self.assertEqual(row['sigma_squared_over_mass_squared'], F(1, 300))
        self.assertFalse(row['validity_certified'])
        self.assertIsNone(row['physical_response'])
        self.assertTrue(audit.scale_row(10, 2)['low_ell_outside_eikonal_regime'])
        for mass, ell in ((0, 2), (True, 2), (10, 1), (10, 2.5)):
            with self.assertRaises(ValueError):
                audit.scale_row(mass, ell)

    def test_frozen_batch_does_not_promote_source_discrepancy(self):
        config = json.loads(sources.CONFIG.read_text())
        result = audit.calculate(config)
        self.assertEqual(len(result['threshold_cases']), 6)
        self.assertEqual(len(result['scale_cases']), 8)
        self.assertTrue(result['all_audit_checks_pass'])
        self.assertFalse(result['flat_normalization']['source_flat_consistency_pass'])
        self.assertEqual(result['flat_normalization']['diagonal_later_over_literal'], 16)
        self.assertFalse(result['curved_kernel_eligible_for_prediction'])
        self.assertIsNone(result['physical_gravitational_QNM_shift'])
        json.dumps(audit.serial(result), allow_nan=False)


if __name__ == '__main__':
    unittest.main()

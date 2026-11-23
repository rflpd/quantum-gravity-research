from fractions import Fraction as F
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import eikonal_hierarchy as hierarchy


class EikonalHierarchyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = hierarchy.load_config()
        cls.matching = hierarchy.load_matching()

    def test_frozen_matching(self):
        with patch.object(hierarchy, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                hierarchy.load_matching()

    def test_peak_and_stationarity(self):
        for M, L in ((1, 1), (2, 7), ('3/5', '21/2')):
            ref = hierarchy.circular_reference(M, L)
            self.assertEqual(ref['V0'], 0)
            self.assertEqual(ref['V0_radial_derivative'], 0)
            self.assertEqual(ref['frequency_response_denominator'], 6*F(L)**2*F(M)**2)

    def test_cubic_normalization_and_common_cancellation(self):
        ref = hierarchy.circular_reference(2, 7)
        for common in (0, 7, '-3/4'):
            potentials = [hierarchy.cubic_potential(ref, 3, q, common, -360) for q in (1, -1)]
            self.assertEqual(hierarchy.peak_shift(ref, potentials[0]-potentials[1]), F(-80, 81)*3/2**4)

    def test_quartic_mass_frequency_scaling(self):
        ref = hierarchy.circular_reference(2, 7)
        shifts = [hierarchy.peak_shift(ref, hierarchy.quartic_potential(ref, 11, 1, q, -576)) for q in (1, -1)]
        self.assertEqual(shifts, [F(64, 729)*e*7**2/2**6 for e in (11, 1)])

    def test_equal_coupling_sign_disagreement_is_preserved(self):
        ref = hierarchy.circular_reference(2, 7)
        printed = hierarchy.peak_shift(ref, hierarchy.quartic_potential(ref, 1, 1, 1, -576))
        local = hierarchy.phase_shift(ref, 1, 128)
        self.assertEqual(printed, -local)
        self.assertNotEqual(printed, local)
        self.assertLess(local, 0)
        self.assertEqual(printed, hierarchy.peak_shift(ref, hierarchy.quartic_potential(ref, 1, 1, -1, -576)))

    def test_action_conversion(self):
        self.assertEqual(hierarchy.scalar_coefficients(), {
            'lambda_times_pi_m2_over_G': F(1, 30240),
            'epsilon1_times_pi_m4_over_G': F(11, 604800),
            'epsilon2_times_pi_m4_over_G': F(1, 604800)})

    def test_coefficient_controls(self):
        checks = hierarchy.coefficient_checks(self.matching)
        self.assertTrue(checks['checks_pass'])
        self.assertFalse(checks['source_quartic_sign_consistent'])
        self.assertTrue(checks['quartic_magnitudes_agree'])
        self.assertTrue(checks['equal_coupling_sign_disagreement'])
        self.assertEqual(checks['magnitude_ratio_prefactor_times_L2_over_mM2'], F(2, 45))

    def test_grid_and_null_claims(self):
        report = hierarchy.calculate(self.config, self.matching)
        self.assertTrue(report['all_arithmetic_checks_pass'])
        self.assertEqual(len(report['settings']), 18)
        self.assertEqual(report['common_domain_rows'], [{'mM': F(1000), 'ell': 30}, {'mM': F(1000), 'ell': 100}])
        self.assertEqual(report['declared_local_energy_screen_ratio_upper_bound'], F(1, 250))
        self.assertEqual(report['crossover_local_frequency_over_mass_squared'], F(5, 2))
        for key in ('physical_combined_prediction', 'individual_cubic_total_shift', 'finite_ell_physical_QNM_shift',
                    'rigorous_EFT_error_bound', 'global_causal_kernel', 'observational_likelihood'):
            self.assertIsNone(report[key])
        self.assertFalse(report['source_quartic_sign_consistent'])
        self.assertFalse(report['novelty_claim'])
        json.dumps(hierarchy.serial(report), allow_nan=False)

    def test_boundary_and_small_eta_negative_control(self):
        row = hierarchy.setting(1000, 300, self.config, self.matching)
        self.assertTrue(row['screens']['geometric_optics'])
        self.assertTrue(row['screens']['small_eta'])
        self.assertFalse(row['screens']['conservative_local_energy'])
        self.assertFalse(row['all_declared_screens_pass'])
        row = hierarchy.setting(10, 30, self.config, self.matching)
        self.assertTrue(row['screens']['small_eta'])
        self.assertGreater(row['local_frequency_over_mass'], 1)

    def test_invalid_inputs(self):
        for bad in (0, -1, True, 'nan', 'inf'):
            with self.assertRaises((ValueError, OverflowError)):
                hierarchy.circular_reference(bad, 1)
        for ell in (True, 1, 2.5, '2'):
            with self.assertRaises(ValueError):
                hierarchy.setting(1000, ell, self.config, self.matching)
        for q in (0, True, 2):
            with self.assertRaises(ValueError):
                hierarchy.cubic_potential(hierarchy.circular_reference(1, 1), 1, q, 0, -360)
            with self.assertRaises(ValueError):
                hierarchy.quartic_potential(hierarchy.circular_reference(1, 1), 1, 1, q, -576)


if __name__ == '__main__':
    unittest.main()

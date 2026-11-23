from fractions import Fraction as F
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import quartic_sign_audit as audit


class QuarticSignAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = audit.load_config()
        cls.matching = audit.load_matching()

    def test_frozen_inputs(self):
        with patch.object(audit, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                audit.load_matching()

    def test_action_and_dual_conversion(self):
        self.assertEqual(audit.source_to_canonical_couplings(11, 1, 2, 2), [F(-11, 64), F(-1, 256)])

    def test_exact_polynomial_degrees(self):
        row = audit.leading_coefficients()
        self.assertEqual((row['even_numerator_degree'], row['even_denominator_degree'], row['C2_axial_degree']), (5, 3, 1))
        self.assertEqual(row['C2_polar_leading_J2_coefficient'], F(1152, 3**10))
        self.assertEqual(row['Cdual2_axial_leading_J2_coefficient'], F(4608, 3**10))
        self.assertTrue(all(isinstance(x, F) for x in row['even_numerator_coefficients_ascending_J']))

    def test_sign_and_wrong_convention_controls(self):
        row = audit.leading_sign_check(self.matching)
        self.assertTrue(row['checks_pass'])
        self.assertTrue(row['independent_master_matches_local_phase'])
        self.assertFalse(row['literal_journal_matches_independent_master'])
        self.assertTrue(row['wrong_action_sign_negative_control_detected'])
        self.assertTrue(row['wrong_dual_normalization_negative_control_detected'])
        self.assertEqual(row['wrong_dual_normalization_ratio'], 4)

    def test_shared_frequency_piece_at_distinct_radii(self):
        for M, r in ((1, 3), (2, 5)):
            base = audit.potentials(M, r, 3, 0)
            shifted = audit.potentials(M, r, 3, F(7, 13))
            expected = -F(16128*M**8, r**8)*F(7, 13)
            self.assertEqual(shifted['C2_polar']-base['C2_polar'], expected)
            self.assertEqual(shifted['C2_axial']-base['C2_axial'], expected)

    def test_mass_dimension_of_potentials(self):
        first, second = audit.potentials(1, 3, 10, 2), audit.potentials(2, 6, 10, F(1, 2))
        self.assertEqual({key: value/4 for key, value in first.items()}, second)

    def test_full_batch_and_null_claims(self):
        result = audit.calculate(self.config, self.matching)
        self.assertTrue(result['all_arithmetic_checks_pass'])
        self.assertEqual([r['ell'] for r in result['diagnostics']], [2, 3, 10, 30, 100])
        for row in result['diagnostics']:
            self.assertIsNone(row['full_finite_ell_frequency_shift'])
            self.assertIsNone(row['full_finite_ell_error_bound'])
        self.assertTrue(result['preprint_only_hypothesis_falsified'])
        for key in ('literal_journal_formula_adopted', 'full_literature_sign_consistency', 'confirmed_author_erratum', 'novelty_claim'):
            self.assertFalse(result[key])
        self.assertIsNone(result['combined_physical_QNM_shift'])
        self.assertIsNone(result['full_causal_response'])
        json.dumps(audit.serial(result), allow_nan=False)

    def test_invalid_parameters(self):
        for M, r, ell, w2 in ((0, 3, 2, 0), (1, 2, 2, 0), (1, 3, True, 0), (1, 3, 1, 0), (1, 3, 2, True), (1, 3, 2, 'nan')):
            with self.assertRaises(ValueError):
                audit.potentials(M, r, ell, w2)
        with self.assertRaises(ValueError):
            audit.source_to_canonical_couplings(1, 1, 1, 0)


if __name__ == '__main__':
    unittest.main()

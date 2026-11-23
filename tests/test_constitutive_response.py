import itertools
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import constitutive_response as response


class ConstitutiveResponseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = response.load_config()
        cls.result, cls.timings = response.calculate(cls.config)

    def test_frozen_inputs(self):
        with patch.object(response, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                response.load_config()

    def test_fixed_scope_and_unknowns(self):
        self.assertTrue(self.result['all_calculation_checks_pass'])
        self.assertEqual(len(self.result['field_checks']), 4)
        self.assertEqual(len(self.result['previous_recipes_additional_screen']), 12)
        self.assertFalse(self.result['novelty_claim'])
        self.assertFalse(self.result['claim_of_instability'])
        self.assertFalse(self.result['published_S_only_matrix_is_full_Dirac_prediction'])
        for key in ('independent_full_BH_equation_check', 'black_hole_tidal_response', 'author_confirmed_error'):
            self.assertIsNone(self.result[key])
        json.dumps(response.serial(self.result), allow_nan=False)

    def test_independent_integrals_and_derivative(self):
        for row in self.result['field_checks']:
            self.assertLess(max(row['relative_errors'].values()), mp.mpf('1e-30'))

    def test_missing_operator_changes_parallel_sign(self):
        for row in self.result['field_checks']:
            self.assertGreater(row['full_parallel_over_lambda'], 0)
            self.assertLess(row['restricted_S_only_over_lambda'], 0)
            self.assertTrue(row['restrict_before_varying_rejected'])
            self.assertGreater(row['missing_P_contribution_over_lambda'], row['full_parallel_over_lambda'])

    def test_quartic_hessian_from_two_invariants(self):
        with mp.workdps(45):
            full = response.quartic_hessian(mp.mpf('0.01'), True)
            restricted = response.quartic_hessian(mp.mpf('0.01'), False)
            self.assertLess(abs(full/restricted+mp.mpf('2.5')), mp.mpf('1e-35'))
            self.assertLess(abs((full-restricted)/(mp.mpf('0.01')**2)-mp.mpf(7)/15), mp.mpf('1e-35'))

    def test_P_variation_from_antisymmetric_tensor(self):
        def invariant(E, B):
            F = [[0 for _ in range(4)] for _ in range(4)]
            F[0][3], F[3][0], F[1][2], F[2][1] = -E, E, B, -B
            P = 0
            for indices in itertools.permutations(range(4)):
                inversions = sum(indices[i] > indices[j] for i in range(4) for j in range(i+1, 4))
                a, b, c, d = indices
                P += (-1)**inversions*F[a][b]*F[c][d]
            return P/2
        self.assertEqual(invariant(0, 3), 0)
        self.assertEqual(invariant(2, 3), -24)
        self.assertEqual(invariant(2, 3)-invariant(-2, 3), -48)

    def test_background_zero_does_not_remove_quadratic_operator(self):
        B = mp.mpf(3)
        fn = lambda E: (-4*E*B)**2
        self.assertEqual(fn(0), 0)
        self.assertEqual(mp.diff(fn, 0), 0)
        self.assertEqual(mp.diff(fn, 0, 2), 32*B*B)

    def test_old_background_pass_is_not_full_response_pass(self):
        rows = self.result['previous_recipes_additional_screen']
        self.assertEqual(sum(row['previous_necessary_screen_pass'] for row in rows), 2)
        self.assertTrue(all(not row['extra_small_response_screen_pass'] for row in rows))
        self.assertTrue(all(row['black_hole_tidal_response'] is None for row in rows))

    def test_weak_corner(self):
        weak = self.result['field_checks'][0]['weak_corner']
        self.assertLess(max(abs(value-1) for value in weak.values()), mp.mpf('1e-4'))

    def test_strong_asymptotic_is_linear_not_just_logarithmic(self):
        row = self.result['field_checks'][-1]
        self.assertLess(abs(row['full_parallel_over_lambda']/row['chi']-1), mp.mpf('.002'))
        self.assertLess(response.relative_error(row['strong_subleading_coefficient'], -mp.pi**2/12), mp.mpf('1e-4'))

    def test_invalid_domains(self):
        for value in (0, -1, 'nan', 'inf'):
            with self.assertRaises(ValueError):
                response.J_closed(value)
        with self.assertRaises(ValueError):
            response.field_integral(1, 'wrong')


if __name__ == '__main__':
    unittest.main()

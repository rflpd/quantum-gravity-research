from pathlib import Path
import sys
import unittest

import numpy as np
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import ns5_field_content as control


class FieldContentTests(unittest.TestCase):
    def test_complete_signed_basis(self):
        for d in (2, 3, 5):
            S, A = control.bases(d)
            self.assertEqual(len(S), d*(d+1)//2)
            self.assertEqual(len(A), d*(d-1)//2)
            for basis, sign in ((S, 1), (A, -1)):
                for i, a in enumerate(basis):
                    for j, b in enumerate(basis):
                        self.assertEqual(sp.simplify(sign*sp.trace(a*b)/2), int(i == j))
            fixture = sp.Matrix(d, d, lambda i, j: (i+1)*(j+2)+int(i == j))
            symmetric, anti = (fixture+fixture.T)/2, (fixture-fixture.T)/2
            s = control.matrix_sum([sp.trace(T*symmetric)/2 for T in S], S)
            a = control.matrix_sum([-sp.trace(T*anti)/2 for T in A], A)
            self.assertEqual(sp.simplify(s-symmetric), sp.zeros(d))
            self.assertEqual(sp.simplify(a-anti), sp.zeros(d))

    def test_action_and_volume_normalization(self):
        result = control.basis_audit()
        self.assertEqual(result['kinetic_residual'], '0')
        self.assertEqual(result['measure_residual'], '0')
        self.assertTrue(result['volume_residual_zero'])
        self.assertTrue(result['old_polarization_recovered'])

    def test_nonlinear_matrix_independent_control(self):
        errors = [abs(r['residual']) for r in control.nonlinear_matrix_control()]
        self.assertLess(max(errors), 1e-4)
        self.assertTrue(all(a > 3*b for a, b in zip(errors[:-1], errors[1:])))

    def test_joint_source_and_ward_identity(self):
        result = control.source_audit()
        self.assertEqual(result['ward_residuals'], ['0', '0'])
        self.assertEqual(result['trace_residual'], '0')
        self.assertIn('- 5*box_lambda', result['original_dilaton_observable'])

    def test_volume_B_interaction_not_an_independent_free_sector(self):
        result = control.interaction_control()
        self.assertEqual(result['residual'], '0')
        self.assertTrue(result['nonzero'])
        self.assertEqual(sp.simplify(sp.sympify(result['cubic_q_db_squared'])-sp.sqrt(sp.Rational(2, 5))), 0)

    def test_species_counting_and_counterexamples(self):
        rows = control.gaussian_controls()
        for r in rows:
            self.assertLess(abs(r['value']-r['expected']), 1e-12)
        values = {r['name']: r['value'] for r in rows if r['order'] == 4}
        self.assertAlmostEqual(values['independent'], .36)
        self.assertAlmostEqual(values['fully_correlated'], .72)
        self.assertAlmostEqual(values['unequal'], .9)
        self.assertAlmostEqual(values['correlated'], .4176)
        with self.assertRaises(ValueError):
            control.gaussian_covariance([[1, 2], [2, 1]], 3)

    def test_saved_probe_ratios_and_eigenvalues_scale(self):
        rows = control.copy_scaling()
        self.assertEqual(len(rows), 20)
        self.assertLess(max(r['ratio_relative_error'] for r in rows), 1e-12)
        self.assertLess(max(r['eigenvalue_relative_error'] for r in rows), 1e-12)
        self.assertLess(max(r['ratio'] for r in rows), .002)
        self.assertGreater(min(r['eigenvalue'] for r in rows), 0)

    def test_breathing_mode_not_a_uniform_spectral_gap(self):
        result = control.breathing_mode()
        self.assertEqual(result['mass_squared'], '8/L**2')
        self.assertEqual(result['radial_residual'], '0')
        self.assertEqual(result['horizon_potential'], '0')
        self.assertEqual(result['infinity_potential'], '9')
        self.assertTrue(all(0 < v < 1 for v in result['mass_times_proper_half_duration']))
        self.assertFalse(result['decoupling_established'])


if __name__ == '__main__':
    unittest.main()

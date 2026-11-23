from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_state_dictionary as state


class BulkStateTests(unittest.TestCase):
    def test_fixed_cases(self):
        result = state.calculate()
        self.assertTrue(result['all_checks_pass'])
        self.assertFalse(result['continuum_source_matched'])
        self.assertFalse(result['gravitational_order_matched'])

    def test_degenerate_reference(self):
        p = np.array([.5, .5])
        d = np.array([[.2, .1j], [-.1j, -.2]])
        self.assertAlmostEqual(state.bkm_coefficient(p, d), np.trace(d @ d).real)

    def test_zero_tangent(self):
        p = np.array([.3, .7])
        b = state.sandwich_generator(p, np.zeros((2, 2)))
        np.testing.assert_allclose(state.tilted_state(p, b, 1.), np.diag(p))
        np.testing.assert_allclose(state.acceleration(p, b), 0)
        self.assertEqual(state.bkm_coefficient(p, b), 0.)

    def test_complex_insertion_is_retained(self):
        p, d, b = state.oscillator_case(8, .5, .7, .4j)
        self.assertGreater(np.max(np.abs(d.imag)), .01)
        np.testing.assert_allclose(b, b.conj().T)
        self.assertAlmostEqual(float(np.dot(p, np.diag(b)).real), 0.)

    def test_acceleration_changes_entropy(self):
        row = state.run_case(*state.CASES[0])
        self.assertGreater(abs(row['modular_acceleration']), .001)
        self.assertLess(row['rows'][-1]['tilted_s_error'], 1e-4)
        self.assertGreater(abs(row['rows'][-1]['tilted_entropy_coefficient'] + row['predicted_q']), .001)

    def test_invalid_reference(self):
        for p in ([0, 1], [.2, .7], [np.nan, .5], [[.5, .5]], [.5+.1j, .5-.1j]):
            with self.assertRaises(ValueError):
                state.reference(p)

    def test_invalid_tangent(self):
        for d in (np.eye(2), [[0, 1], [0, 0]], [[0, np.nan], [np.nan, 0]]):
            with self.assertRaises(ValueError):
                state.sandwich_generator([.5, .5], d)

    def test_invalid_density(self):
        for rho in (np.diag([0., 1.]), np.diag([-.1, 1.1]), np.eye(2), np.array([1., 0.])):
            with self.assertRaises(ValueError):
                state.entropy(rho)

    def test_invalid_oscillator(self):
        for args in ((True, .5, 1, 1), (2, .5, 1, 1), (6, 1., 1, 1),
                     (6, .5, 0, 0), (6, .5, np.nan, 1)):
            with self.assertRaises(ValueError):
                state.oscillator_case(*args)

    def test_noncentered_acceleration_rejected(self):
        with self.assertRaises(ValueError):
            state.acceleration([.5, .5], np.eye(2))

    def test_shape_stationarity(self):
        result = state.shape_identity()
        self.assertEqual(result['stationarity'], ['0', '0'])
        self.assertEqual(result['identity_residual'], '0')
        self.assertEqual(result['on_shell'], '-6*G*epsilon**2')

    def test_replay_rejects_changed_scope(self):
        old = {'gravitational_order_matched': False}
        with self.assertRaises(AssertionError):
            state.verify_report(old, {'gravitational_order_matched': True})

    def test_schmidt_reduction_and_wrong_transpose(self):
        result = state.schmidt_reduction()
        self.assertLess(result['correct_error'], 1e-12)
        self.assertGreater(result['wrong_adjoint_error'], 1e-3)

    def test_reference_variation_and_omission(self):
        result = state.reference_variation()
        self.assertLess(result['rows'][-1]['scaled_error'], 1e-7)
        self.assertGreater(abs(result['reference_part']), 1e-4)
        self.assertFalse(result['physical_reference_correction_computed'])

    def test_hessian_basis_invariance(self):
        p = np.array([.3, .7])
        d = np.array([[.1, .2j], [-.2j, -.1]])
        u = np.array([[1, 1j], [1j, 1]])/np.sqrt(2)
        self.assertAlmostEqual(state.matrix_hessian(u@np.diag(p)@u.conj().T, u@d@u.conj().T),
                               state.bkm_coefficient(p, d), places=13)

    def test_widely_separated_probabilities(self):
        p = np.array([1e-30, 1.])
        d = np.array([[0, .1], [.1, 0]])
        expected = .01*(np.log(p[0])-np.log(p[1]))/(p[0]-p[1])
        self.assertAlmostEqual(state.bkm_coefficient(p, d), expected, places=14)


if __name__ == '__main__':
    unittest.main()

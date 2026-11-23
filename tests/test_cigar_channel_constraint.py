from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import cigar_channel_constraint as control


class CigarChannelTests(unittest.TestCase):
    def test_direct_ricci_and_action(self):
        self.assertTrue(control.action_derivation()['all_zero'])

    def test_unsullied_tmsv(self):
        for s in (.4, .8):
            cov = control.input_covariance(s, control.PACKET)
            np.testing.assert_allclose(control.symplectic_spectrum(cov), .5, atol=1e-13)
            self.assertAlmostEqual(control.log_negativity(cov), 2*s/np.log(2), places=12)

    def test_local_phase_and_correlation_closure(self):
        row = control.evaluate(4, .8, 'hawking')
        self.assertLess(row['covariance_rotation_error'], 1e-12)
        self.assertLess(row['negativity_difference'], 1e-11)
        self.assertLess(row['phase_closure_error'], 1e-12)
        self.assertGreater(abs(row['phase_closure']), .01)
        self.assertLess(row['reference_error'], 1e-12)
        self.assertAlmostEqual(row['receiver_contamination'], .04, places=12)

    def test_same_amplitude_not_same_channel(self):
        cold = control.evaluate(4, .8, 'vacuum')
        warm = control.evaluate(4, .8, 'entanglement_breaking')
        self.assertGreater(cold['exact_negativity'], .001)
        self.assertLess(warm['exact_negativity'], 1e-11)
        self.assertAlmostEqual(cold['phase_closure'], warm['phase_closure'], places=12)

    def test_receiver_matching(self):
        row = control.evaluate(4, .8, 'vacuum')['detector']
        self.assertLess(row['eta_fixed'], row['eta_eff'])
        self.assertLess(row['fixed_negativity'], row['matched_negativity'])
        for key in ('eta_error', 'fixed_formula_error', 'matched_formula_error', 'matched_full_error'):
            self.assertLess(row[key], 1e-11)

    def test_thermal_threshold_independent_formula(self):
        eta = .2
        for scale in (0, .5, 1, 2):
            n = scale*eta/(1-eta)
            cov = control.apply_channel(control.input_covariance(.8, [1.]), [np.sqrt(eta)], [n])
            actual = control.log_negativity(cov)
            self.assertAlmostEqual(actual, control.two_mode_negativity(eta, n, .8), places=12)
            self.assertTrue(actual > .01 if scale < 1 else actual < 1e-12)

    def test_invalid_normalization_and_noise(self):
        with self.assertRaises(ValueError):
            control.input_covariance(.8, [.5])
        with self.assertRaises(ValueError):
            control.apply_channel(control.input_covariance(.8, [1.]), [.5], [-1.])


if __name__ == '__main__':
    unittest.main()

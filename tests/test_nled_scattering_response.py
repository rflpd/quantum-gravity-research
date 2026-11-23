import json
import math
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import nled_scattering_response as scattering

LEDGER = scattering.ROOT/'data/derived/nled-scattering-v1/scattering_20260918T222220511549Z.json'
LEDGER_HASH = 'f037c1286bbcd131f2005de2c8ff2bf164a356678e127095ca85e4fd12add54a'


class NLEDScatteringTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = scattering.load_config()
        if scattering.digest(LEDGER.read_bytes()) != LEDGER_HASH:
            raise ValueError('Immutable scattering fixture changed')
        cls.result = json.loads(LEDGER.read_text())['result']

    def test_saved_batch_and_all_solver_controls(self):
        self.assertTrue(self.result['all_calculation_checks_pass'])
        self.assertEqual(len(self.result['cases']), 16)
        self.assertEqual(sum(len(row['runs']) for row in self.result['cases']), 64)
        for row in self.result['cases']:
            self.assertTrue(row['checks_pass'])
            self.assertTrue(row['doubled_transmission_rejected'])
            self.assertLess(row['maximum_errors']['incoming_condition'], 1e8)

    def test_strong_contrast_passes_declared_numerical_screen(self):
        strong = [row for row in self.result['contrasts'] if row['chi_h'] == 100]
        self.assertEqual(len(strong), 2)
        for row in strong:
            self.assertTrue(all(row['resolved'].values()))
            for value in row['full_minus_S_only'].values():
                self.assertGreater(abs(value), 10*row['numerical_spread_proxy'])

    def test_flux_closure_alone_does_not_validate_far_zone_matching(self):
        for row in self.result['cases']:
            plane = row['runs'][-1]['plane_wave_negative_control']
            self.assertLess(plane['flux_error'], 1e-7)
            self.assertGreater(row['plane_wave_probability_difference'], 1e-5)

    def test_full_theory_and_novelty_are_not_claimed(self):
        self.assertTrue(self.result['physical_asymptotic_channel_normalization_checked'])
        self.assertFalse(self.result['full_metric_action_independently_varied'])
        self.assertFalse(self.result['novelty_claim'])
        for key in ('full_EFT_remainder_bound', 'lifetime', 'observational_sensitivity', 'quantum_distinguishability'):
            self.assertIsNone(self.result[key])

    def test_frozen_input_guard(self):
        with patch.object(scattering, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                scattering.load_config()

    def test_physical_radiation_weights_with_nonunit_G(self):
        for ell in (2, 3, 7):
            j, k = ell*(ell+1), (ell-1)*(ell+2)
            for kappa in (.3, 1., 2.):
                G = kappa*kappa/(8*math.pi)
                gravity = j*k/(64*math.pi*G)*(2*kappa)**2/2
                electric = j*(k/2)/2
                self.assertAlmostEqual(gravity, electric, places=11)
                self.assertNotAlmostEqual(gravity/4, electric, places=5)

    def test_independent_angular_flux_holdout(self):
        rows = scattering.angular_flux_checks({'flux_ell':[5, 7], 'angular_orders':[32]})
        self.assertTrue(all(row['checks_pass'] for row in rows))

    def test_controls_are_JSON_serializable(self):
        controls = {'angular':scattering.angular_flux_checks(self.config['calculation']),
                    'flat':scattering.flat_controls()}
        self.assertEqual(json.loads(json.dumps(controls, allow_nan=False)), controls)

    def test_flat_centrifugal_Jost_solution(self):
        self.assertTrue(scattering.flat_controls()['checks_pass'])
        omega, I = .43, np.eye(2)
        Q = scattering.jost_series({0:1.}, {2:2*I}, omega, 1, 8)
        np.testing.assert_allclose(Q[1], 1j*I/omega)
        for coefficient in Q[2:]:
            np.testing.assert_array_equal(coefficient, 0)

    def test_conjugate_incoming_outgoing_basis(self):
        c = self.config['calculation']
        model = scattering.LoopModel(None, .01, c, 'RN')
        f, V = scattering.asymptotic_coefficients(model)
        plus = scattering.jost_series(f, V, .35, 1, 8)
        minus = scattering.jost_series(f, V, .35, -1, 8)
        for p, m in zip(plus, minus):
            np.testing.assert_array_equal(p.conj(), m)

    def test_extraction_of_synthetic_scattering_solution(self):
        c = self.config['calculation']
        model = scattering.LoopModel(None, .01, c, 'RN')
        radius, omega = 160., .35
        f, V = scattering.asymptotic_coefficients(model)
        incoming = scattering.jost_at(scattering.jost_series(f, V, omega, -1, 8), radius,
                                     model.coefficients(radius)['f'], omega, -1)
        outgoing = scattering.jost_at(scattering.jost_series(f, V, omega, 1, 8), radius,
                                     model.coefficients(radius)['f'], omega, 1)
        R = np.array([[.2, .1j], [.1j, .3]])
        Ain = np.array([[2., .1], [.2, 1.5]], dtype=complex)
        Aout = R@Ain
        psi = incoming[0]@Ain+outgoing[0]@Aout
        z = incoming[1]@Ain+outgoing[1]@Aout
        state = np.concatenate((psi.ravel(), z.ravel()))
        extracted = scattering.extract(model, omega, radius, state, 8)
        np.testing.assert_allclose(scattering.unpack(extracted['R']), R, atol=1e-14)
        np.testing.assert_allclose(scattering.unpack(extracted['T']), np.linalg.inv(Ain), atol=1e-14)

    def test_fresh_RN_radial_holdout(self):
        c = dict(self.config['calculation'], radii=[120, 160], jost_orders=[8],
                 solvers=['DOP853'], horizon_offsets=[0.000002])
        row = scattering.run_case(({'omega':.35, 'chi_h':.01, 'kind':'RN', 'nodes':0}, c, []))
        self.assertTrue(row['checks_pass'])
        self.assertTrue(row['doubled_transmission_rejected'])
        self.assertLess(row['maximum_errors']['flux_error'], 1e-7)
        self.assertGreater(row['plane_wave_probability_difference'], 1e-7)

    def test_quartic_model_forbids_strong_field_extrapolation(self):
        with self.assertRaises(ValueError):
            scattering.QuarticModel(100, self.config['calculation'])

    def test_immutable_parent_profile_fixture(self):
        expected = self.config['dependencies'][str(scattering.PROFILE_LEDGER.relative_to(scattering.ROOT))]
        self.assertEqual(scattering.digest(scattering.PROFILE_LEDGER.read_bytes()), expected)
        rows = json.loads(scattering.PROFILE_LEDGER.read_text())['result']['coefficient_profiles']
        self.assertEqual([len(row['nodes']) for row in rows], [257, 513])

    def test_grid_has_only_declared_controls(self):
        specs = scattering.specifications(self.config['calculation'])
        self.assertEqual(len(specs), 16)
        self.assertEqual(sum(row['kind'] == 'quartic' for row in specs), 2)
        self.assertTrue(all(row['chi_h'] == .01 for row in specs if row['kind'] == 'quartic'))

    def test_invalid_Jost_request(self):
        for omega, sign, order in ((0, 1, 8), (.2, 0, 8), (.2, 1, 9), (.2, 1, -1)):
            with self.assertRaises(ValueError):
                scattering.jost_series({0:1.}, {2:6*np.eye(2)}, omega, sign, order)


if __name__ == '__main__':
    unittest.main()

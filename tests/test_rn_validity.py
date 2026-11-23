import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import audit_rn_validity as audit


class RNValidityTests(unittest.TestCase):
    def setUp(self):
        self.precision = mp.workdps(65)
        self.precision.__enter__()
        self.addCleanup(self.precision.__exit__, None, None, None)
        self.config = json.loads(audit.CONFIG.read_text())
        self.omega = mp.mpc('.38', '-.09')

    def geometry(self, recipe=0, q='.6'):
        return audit.geometry(q, self.config['recipes'][recipe], self.omega)

    def test_frozen_dependencies_and_inventory(self):
        config, rows, count = audit.load_inputs()
        self.assertEqual(count, 86)
        self.assertEqual(len(rows), 4)
        self.assertEqual(config['resources']['new_acquisition_bytes_max'], 0)
        with patch.object(audit, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen input'):
                audit.load_inputs()

    def test_disk_reserve(self):
        with patch.object(audit.shutil, 'disk_usage') as disk:
            disk.return_value.free = 0
            with self.assertRaisesRegex(ValueError, 'reserve'):
                audit.load_inputs()

    def test_invalid_inputs(self):
        for invalid in ('nan', 'inf', '-inf', '0', '-1'):
            with self.assertRaises(ValueError):
                audit.number(invalid, positive=True)
        for q in ('0', '1', '1.1', 'nan'):
            with self.assertRaises(ValueError):
                self.geometry(q=q)
        with self.assertRaises(ValueError):
            audit.geometry('.3', self.config['recipes'][0], mp.mpc(1, 1))

    def test_recipe_exclusivity(self):
        recipe = dict(self.config['recipes'][0], epsilon_E='.01')
        with self.assertRaises(ValueError):
            audit.geometry('.3', recipe, self.omega)

    def test_dimensional_identities(self):
        for q in ('.3', '.6'):
            for recipe in (0, 1):
                self.assertEqual(audit.dimensional_checks(self.geometry(recipe, q)), 5)

    def test_heavy_mass_and_loop_scaling(self):
        original = self.geometry()
        recipe = dict(self.config['recipes'][0], u='200', **{'lambda': '.004'})
        scaled = audit.geometry('.6', recipe, self.omega)
        self.assertTrue(mp.almosteq(original['A_over_M2'], scaled['A_over_M2']))
        self.assertTrue(mp.almosteq(original['B_over_M2'], scaled['B_over_M2']))
        self.assertTrue(mp.almosteq(original['epsilon_E']/2, scaled['epsilon_E']))

    def test_curvature_monotonicity(self):
        self.assertEqual(21**2-4*9*14, -63)
        q = mp.mpf('.6')
        R = 1+mp.sqrt(1-q*q)
        K = lambda r: 48/r**6-96*q*q/r**7+56*q**4/r**8
        derivative = -32*(9*R*R-21*q*q*R+14*q**4)/R**9
        self.assertTrue(mp.almosteq(mp.diff(K, R), derivative))
        self.assertLess(derivative, 0)

    def test_negative_b_guard_and_zero_positive_envelope(self):
        for b in ('0', '.1', '-1e-9'):
            with self.assertRaises(ValueError):
                audit.matter_envelope('2', b, self.config)
        result = audit.matter_envelope('-1', '-1', self.config)
        self.assertEqual(result['leading_matter_positive_envelope'], 0)
        self.assertIsNone(result['necessary_lambda_over_u2_for_rho_ge_one'])
        self.assertIsNone(result['total_EFT_bound'])

    def test_envelope_exact_reference(self):
        result = audit.matter_envelope('2', '-1', self.config)
        expected = mp.mpf('.01')*(2+mp.mpf('1e-8'))/18000
        self.assertEqual(result['leading_matter_positive_envelope'], expected)
        self.assertTrue(mp.almosteq(result['necessary_lambda_over_u2_for_rho_ge_one'], 180/(2+mp.mpf('1e-8'))))

    def test_EH_rational_series(self):
        from fractions import Fraction
        self.assertEqual(audit.eh_ratios(), {'dirac': Fraction(4, 7), 'scalar': Fraction(31, 49)})

    def test_failed_LCFA_means_null_not_zero(self):
        result = audit.discharge_model(self.geometry(), '.1')
        self.assertEqual(result['status'], 'DEFERRED_LCFA_GRADIENT_SCREEN_FAILS')
        self.assertIsNone(result['dirac_log10_fractional_charge_loss_upper'])
        self.assertIsNone(result['curved_space_charge_loss_per_tau'])

    def test_discharge_model_and_scalar_factor(self):
        g = self.geometry(1)
        result = audit.discharge_model(g, '.1')
        bound = 4*g['lambda']*g['epsilon_E']*g['u']**2*g['R']/(mp.pi*g['gamma'])*mp.exp(-mp.pi/g['epsilon_E'])/(1-mp.exp(-mp.pi/g['epsilon_E']))
        self.assertTrue(mp.almosteq(mp.log10(bound), result['dirac_log10_fractional_charge_loss_upper']))
        # Subtracting O(100) logs loses digits; retain five guard digits.
        self.assertTrue(mp.almosteq(result['dirac_log10_fractional_charge_loss_upper']-result['scalar_log10_fractional_charge_loss_upper'], mp.log10(2), abs_eps=mp.mpf('1e-60')))
        self.assertFalse(result['total_stationarity_certified'])

    def test_screen_and_coverage_status_not_full_certificate(self):
        self.assertFalse(audit.screen_geometry(self.geometry(), self.config['domain_screens'])['lcfa_tunneling_length_over_rplus_max'])
        self.assertTrue(all(audit.screen_geometry(self.geometry(1), self.config['domain_screens']).values()))
        rows = json.loads((audit.SOURCE/'matching.json').read_text())['rows']
        result = audit.calculate(self.config, rows)
        self.assertEqual(len(result['envelopes']), 8)
        self.assertEqual(len(result['diagnostics']), 8)
        self.assertEqual(result['normalization_identities_checked'], 40)
        for row in result['diagnostics']:
            self.assertFalse(row['fully_EFT_validated'])
            for model in row['models'].values():
                self.assertIsNone(model['H_over_M2'])
                self.assertIsNone(model['rho_total'])
        restored = json.loads(json.dumps(audit.serial(result), allow_nan=False))
        self.assertTrue(all(v is None for v in restored['unknowns'].values()))


if __name__ == '__main__':
    unittest.main()

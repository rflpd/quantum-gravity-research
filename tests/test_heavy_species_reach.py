import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import heavy_species_reach as reach


class HeavySpeciesTests(unittest.TestCase):
    def setUp(self):
        context = mp.workdps(60)
        context.__enter__()
        self.addCleanup(context.__exit__, None, None, None)
        self.config = json.loads(reach.CONFIG.read_text())

    def evaluate(self, index):
        return reach.spectrum(self.config['controls'][index]['entries'], self.config['v_for_controls'], self.config)

    def test_frozen_inputs_and_reserve(self):
        self.assertEqual(len(reach.load_config()['controls']), 5)
        with patch.object(reach, 'digest', return_value='0'*64):
            with self.assertRaises(ValueError):
                reach.load_config()
        with patch.object(reach.shutil, 'disk_usage') as disk:
            disk.return_value.free = 0
            with self.assertRaisesRegex(ValueError, 'reserve'):
                reach.load_config()

    def test_spin_weight_and_proxy_do_not_cancel_together(self):
        scalar, dirac, balanced = self.evaluate(0), self.evaluate(1), self.evaluate(2)
        self.assertTrue(mp.almosteq(dirac['alpha_formal'], -4*scalar['alpha_formal']))
        self.assertEqual(balanced['alpha_formal'], 0)
        self.assertGreater(balanced['positive_loop_proxy'], 0)
        self.assertTrue(mp.almosteq(balanced['positive_loop_proxy'], 8*scalar['positive_loop_proxy']))

    def test_over_budget_is_not_accepted(self):
        result = self.evaluate(4)
        self.assertFalse(result['screens']['collective_loop_proxy'])
        self.assertFalse(result['accepted_by_selected_screens'])
        self.assertIsNone(result['alpha_within_selected_screens'])

    def test_invalid_counts_and_masses(self):
        for count in (-1, 1.5, True):
            with self.assertRaises(ValueError):
                reach.spectrum([{'species':'real_scalar','count':count,'u':'10'}], '.001', self.config)
        for u in ('0', 'nan', 'inf'):
            with self.assertRaises(ValueError):
                reach.spectrum([{'species':'real_scalar','count':1,'u':u}], '.001', self.config)

    def test_mixed_masses_and_outside_heavy_domain(self):
        result = self.evaluate(3)
        self.assertTrue(result['accepted_by_selected_screens'])
        self.assertLessEqual(abs(result['alpha_formal']), result['absolute_alpha_envelope_using_actual_proxy'])
        result = reach.spectrum([{'species':'real_scalar','count':1,'u':'1'}], '.001', self.config)
        self.assertFalse(result['screens']['heavy_mass'])
        self.assertIsNone(result['absolute_alpha_envelope_using_actual_proxy'])

    def test_closed_form_envelope_and_unknowns(self):
        result = reach.calculate(self.config, json.loads(reach.SOURCE.read_text()))
        self.assertEqual(result['absolute_alpha_envelope'], mp.mpf('.01')/(15120*10**4))
        self.assertEqual(len(result['responses']), 2)
        self.assertEqual(len(result['controls']), 5)
        self.assertTrue(all(value is None for value in result['unknowns'].values()))
        for response in result['responses']:
            self.assertTrue(mp.almosteq(response['absolute_rho_envelope']*response['necessary_proxy_for_absolute_rho_ge_one'], mp.mpf('.01')))


if __name__ == '__main__':
    unittest.main()

import json
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import mpmath as mp
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import nled_log_response as logarithm

LEDGER = logarithm.ROOT/'data/derived/nled-log-v1/log_20260918T214003881200Z.json'
LEDGER_HASH = '1a8fc89fd3ff08b983a798151432e4b355905e81495bb3e0df017ece8463c110'


class NLEDLogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = logarithm.load_config()
        if logarithm.digest(LEDGER.read_bytes()) != LEDGER_HASH:
            raise ValueError('Immutable complete-log fixture changed')
        cls.result = json.loads(LEDGER.read_text())['result']

    def test_frozen_input_guard(self):
        with patch.object(logarithm,'digest',return_value='0'*64):
            with self.assertRaisesRegex(ValueError,'Frozen'):
                logarithm.load_config()

    def test_scope_and_null_outputs(self):
        self.assertTrue(self.result['all_calculation_checks_pass'])
        self.assertEqual(len(self.result['charge_cases']),4)
        self.assertFalse(self.result['novelty_claim'])
        for key in ('finite_asymptotic_Love_matrix','physical_worldline_normalization',
                    'full_EFT_remainder_bound','lifetime','observational_sensitivity'):
            self.assertIsNone(self.result[key])

    def test_fresh_exact_recurrence_and_integral_residue_holdout(self):
        result = logarithm.exact_routes('2/3','2/125','3/125')
        self.assertTrue(result['checks_pass'])
        np.testing.assert_array_equal(result['candidate'],result['recurrence'])
        np.testing.assert_array_equal(result['candidate'],-result['density'][7]/5)
        self.assertNotIn(7,result['kinetic_density'])
        self.assertTrue(any(v!=0 for v in result['kinetic_density'][8].flat))

    def test_fresh_compact_and_expanded_Taylor_holdout(self):
        result = logarithm.numerical_checks('2/3','1/200','3/500',self.config['calculation'])
        self.assertTrue(result['checks_pass'])
        self.assertLess(result['Taylor_coefficient_error'],1e-60)
        self.assertLess(result['finite_amplitude_derivative_error'],1e-60)

    def test_exact_Dirac_sign_change(self):
        for root in ('1/4','1/2','3/4','1'):
            restricted = logarithm.complete_log(root,'1/100',0)
            full = logarithm.complete_log(root,'1/100','7/400')
            self.assertEqual(full[0,0],0)
            self.assertEqual(full[0,1]/restricted[0,1],F(-3,4))
            self.assertEqual(full[1,1]/restricted[1,1],F(-1,6))
            self.assertEqual(full[0,1],full[1,0])

    def test_Born_Infeld_and_dual_only_controls(self):
        self.assertEqual(logarithm.complete_log('1/2','1/100','1/100')[0,1],0)
        dual = logarithm.complete_log('1/2',0,'1/100')
        self.assertLess(dual[0,1],0)
        self.assertLess(dual[1,1],0)
        exact = logarithm.exact_routes('1/2',0,'1/100')
        self.assertTrue(all(v==0 for matrix in exact['kinetic_density'].values() for v in matrix.flat))

    def test_source_units_and_basis_sign_holdout(self):
        result = logarithm.source_comparison('2/3',{'Rplus':'7/5','kappa':'3/7','e':'2/3','c2':'1/300'})
        self.assertTrue(result['checks_pass'])
        published = logarithm.exact_matrix(result['published_Eq5_13_magnetic_beta'])
        canonical = logarithm.complete_log('2/3',result['a'],0)
        self.assertNotEqual(published[0,1],-canonical[0,1])
        self.assertEqual(published[0,1],canonical[0,1])
        self.assertEqual(published[1,1],-canonical[1,1])

    def test_extremal_appendix_is_electric_not_magnetic(self):
        result = logarithm.source_comparison('1',{'Rplus':'3/2','kappa':'2/3','e':'2/5','c2':'3/200'})
        self.assertTrue(result['extremal_appendix']['checks_pass'])
        electric = logarithm.exact_matrix(result['extremal_appendix']['electric_converted'])
        magnetic = logarithm.exact_matrix(result['converted_magnetic_beta'])
        self.assertEqual(electric[0,1],-magnetic[0,1])
        self.assertEqual(electric[1,1],magnetic[1,1])

    def test_saved_numerical_and_source_checks(self):
        integrals = 0
        for charge in self.result['charge_cases']:
            self.assertEqual(len(charge['rows']),5)
            self.assertEqual(len(charge['source_comparisons']),3)
            self.assertTrue(charge['checks_pass'])
            for row in charge['rows']:
                self.assertTrue(row['checks_pass'])
                error = row['numerical_checks']['Green_integral_error']
                if error is not None:
                    integrals += 1
                    self.assertLess(error,1e-60)
        self.assertEqual(integrals,8)

    def test_scale_shift_preserves_log_solution(self):
        C = logarithm.complete_log('1/2','1/100','7/400')
        with mp.workdps(60):
            C = mp.matrix([[logarithm.number(v) for v in row] for row in C])
            finite = mp.matrix([[1,2],[2,3]])
            L1,L2,r = mp.mpf(1),mp.mpf(3),mp.mpf(10)
            shifted = finite+C*mp.log(L2/L1)
            difference = finite+C*mp.log(r/L1)-shifted-C*mp.log(r/L2)
            self.assertLess(max(abs(v) for v in difference),mp.mpf('1e-55'))

    def test_invalid_charge_or_normalization_rejected(self):
        for root,a,b in ((0,1,1),('3/2',1,1),('1/2',-1,1),('1/2',1,-1)):
            with self.assertRaises(ValueError):
                logarithm.complete_log(root,a,b)
        with self.assertRaises(ValueError):
            logarithm.source_comparison('1/2',{'Rplus':'1','kappa':'0','e':'1','c2':'1'})


if __name__=='__main__':
    unittest.main()

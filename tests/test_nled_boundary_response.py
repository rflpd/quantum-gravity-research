import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import nled_boundary_response as response

LEDGER = response.ROOT/'data/derived/nled-boundary-v1/boundary_20260918T210009657446Z.json'
LEDGER_HASH = 'eae63c0111beb2709f137461e1e7ff2c9e86e2b5a67fed3fbfa4e455fecc1237'


class NLEDBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = response.load_config()
        cls.c = cls.config['calculation']
        if response.digest(LEDGER.read_bytes()) != LEDGER_HASH:
            raise ValueError('Immutable numerical fixture changed')
        cls.result = json.loads(LEDGER.read_text())['result']
        saved = cls.result['coefficient_profiles'][-1]
        cls.profile = response.Profile(saved['nodes'], saved['values'])
        cls.full = response.Model(cls.profile,100,cls.c,'full')
        cls.restricted = response.Model(cls.profile,100,cls.c,'S_only')

    def test_frozen_input_guard(self):
        with patch.object(response,'digest',return_value='0'*64):
            with self.assertRaisesRegex(ValueError,'Frozen'):
                response.load_config()

    def test_scope_and_uncomputed_quantities(self):
        self.assertTrue(self.result['all_calculation_checks_pass'])
        self.assertEqual(len(self.result['responses']),5)
        self.assertEqual(len(self.result['grid_comparisons']),12)
        self.assertFalse(self.result['novelty_claim'])
        self.assertFalse(self.result['full_metric_second_variation_independent'])
        for key in ('full_EFT_remainder_bound','lifetime','asymptotic_Love_matrix'):
            self.assertIsNone(self.result[key])

    def test_coefficient_integrals_and_profile_holdouts(self):
        for row in self.result['field_controls']:
            self.assertLess(row['field_relative_error'],1e-8)
        for chi in (.003,.4,20):
            direct = response.field_values(chi)
            item = self.profile.at(chi)
            table = np.array([item[key] for key in ('H','M','DM','D2M')])
            self.assertLess(float(np.max(abs(table-direct)/np.maximum(abs(direct),1e-10))),1e-5)

    def test_two_invariant_weak_field_limit(self):
        full = response.Model(self.profile,.01,self.c,'full')
        for r in (1.1,2,3):
            p = full.coefficients(r)
            chi, lam = .01/r**2, full.lam
            leading = {'A':-2*lam*chi**2/15,'E':lam*chi**2/3}
            for key, expected in leading.items():
                self.assertLess(abs((p[key]-1)/expected-1),self.c['weak_field_coefficient_relative_tolerance'])
            self.assertLess(abs(p['missing']/(7*lam*chi**2/15)-1),self.c['weak_field_coefficient_relative_tolerance'])

    def test_only_the_missing_invariant_changes_between_models(self):
        self.assertEqual(self.full.rh,self.restricted.rh)
        for r in (1.1,3,10,30):
            a,b = self.full.coefficients(r),self.restricted.coefficients(r)
            for key in ('f','fp','A','Ar','Arr','Lbar'):
                self.assertEqual(a[key],b[key])
            self.assertEqual(b['E'],b['A'])
            self.assertGreater(a['E'],a['A'])
            difference = self.full.potential(r)-self.restricted.potential(r)
            self.assertEqual(difference[0,0],0)
            self.assertEqual(difference[0,1],0)
            self.assertLess(difference[1,1],0)

    def test_compact_and_source_expanded_matrix(self):
        for model in (self.full,self.restricted):
            for r in (1.01,2,7,30):
                np.testing.assert_allclose(model.potential(r),model.potential(r,True),atol=1e-13,rtol=1e-13)

    def test_corrected_horizon_and_einstein_identity(self):
        self.assertGreater(self.full.rh,1)
        p = self.full.coefficients(self.full.rh)
        self.assertLess(abs(p['f']),1e-13)
        self.assertGreater(p['fp'],0)
        for r in (1.1,3,10):
            p = self.full.coefficients(r)
            h = 1e-5*r
            fd = (self.full.coefficients(r+h)['f']-self.full.coefficients(r-h)['f'])/(2*h)
            self.assertLess(abs(fd-p['fp']),1e-8)
            self.assertAlmostEqual(r*p['fp']+p['f'],1-r*r*p['Lbar'],places=13)

    def test_reduced_action_constraints(self):
        self.assertLess(response.action_reduction_check(),1e-30)

    def test_exact_RN_polynomial_residual(self):
        with mp.workdps(45):
            eta,mu = mp.mpf('.3'),mp.mpf('1.3')
            for sign in (-1,1):
                d = (-3*mu+sign*mp.sqrt(9*mu*mu+64*eta))/2
                a = (3*mu+d)/4
                psi = lambda r:r**3-a*r*r+eta*a-eta*eta/r
                f = lambda r:(1-1/r)*(1-eta/r)
                for r in map(mp.mpf,('1','2','5')):
                    residual = mp.diff(lambda t:f(t)*mp.diff(psi,t),r)-(6/r**2+d/r**3+4*eta/r**4)*psi(r)
                    self.assertLess(abs(residual),mp.mpf('1e-40'))

    def test_fresh_RN_riccati_solve(self):
        c = {**self.c,'eta':.3,'radii':[2,4]}
        model = response.Model(self.profile,None,c,'RN')
        run,_ = response.solve_model(model,c,1e-6,'riccati')
        for row in run['rows']:
            np.testing.assert_allclose(row['Y'],response.rn_response(row['R'],c),atol=1e-10,rtol=1e-10)

    def test_solver_offsets_grid_and_reciprocity(self):
        for item in self.result['responses']:
            for model in item['models'].values():
                self.assertTrue(all(row['checks_pass'] for row in model['comparisons']))
                for run in model['runs']:
                    for row in run['rows']:
                        self.assertLess(row['symmetry_error'],1e-10)
                        if row['normalized_Wronskian_error'] is not None:
                            self.assertLess(row['normalized_Wronskian_error'],1e-10)
        self.assertTrue(all(row['checks_pass'] for row in self.result['grid_comparisons']))

    def test_green_identity_and_resolved_strong_contrast(self):
        for item in self.result['responses']:
            for row in item['green_identity']:
                self.assertTrue(row['checks_pass'])
                if item['chi_h']==100:
                    matrix = np.array(row['quadratures'][-1]['total'])
                    numerical_check = max(row['identity_error'],row['quadrature_change'],1e-14)
                    self.assertGreater(float(np.max(abs(matrix))),100*numerical_check)
                    self.assertLess(float(np.linalg.eigvalsh((matrix+matrix.T)/2)[-1]),0)

    def test_no_extrapolation_or_invalid_modes(self):
        for chi in (1e-10,101,0):
            with self.assertRaises(ValueError):
                self.profile.at(chi)
        with self.assertRaises(ValueError):
            response.Model(self.profile,100,self.c,'other')
        with self.assertRaises(ValueError):
            response.Model(self.profile,100,{**self.c,'eta':1},'full')
        with self.assertRaises(ValueError):
            response.Model(self.profile,100,{**self.c,'ell':1},'full')


if __name__=='__main__':
    unittest.main()

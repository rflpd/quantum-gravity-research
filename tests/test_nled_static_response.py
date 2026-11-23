import json
from fractions import Fraction
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import nled_static_response as static

LEDGER = static.ROOT/'data/derived/nled-static-v1/static_20260918T212223689667Z.json'
LEDGER_HASH = 'fe98fd819ce61cb60f7132308a2b72f0faa18a9bc6b656dfe11be210f2b84f4f'


class NLEDStaticTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = static.load_config()
        if static.digest(LEDGER.read_bytes()) != LEDGER_HASH:
            raise ValueError('Frozen static fixture changed')
        cls.result = json.loads(LEDGER.read_text())['result']
        cls.parent = static.boundary.load_config()['calculation']
        previous = json.loads(static.LEDGER.read_text())['result']
        saved = previous['coefficient_profiles'][-1]
        cls.profile = static.boundary.Profile(saved['nodes'],saved['values'])

    def test_frozen_guards(self):
        with patch.object(static,'digest',return_value='0'*64):
            with self.assertRaisesRegex(ValueError,'Frozen'):
                static.load_config()

    def test_uncomputed_quantities_remain_null(self):
        self.assertTrue(self.result['all_calculation_checks_pass'])
        self.assertFalse(self.result['novelty_claim'])
        for key in ('physical_boundary_action_normalization','finite_asymptotic_Love_matrix',
                    'full_EFT_remainder_bound','lifetime','observational_sensitivity'):
            self.assertIsNone(self.result[key])

    def test_fresh_intertwining_and_wrong_map(self):
        rows = static.analytic_checks(self.config['calculation'])
        self.assertEqual(len(rows),6)
        for row in rows:
            self.assertLess(row['intertwining_error'],1e-35)
            self.assertLess(row['symplectic_error'],1e-35)
            self.assertGreater(row['omitted_metric_in_potential_error'],1e-8)

    def test_exact_log_recurrence_and_physical_normalization(self):
        rows = static.far_zone_checks(self.config['calculation'])
        self.assertTrue(all(row['checks_pass'] for row in rows))
        row = next(row for row in rows if row['eta']=='1/4')
        self.assertEqual(row['master_log_difference'],[['0','-3/5'],['-3/5','-9/4']])
        self.assertEqual(row['physical_leading_log_difference'],[['0','1/5'],['3/10','3/2']])
        for row in rows:
            self.assertEqual(Fraction(row['master_log_difference'][0][0]),0)
            self.assertNotEqual(Fraction(row['master_log_difference'][0][1]),0)

    def test_reconstruction_matches_explicit_source_fields(self):
        model = static.boundary.Model(self.profile,100,self.parent,'full')
        r = 2.7
        p = model.coefficients(r)
        u,v,zu,zv = .2,-.7,.9,.3
        K,_ = static.matrices(r,p,model.eta,model.j2)
        H,B,Hp,P = K@np.array([u,v,zu,zv])
        s = np.sqrt((model.j2-2)/2)
        qhat = np.sqrt(2*model.eta)
        self.assertAlmostEqual(H,p['f']*u+r*zu)
        a = s*(zv+p['f']*p['Ar']*v/(2*p['A']))/np.sqrt(p['A'])-qhat*H/r**2
        self.assertAlmostEqual(B,a/s)
        self.assertAlmostEqual(P,model.j2*np.sqrt(p['A'])*v)
        self.assertAlmostEqual(Hp,2*H/r+(model.j2-2)*u/r+2*qhat*s*np.sqrt(p['A'])*v/r**2)

    def test_regular_column_basis_does_not_change_boundary_map(self):
        model = static.boundary.Model(self.profile,None,self.parent,'RN')
        r = 3.
        K,_ = static.matrices(r,model.coefficients(r),model.eta,model.j2)
        state = K@np.vstack((np.eye(2),static.boundary.rn_response(r,self.parent)))
        Q = np.array([[1.,.2],[-.3,2.]])
        a,b = static.boundary_map(state,r,model),static.boundary_map(state@Q,r,model)
        np.testing.assert_allclose(a['D'],b['D'],atol=1e-14,rtol=1e-14)
        np.testing.assert_allclose(a['flux'],b['flux'],atol=1e-13,rtol=1e-13)

    def test_fresh_physical_RN_evolution_against_exact_regular_solution(self):
        c = {**self.parent,'eta':.25}
        model = static.boundary.Model(self.profile,None,c,'RN')
        start,end = 1.1,3.
        K,_ = static.matrices(start,model.coefficients(start),model.eta,model.j2)
        initial = K@np.vstack((np.eye(2),static.boundary.rn_response(start,c)))
        def rhs(r,state):
            _,N = static.matrices(r,model.coefficients(r),model.eta,model.j2)
            return (N@state.reshape(4,2)).ravel()
        sol = solve_ivp(rhs,(start,end),initial.ravel(),method='DOP853',rtol=1e-11,atol=1e-13)
        self.assertTrue(sol.success)
        K,_ = static.matrices(end,model.coefficients(end),model.eta,model.j2)
        reference = static.boundary_map(K@np.vstack((np.eye(2),static.boundary.rn_response(end,c))),end,model)
        actual = static.boundary_map(sol.y[:,-1].reshape(4,2),end,model)
        np.testing.assert_allclose(actual['D'],reference['D'],rtol=1e-10,atol=1e-11)

    def test_saved_solvers_offsets_and_flux_symmetry(self):
        self.assertEqual(len(self.result['physical_runs']),4)
        for task in self.result['physical_runs']:
            self.assertTrue(task['checks_pass'])
            self.assertEqual(len(task['runs']),4)
            self.assertLess(task['maximum_scaled_discrepancy'],1e-7)
            self.assertLess(task['max_source_condition'],1e6)
            for run in task['runs']:
                for row in run['rows']:
                    self.assertLess(row['physical']['flux_symmetry_scaled'],1e-7)

    def test_physical_boundary_condition_is_not_master_dirichlet(self):
        model = static.boundary.Model(self.profile,None,self.parent,'RN')
        r = 3.
        K,_ = static.matrices(r,model.coefficients(r),model.eta,model.j2)
        Y = static.boundary.rn_response(r,self.parent)
        D = np.array(static.boundary_map(K@np.vstack((np.eye(2),Y)),r,model)['D'])
        self.assertGreater(float(np.max(abs(D-Y))),.01)
        self.assertGreater(abs(D[0,1]-D[1,0]),.01)

    def test_exterior_domain_and_singular_boundary_guard(self):
        model = static.boundary.Model(self.profile,None,self.parent,'RN')
        p = model.coefficients(2.)
        for eta,j2,r,bad in ((0,6,2,p),(.5,2,2,p),(.5,6,0,p),(.5,6,2,{**p,'f':0})):
            with self.assertRaises(ValueError):
                static.matrices(r,bad,eta,j2)
        with self.assertRaises(np.linalg.LinAlgError):
            static.boundary_map(np.zeros((4,2)),2.,model)


if __name__=='__main__':
    unittest.main()

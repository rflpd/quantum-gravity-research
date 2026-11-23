from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import nled_curvature_action as action


class NLEDCurvatureActionTests(unittest.TestCase):
    def setUp(self):
        self.context = mp.workdps(50)
        self.context.__enter__()
        self.addCleanup(self.context.__exit__, None, None, None)

    def test_frozen_sources_and_config(self):
        self.assertEqual(action.load_config()['resources']['workers'], 9)
        with patch.object(action, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                action.load_config()

    def test_exact_geometry_invariants_and_bianchi(self):
        for r, eta in (('3/2', '1/2'), ('7/4', '1/3'), ('10', '0')):
            j = action.frame_jet(r, eta, '2/3')
            v = action.invariants(j)
            for key in ('R', 'divergence2', 'A3_residual', 'A4_residual', 'A5_residual'):
                self.assertEqual(v[key], 0)
            self.assertEqual(v['D2'], 12*j['f']*j['B']**2/j['r']**2)
            r, eta, mu = Q(r), Q(eta), 1+Q(eta)
            self.assertEqual(action.contract('abcd,abcd', j['R'], j['R']),
                             12*mu**2/r**6-48*mu*eta/r**7+56*eta**2/r**8)
            for a, b, c, d in product(range(4), repeat=4):
                R = j['R']
                self.assertEqual(R.get((a, b, c, d), 0)+R.get((b, c, a, d), 0)+R.get((c, a, b, d), 0), 0)
            for a, b, c in product(range(4), repeat=3):
                M = j['M']
                self.assertEqual(M.get((a, b, c), 0)+M.get((b, c, a), 0)+M.get((c, a, b), 0), 0)

    def test_independent_coordinate_holdout(self):
        row = action.geometry_check('11/7', '2/7', '-3/5', '13')
        self.assertTrue(row['checks_pass'], row)

    def test_reject_horizon_and_invalid_geometry(self):
        for args in (('1', '.5', '1'), ('2', '1', '1'), ('2', '.5', '1', '0')):
            with self.assertRaises(ValueError):
                action.frame_jet(*args)

    def test_published_weak_coefficient_holdout(self):
        self.assertTrue(action.weak_check('11/7', '2/7', '9/10')['checks_pass'])

    def test_weak_RN_closed_form_and_total_derivative(self):
        for r, eta in ((Q(3, 2), Q(1, 2)), (Q(11, 7), Q(2, 7)), (Q(10), Q(1, 2))):
            j = action.frame_jet(r, eta, '3/7')
            v = action.invariants(j)
            closed = j['B']**2*(-1/(15*r*r)+(1+eta)/(15*r**3)+eta/(18*r**4))
            self.assertEqual(action.weak_coefficient(j), closed)
            dh = -(5*v['R']*v['F2']-26*v['RicciFF']+2*v['RiemannFF']+24*v['divergence2'])/360
            divergence = j['B']**2*(12*j['f']/r**2-4*j['fp']/r)
            self.assertEqual(action.weak_coefficient(j)-dh, -divergence/180)
            self.assertNotEqual(action.weak_coefficient(j), dh)

    def test_accepted_batch_is_background_only(self):
        path = action.OUTPUT/'curvature_20260918T224707913243Z.json'
        self.assertEqual(action.digest(path.read_bytes()), 'fc58465e12e730c49505dc2a69399bebd3017517c92caebdd3a4deca3f720b52')
        result = json.loads(path.read_text())['result']
        self.assertTrue(result['all_calculation_checks_pass'])
        self.assertEqual(len(result['cases']), 9)
        self.assertTrue(all(row['checks_pass'] for row in result['cases']+result['weak']+result['geometry']))
        for key in ('full_coupled_second_variation', 'scattering_correction_bound', 'full_EFT_remainder_bound', 'lifetime', 'quantum_distinguishability'):
            self.assertIsNone(result[key])
        self.assertFalse(result['novelty_claim'])
        strong = result['cases'][2]
        total = mp.mpf(strong['total_density_over_m4'])
        change = mp.mpf(strong['deleting_gradients_changes_density_by'])
        self.assertGreater(total, 0)
        self.assertLess(total+change, 0)

    def test_green_weak_series_from_B12(self):
        z, u = mp.mpf('1e-7'), mp.mpf('0.31')
        d, g = 1-2*u, u*(1-u)
        b, db, gf = action.separated(z, u)
        expected = ((g-mp.mpf(1)/6, g-mp.mpf(1)/6-(g*g/3-mp.mpf(1)/90)*z*z, -1j*d*g*z/3),
                    (d, d-mp.mpf(2)/3*d*g*z*z, 2j*(g-mp.mpf(1)/6)*z),
                    (1, 1-2*g*z*z, -1j*d*z))
        for actual, target in zip((b, db, gf), expected):
            self.assertLess(max(abs(x-y) for x, y in zip(actual, target)), mp.mpf('1e-21'))

    def test_green_exchange_and_polarity(self):
        for z in (mp.mpf('.01'), mp.mpf('7'), mp.mpf('100')):
            u = mp.mpf('.29')
            for k, (left, right) in enumerate(zip(action.separated(z, u), action.separated(z, 1-u))):
                sign = -1 if k == 1 else 1
                self.assertLess(abs(left[0]-sign*right[0]), mp.mpf('1e-45'))
                self.assertLess(abs(left[1]-sign*right[1]), mp.mpf('1e-45'))
                self.assertLess(abs(left[2]+sign*right[2]), mp.mpf('1e-45'))
            for plus, minus in zip(action.separated(z, u), action.separated(-z, u)):
                self.assertLess(max(abs(a-b) for a, b in zip(plus, (minus[0], minus[1], -minus[2]))), mp.mpf('1e-45'))

    def test_zero_field_Newton_term_on_constant_curvature(self):
        j = action.frame_jet('2', '1/2', '0')
        j['R'] = {(a, b, c, d): Q((a == c)*(b == d)-(a == d)*(b == c), 7)
                  for a, b, c, d in product(range(4), repeat=4)}
        j['Ricci'] = {(a, a): Q(3, 7) for a in range(4)}
        t = mp.mpf('.7')
        pieces, det = action.kernel(j, action.projected_terms(j), t, 8)
        self.assertEqual(det, 1)
        self.assertLess(abs(sum(pieces.values())+t/7), mp.mpf('1e-48'))

    def test_mass_scaling_and_charge_parity(self):
        j = action.frame_jet('3/2', '1/2', '17', '1000')
        reference, _ = action.kernel(j, action.projected_terms(j), mp.mpf('.8'), 24)
        for chi, mass, factor in (('-17', '1000', 1), ('17', '2000', 4)):
            other = action.frame_jet('3/2', '1/2', chi, mass)
            actual, _ = action.kernel(other, action.projected_terms(other), mp.mpf('.8'), 24)
            for key in reference:
                self.assertLess(abs(actual[key]*factor-reference[key]), mp.mpf('1e-48'))

    def test_sparse_contraction_against_dense_einsum(self):
        j = action.frame_jet('7/4', '1/3', '5')
        def dense(tensor, rank):
            result = np.zeros((4,)*rank)
            for index, value in tensor.items():
                result[index] = float(value)
            return result
        F, H, M, R = (dense(j[k], rank) for k, rank in (('F', 2), ('H', 4), ('M', 3), ('R', 4)))
        for labels, dictionaries, arrays in (
                ('ab,acbc', [j['F'], j['H']], [F, H]),
                ('lv,labm,vm,ab', [j['F'], j['R'], action.BASIS[2], action.BASIS[1]],
                 [F, R, dense(action.BASIS[2], 2), dense(action.BASIS[1], 2)]),
                ('abc,mnd,an,bd,cm', [j['M'], j['M'], action.BASIS[0], action.BASIS[1], action.BASIS[1]],
                 [M, M, dense(action.BASIS[0], 2), dense(action.BASIS[1], 2), dense(action.BASIS[1], 2)])):
            self.assertAlmostEqual(float(action.contract(labels, *dictionaries)), float(np.einsum(labels+'->', *arrays)), places=12)

    def test_gauss_rule_integrates_known_polynomial(self):
        value = action.panels_integral(lambda x: [x**14], [mp.mpf(0), mp.mpf('.3'), mp.mpf(1)], 8)[0]
        self.assertLess(abs(value-mp.mpf(1)/15), mp.mpf('1e-48'))

    def test_omitting_gradients_fails_weak_calibration(self):
        j = action.frame_jet('3/2', '1/2', '1/100000')
        t = mp.mpf('.7')
        pieces, det = action.kernel(j, action.projected_terms(j), t, 24)
        restricted = sum(v for k, v in pieces.items() if k not in ('second_derivative', 'gradient_squared'))
        target = action.number(action.weak_coefficient(j))
        self.assertGreater(abs(det*restricted/t**3-target)/abs(target), mp.mpf('.1'))


if __name__ == '__main__':
    unittest.main()

import copy
from fractions import Fraction as Q
import json
from pathlib import Path
import sys
import unittest

import mpmath as mp
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_polyakov_reconstruction as model


class PolyakovReconstructionTests(unittest.TestCase):
    def test_mack_normalization_before_conservation(self):
        result = model.mack_check()
        self.assertEqual(result['unnormalized_conserved'], '0')
        self.assertEqual(result['monic_conserved_residual'], '0')
        self.assertIn('s*(s + t)', result['normalized_conserved'])

    def test_direct_projection_and_contact_ratio(self):
        result = model.projection_algebra()
        self.assertEqual(result['K_bare_direct'], '-9/4')
        self.assertEqual(result['K_polyakov'], '-21/4')
        self.assertEqual(sp.simplify(sp.sympify(result['constant_contact_ratio'])
                                     -(5-8*sp.log(2))), 0)

    def test_stress_expansion_and_tail(self):
        with mp.workdps(60):
            for v in (mp.mpf('.4'), mp.mpf(1), mp.mpf('1.7')):
                value, bound, _ = model.stress_series(mp.mpf('.1'), v, 8)
                self.assertLess(abs(value-model.stress_block(mp.mpf('.1'), v)), bound)

    def test_logarithmic_integral_representation(self):
        with mp.workdps(50):
            for v in (mp.mpf('.5'), mp.mpf(1), mp.mpf(2)):
                u = mp.mpf('.1')
                _, _, leading = model.stress_series(u, v, 4)
                integral = 9*mp.quad(lambda x: mp.log1p(-u*x*(1-x)/(1-(1-v)*x)), [0, 1])
                self.assertLess(abs(model.stress_block(u, v)-leading-integral), mp.mpf('1e-45'))

    def test_complete_regulated_pinch(self):
        with mp.workdps(60):
            for h in (mp.mpf('.2'), mp.mpf('.01')):
                value, closed = model.regulated_pinch(mp.mpf('.1'), mp.mpf('.4'), h)
                self.assertLess(abs(value-closed), mp.mpf('1e-45'))

    def test_missing_trace_is_rejected(self):
        with mp.workdps(50):
            wrong, exact = model.regulated_pinch(mp.mpf('.1'), 1, mp.mpf('.05'), True)
            self.assertEqual(exact, 0)
            self.assertGreater(abs(wrong-exact), 10)

    def test_regulated_amplitude_limit(self):
        with mp.workdps(50):
            S, T = mp.mpc('.7', '.3'), mp.mpc('1.1', '-.2')
            target = model.cyclic_amplitude(S, T, count=40)
            errors = [abs(model.regulated_cyclic(S, T, mp.mpf(e), count=40)-target)
                      for e in ('.01', '.001', '.0001')]
            self.assertLess(errors[1], errors[0]/5)
            self.assertLess(errors[2], errors[1]/5)

    def test_cyclic_identity_and_wrong_factor(self):
        with mp.workdps(50):
            S, T = mp.mpc('.7', '.2'), mp.mpc('1.1', '.4')
            value = model.cyclic_amplitude(S, T, count=30)
            reduced = model.reduced_amplitude(S, T, count=30)
            self.assertLess(abs(value-reduced), mp.mpf('1e-40'))
            self.assertGreater(abs(2*value-reduced), 1)
            self.assertLess(abs(value-model.cyclic_amplitude(T, S, count=30)), mp.mpf('1e-40'))

    def test_finite_weight_sum_not_infinite(self):
        with mp.workdps(50):
            W = mp.gamma(3)/mp.gamma(mp.mpf('2.5'))**2
            self.assertLess(sum(model.weights(mp.mpf('1.5'), 64)), W)

    def test_exact_invariant_certificate(self):
        result = model.coefficient_certificate()
        gap = result['gap_from_formal']
        self.assertGreater(Q(gap['lower']), Q(23))
        self.assertLess(Q(gap['upper']), Q(24))
        self.assertTrue(result['shared_Barnes_integral_certificate'])
        self.assertFalse(result['independent_integration_algorithm'])

    def test_invalid_domains(self):
        for count in (0, -1, True, 2.5):
            with self.assertRaises(ValueError):
                model.weights(1.5, count)
        with self.assertRaises(ValueError):
            model.stress_series(4, 1, 8)
        with self.assertRaises(ValueError):
            model.stress_block(4, 1)
        with self.assertRaises(ValueError):
            model.cyclic_amplitude(0, 1)
        for function in (model.cyclic_amplitude, model.reduced_amplitude):
            for S in (0, float('nan'), float('inf')):
                with self.assertRaises(ValueError):
                    function(S, 1)
        with self.assertRaises(ValueError):
            model.regulated_pinch(.1, 1, 0)

    def test_report_replay_and_exact_perturbation(self):
        result = model.build()
        model.verify_report(json.loads(model.OUT.read_text()), result)
        wrong = copy.deepcopy(result)
        interval = wrong['coefficients']['gap_from_formal']
        interval['lower'] = str(Q(interval['lower'])+Q(1, 10**80))
        with self.assertRaises(AssertionError):
            model.verify_report(wrong, result)
        self.assertFalse(result['physical_baseline_changed'])
        self.assertFalse(result['community_novelty_established'])
        self.assertTrue(result['full_dimensionally_regulated_limit_verified'])


if __name__ == '__main__':
    unittest.main()

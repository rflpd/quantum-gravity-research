import json
import copy
import math
from pathlib import Path
import sys
import unittest

import numpy as np
import sympy as sp
from scipy.special import gamma

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_mellin_inverse as model


class MellinInverseTests(unittest.TestCase):
    def test_general_mack_polynomial(self):
        H, s, t = sp.symbols('H s t')
        original = (2*H-t-3)*(2*H-t-1)/(8*H*(1-2*H))
        original -= (-8*H*s*s-8*H*s*t-2*H*t*t-4*H*t-2*H+t*t+4*t+3)/(8*H)
        self.assertEqual(sp.factor(original-s*(s+t)-t*(H-1)*(t+2)/(2*(2*H-1))), 0)

    def test_linear_regular_term_cancellation(self):
        for D in (1.2, 1.5, 2.5):
            for H in (1, 1.01, 1.05):
                prefactor = -2*math.pi**(1-H)*D*D/(gamma(H+1)*gamma(D+1-H)**2)
                W = gamma(H+1)*gamma(1-H+2*D)/gamma(D+1)**2
                regular_s = 2*math.pi**(1-H)*gamma(2*D-H)*(H-2*D)/(gamma(D)**2*gamma(D+1-H)**2)
                self.assertAlmostEqual(-prefactor*W+regular_s, 0, places=12)

    def test_mellin_pair_symmetry(self):
        for D in (1.2, 1.5, 2.5):
            s, t = -0.7+0.3j, 1.1+0.8j
            self.assertLess(abs(model.mellin_limit(s, t, D)-model.mellin_limit(-s-t, t, D)), 1e-12)

    def test_pinch_continuation_and_v_reflection(self):
        for v in (0.1, 0.64, 1, 3):
            exact = model.leading_pole(v)
            self.assertAlmostEqual(exact, model.leading_pole(1/v), places=12)
            errors = [abs(model.continued_pole(0.09, v, 1.5, 1+eta)-exact)
                      for eta in (0.01, 0.002, 0.0001)]
            if v != 1:
                self.assertGreater(errors[0], errors[1])
                self.assertGreater(errors[1], errors[2])
            else:
                self.assertLess(max(errors), 1e-40)
        self.assertEqual(model.leading_pole(1), 0)

    def test_direct_log_barnes_and_gauss(self):
        for D in (1.2, 1.5, 2.5):
            row = model.scalar_log_data(D)
            weights = model.pole_weights(D, 2048)
            explicit = sum(w/(2*D-2*m) for m, w in enumerate(weights))
            self.assertAlmostEqual(explicit, row['S_at_2D'], places=10)
            pair = -2*D*D*(2*D-3)/(4*D*D-1)
            number = -8*D*D*(D-1)/(2*D-1)
            self.assertAlmostEqual(row['pair_binding_G'], pair, places=12)
            self.assertAlmostEqual(row['full_log_z'], 2*(pair+number), places=11)
        self.assertAlmostEqual(model.scalar_log_data(1.5)['full_log_z'], -9, places=12)

    def test_full_crossing_and_pair_exchange(self):
        for z in (0.05, 0.2, 0.4):
            full = model.full_exchange(z, **model.REFINED)['total']
            crossed = (z/(1-z))**3*model.full_exchange(1-z, **model.REFINED)['total']
            self.assertLess(abs(full-crossed), 1e-11)
        for u, v in ((0.09, 0.49), (0.2, 0.8), (4, 2)):
            left = model.single_exchange(u, v)['total']
            right = model.single_exchange(u/v, 1/v)['total']
            self.assertLess(abs(left-right), 1e-10)

    def test_grid_contour_refinement_and_ward_limit(self):
        for z in (0.1, 0.3, 0.5):
            high = model.full_exchange(z, **model.REFINED)['total']
            default = model.full_exchange(z)['total']
            shifted = model.full_exchange(z, contour=0.3, **model.REFINED)['total']
            self.assertLess(abs(high-default), 2e-9)
            self.assertLess(abs(high-shifted), 2e-9)
        errors = [abs(model.full_exchange(z, **model.REFINED)['total']/(1.5*z*z)-1)
                  for z in (0.01, 0.001, 0.0001)]
        self.assertGreater(errors[0], errors[1])
        self.assertGreater(errors[1], errors[2])
        self.assertLess(errors[-1], 0.005)

    def test_entropy_log_trend(self):
        scaled = []
        for angle in (0.08, 0.04, 0.02):
            value = model.entropy_coefficient(angle, nodes=48, **model.REFINED)
            theta = 2*angle
            scaled.append((value-theta**4/40)/theta**6)
        slopes = [(b-a)/math.log(0.5) for a, b in zip(scaled, scaled[1:])]
        self.assertLess(abs(slopes[-1]+9/140), 1e-4)
        self.assertLess(abs(slopes[-1]+9/140), abs(slopes[0]+9/140))

    def test_missing_channel_and_pole_controls(self):
        row = model.full_exchange(0.3)
        self.assertGreater(abs(row['total']-row['direct']), 1e-3)
        direct = model.single_exchange(0.09, 0.49)
        self.assertGreater(abs(direct['total']-direct['fixed_contour']), 0.1)

    def test_pole_tail_bound(self):
        k = sp.symbols('k', nonnegative=True)
        difference = 4*(k+1)**3-(2*k+1)**2*(k+2)
        self.assertEqual(sp.expand(difference), 3*k+2)
        weights = model.pole_weights(1.5, 4096)
        m = np.arange(1, len(weights))
        self.assertTrue(np.all(weights[1:] <= 1/(4*m.astype(float)**4)))
        for count in (16, 32, 128):
            for imag in (0, 1, 10):
                t = 1+1j*imag
                tail = sum(w/(t-2*m) for m, w in enumerate(weights) if m >= count)
                self.assertLess(abs(tail), 1/(16*(count-1)**4))
        for angle in (0.1, 0.3):
            low = model.entropy_coefficient(angle, nodes=32, count=16, step=0.04, cutoff=10)
            high = model.entropy_coefficient(angle, nodes=32, **model.REFINED)
            self.assertLess(abs(low-high), model.entropy_pole_tail_bound(angle, 16))
            self.assertLess(model.entropy_pole_tail_bound(angle, 512), 1e-11)
            A = math.sin(angle)**2
            closed = 27/(64*511**4)*(A/(3*math.sqrt(1-A))
                     +5*math.pi*A**2.5/64*((1-A)**(-2)+(1-A)**(-0.5)))
            self.assertAlmostEqual(model.entropy_pole_tail_bound(angle, 512)/closed, 1, places=12)

    def test_validation(self):
        for D, H, n in ((1, 1, 10), (1.5, 0.9, 10), (1.5, 1.5, 10), (1.5, 1, 0)):
            with self.assertRaises(ValueError):
                model.pole_weights(D, n, H)
        for z in (0, 1, -0.1, math.nan):
            with self.assertRaises(ValueError):
                model.full_exchange(z)
        with self.assertRaises(ValueError):
            model.kernel(contour=0.5)
        with self.assertRaises(ValueError):
            model.entropy_coefficient(math.pi/2)
        with self.assertRaises(ValueError):
            model.entropy_coefficient(0.2, nodes=1)

    def test_report_replay_and_scope(self):
        result = model.build()
        model.verify_report(json.loads(model.OUT.read_text()), result)
        wrong = copy.deepcopy(result)
        wrong['log_checks'][0]['adjacent_log_slope'] = 0
        with self.assertRaises(AssertionError):
            model.verify_report(wrong, result)
        self.assertTrue(result['combined_replica_Q1_evaluated'])
        self.assertTrue(result['ground_scalar_log_derived_from_mellin'])
        for key in ('uses_binding_report_to_compute_correlator', 'direct_bulk_reduced_entropy_computed',
                    'termwise_QES_reconstruction', 'certified_total_quadrature_error',
                    'finite_G_remainder_controlled', 'novelty_established'):
            self.assertFalse(result[key], key)


if __name__ == '__main__':
    unittest.main()

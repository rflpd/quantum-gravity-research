import json
import math
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
import warnings

import numpy as np
from scipy.integrate import IntegrationWarning, quad
from scipy.special import hyp2f1
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_fourpoint_entropy as model
from entropy_remainder_bounds import hessian


class FourpointEntropyTests(unittest.TestCase):
    def test_bkm_kernel_and_factor_two(self):
        sigma = np.diag([0.2, 0.3, 0.5])
        delta = np.array([[0.1, 0.04j, 0.07], [-0.04j, -0.03, 0.02], [0.07, 0.02, -0.07]])
        p = np.diag(sigma)
        A = delta/np.sqrt(p[:, None]*p[None, :])

        def integrand(u):
            correlator = np.sum(abs(A)**2*np.sqrt(p[:, None]*p[None, :])
                                *np.cos(u*np.log(p[:, None]/p[None, :])))
            return math.pi*correlator/(4*math.cosh(math.pi*u)**2)

        value = quad(integrand, -12, 12, epsabs=1e-13)[0]
        self.assertAlmostEqual(value, hessian(sigma, delta)/2, places=12)
        self.assertGreater(abs(value-hessian(sigma, delta)), 0.01)

    def test_bilocal_cross_ratio(self):
        for angle in (0.05, 0.3, 0.7):
            for u in (-2, -0.4, 0, 0.7, 2):
                w1, w2 = np.exp(1j*angle), np.exp(-1j*angle)
                w3, w4 = -np.exp(2*np.pi*u)*w1, -np.exp(2*np.pi*u)*w2
                z = (w1-w2)*(w3-w4)/((w1-w3)*(w2-w4))
                expected = math.sin(angle)**2/math.cosh(math.pi*u)**2
                self.assertAlmostEqual(z.real, expected, places=13)
                self.assertLess(abs(z.imag), 1e-14)

    def test_compact_and_modular_integrals(self):
        for angle in (0.05, 0.3, 0.7):
            compact = model.project(angle, model.free_connected)[0]
            def integrand(u):
                sech2 = 1/math.cosh(math.pi*u)**2
                return math.pi/4*sech2*model.free_connected(math.sin(angle)**2*sech2)
            direct = quad(integrand, -10, 10, epsabs=1e-20, epsrel=1e-11)[0]
            self.assertLess(abs(compact/direct-1), 1e-10)

    def test_power_and_log_moments(self):
        for angle in (0.1, 0.4):
            for power in (1.2, 2, 3, 4.5):
                for logarithm in (False, True):
                    callback = lambda z: z**power*(math.log(z) if logarithm else 1)
                    numeric = model.project(angle, callback)[0]
                    exact = model.projected_power(angle, power, logarithm)
                    self.assertLess(abs(numeric/exact-1), 1e-10)
        self.assertEqual(model.projected_power(0, 3, True), 0)

    def test_free_hypergeometric_form(self):
        for D in (1.2, 1.5, 2.5):
            for angle in (0.1, 0.4, 0.7):
                A = math.sin(angle)**2
                expected = model.power_moment(2*D)*A**(2*D)
                expected *= 1+hyp2f1(2*D, 2*D+1, 2*D+1.5, A)
                self.assertLess(abs(model.project(angle, lambda z: model.free_connected(z, D))[0]/expected-1), 1e-10)

    def test_stress_small_interval_coefficients(self):
        a = sp.symbols('a')
        exact = sp.Rational(3, 2)*(sp.Rational(4, 15)*sp.sin(a)**4
                                  +sp.Rational(8, 35)*sp.sin(a)**6)
        expansion = sp.series(exact, a, 0, 8).removeO().expand()
        self.assertEqual(expansion.coeff(a, 4)/16, sp.Rational(1, 40))
        self.assertEqual(expansion.coeff(a, 6)/64, sp.Rational(1, 840))
        remainders = []
        for angle in (0.08, 0.04, 0.02):
            theta = 2*angle
            value = model.project(angle, model.stress_connected_G)[0]
            remainders.append(value-theta**4/40-theta**6/840)
        for x, y in zip(remainders, remainders[1:]):
            self.assertLess(abs(x/y-256), 1)

    def test_conditional_binding_log_not_independent_result(self):
        K = sp.Rational(-9, 2)
        J3 = sp.Rational(8, 35)
        # External scalar normalization is 2; log(sin^2(theta/2)) gives 2 log(theta).
        relative_log = 2*K*J3*2/64
        self.assertEqual(relative_log, -sp.Rational(9, 140))
        self.assertEqual(-relative_log, sp.Rational(9, 140))

    def test_identity_subtraction_negative_control(self):
        value = model.project(0.2, model.free_connected)[0]
        wrong = model.project(0.2, lambda z: 1+model.free_connected(z))[0]
        self.assertAlmostEqual(wrong-value, 0.5, places=13)
        z = 0.2
        crossed_weight = (z/(1-z))**3
        self.assertAlmostEqual(1+model.free_connected(z),
                               crossed_weight*(1+model.free_connected(1-z)), places=12)
        stress_residual = model.stress_connected_G(z)-crossed_weight*model.stress_connected_G(1-z)
        self.assertGreater(abs(stress_residual), 1e-3)

    def test_validation_and_quadrature_warning(self):
        for angle in (-0.1, math.pi/2, math.inf, math.nan):
            with self.assertRaises(ValueError):
                model.project(angle, model.free_connected)
        for p in (0, -1, math.nan):
            with self.assertRaises(ValueError):
                model.power_moment(p)
        with self.assertRaises(ArithmeticError):
            model.project(0.1, lambda z: math.nan)
        with self.assertRaises(ValueError):
            model.free_connected(1)
        def bad_quad(*args, **kwargs):
            warnings.warn('deliberate control', IntegrationWarning)
            return 0, 0
        with patch.object(model, 'quad', bad_quad):
            with self.assertRaises(IntegrationWarning):
                model.project(0.1, model.free_connected)

    def test_report_replay_and_scope(self):
        result = model.build()
        model.verify_report(json.loads(model.OUT.read_text()), result)
        for key in ('full_gravitational_fourpoint_evaluated',
                    'independent_interacting_bulk_entropy_computed',
                    'interaction_log_independently_computed',
                    'finite_G_remainder_controlled', 'novelty_established'):
            self.assertFalse(result[key], key)


if __name__ == '__main__':
    unittest.main()

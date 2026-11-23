from fractions import Fraction
import json
import math
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import sympy as sp
from scipy.integrate import IntegrationWarning

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_radial_binding as radial


class RadialBindingTests(unittest.TestCase):
    def test_channel_primitives(self):
        r, h = sp.symbols('r h', positive=True)
        F = 1+r*r
        f = F**(-h)/sp.sqrt(2*sp.pi)
        xn = sp.diff(f, r)**2+(2*h*f/F)**2
        xp = sp.diff(f, r)**2-(2*h*f/F)**2
        mn = h*(1-F**(1-2*h))
        mpair = -h*r*r*F**(-2*h)
        for X, mass in ((xn, mn), (xp, mpair)):
            density = sp.pi*r*(F*X+4*h*(h-1)*f*f)
            self.assertEqual(sp.simplify(sp.diff(mass, r)-density), 0)

    def test_direct_channels_and_formula(self):
        for h in (0.6, 0.75, 1, 1.25, 2):
            row = radial.binding(h)
            self.assertAlmostEqual(row['number_integral'], h*h*(2*h-1)/(2*math.pi*(4*h-1)), places=11)
            self.assertAlmostEqual(row['pair_integral'], h*h*(4*h-3)/(4*math.pi*(16*h*h-1)), places=11)
            self.assertAlmostEqual(row['connected_binding_G'], row['analytic_binding_G'], places=9)

    def test_oscillating_pair_momentum_constraint(self):
        r, h = sp.symbols('r h', positive=True)
        F = 1+r*r
        f = F**(-h)/sp.sqrt(2*sp.pi)
        mpair = -h*r*r*F**(-2*h)
        lhs = -4*sp.I*h*mpair
        rhs = 2*sp.pi*r*F*(-2*sp.I*h*f)*sp.diff(f, r)
        self.assertEqual(sp.simplify(lhs-rhs), 0)

    def test_lapse_constraint_at_fixed_canonical_data(self):
        r, h, q, p = sp.symbols('r h q p', positive=True)
        F = 1+r*r
        X = 2*h*h/sp.pi*F**(-2*h-2)*(r*r*q*q+p*p)
        delta1 = 8*h*h*(q*q/(2*h)*F**(-2*h)+(p*p-q*q)/(2*h+1)*F**(-2*h-1))
        self.assertEqual(sp.simplify(sp.diff(delta1, r)+8*sp.pi*r*X), 0)

    def test_special_case_discrepancy_not_fitted_away(self):
        c = radial.exact_special_case()
        self.assertEqual(c['radial_binding_G'], Fraction(-9, 2))
        self.assertEqual(c['formal_VMFT_binding_G'], -9)
        self.assertEqual(c['radial_gamma_1c'], Fraction(-27, 4))
        self.assertEqual(c['entropy_log_if_radial_input_adopted'], Fraction(9, 70))
        self.assertNotEqual(c['entropy_log_if_radial_input_adopted'], c['prior_conditional_entropy_log'])
        self.assertAlmostEqual(radial.binding(0.75)['pair_channel_G'], 0, places=12)

    def test_fock_connected_difference_and_counterterms(self):
        row = radial.binding(0.75)
        for dimension in (7, 10, 20):
            for linear, constant in ((0, 0), (2, 3), (-4, 0.25)):
                value = radial.oscillator_connected(row['number_integral'], row['pair_integral'], dimension, linear, constant)
                self.assertAlmostEqual(value, row['connected_binding_G'], places=12)

    def test_fixed_data_free_mass_including_slow_tail(self):
        for h in (0.500001, 0.6, 0.75, 1.25):
            for q, p in ((1, 0), (0, 1), (0.6, 0.8)):
                self.assertAlmostEqual(radial.canonical_mass(0, h, q, p), h*(q*q+p*p)/2, places=10)

    def test_fixed_data_constraint_derivative(self):
        for h in (0.6, 0.75, 1.25):
            for q, p in ((1, 0), (0, 1), (0.6, 0.8)):
                expected = radial.classical_quartic(h, q, p)
                for step in (1e-4, 5e-5):
                    derivative = (radial.canonical_mass(step, h, q, p)-radial.canonical_mass(-step, h, q, p))/(2*step)
                    self.assertTrue(math.isclose(derivative, expected, rel_tol=2e-7, abs_tol=2e-9), (h, q, p, step))

    def test_phase_average_matches_normal_ordered_quartic(self):
        h, points = 0.75, 16
        mean = sum(radial.classical_quartic(h, 2*math.cos(2*math.pi*k/points),
                                          2*math.sin(2*math.pi*k/points)) for k in range(points))/points
        self.assertAlmostEqual(2*mean, radial.binding(h)['connected_binding_G'], places=10)

    def test_invalid_inputs_and_warning_guard(self):
        for h in (0.5, -1, float('nan'), float('inf')):
            with self.assertRaises(ValueError):
                radial.binding(h)
        with self.assertRaises(ValueError):
            radial.oscillator_connected(1, 1, dimension=3)
        with self.assertRaises(ValueError):
            radial.canonical_mass(1, 0.75, 1, 0)
        with patch.object(radial, 'quad', side_effect=IntegrationWarning('diagnostic')):
            with self.assertRaises(IntegrationWarning):
                radial.canonical_mass(0, 0.75, 1, 0)

    def test_scope_and_report_replay(self):
        report = radial.build()
        radial.verify(json.loads(radial.OUT.read_text()), report)
        self.assertTrue(report['discrepancy_with_formal_VMFT'])
        for key in ('changed_prior_report', 'full_gravity_equivalence_established',
                    'bulk_entropy_log_reproduced', 'physical_CFT_completion_established',
                    'full_order_G_entropy', 'certified_quadrature', 'novelty_established'):
            self.assertFalse(report[key], key)


if __name__ == '__main__':
    unittest.main()

import copy
from fractions import Fraction
import json
from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_covariant_exchange as exchange


class CovariantExchangeTests(unittest.TestCase):
    def test_direct_exchange_coefficient(self):
        for h in (0.6, 0.75, 1, 1.25, 2):
            result = exchange.exchange(h)
            expected = -8*h*h*(32*h*h-4*h-7)/(16*h*h-1)
            self.assertAlmostEqual(result['connected_exchange_G'], expected, places=10)

    def test_number_and_pair_are_both_needed(self):
        at_special_mass = exchange.exchange(0.75)
        self.assertAlmostEqual(at_special_mass['number_exchange_G'], -4.5, places=12)
        self.assertAlmostEqual(at_special_mass['pair_exchange_G'], 0, places=12)
        self.assertGreater(abs(exchange.exchange(1)['pair_exchange_G']), 0.5)
        self.assertGreater(exchange.exchange(0.6)['pair_exchange_G'], 0.3)

    def test_all_einstein_components(self):
        for channel in ('number', 'pair', 'gauge'):
            for h in (0.6, 0.75, 1.25):
                for t, r in ((0, 0.3), (0.17, 0.8), (0.4, 2), (0.63, 5)):
                    row = exchange.field_equation_check(h, t, r, channel)
                    self.assertLess(row['einstein_residual'], 2e-9, row)
                    self.assertLess(row['complex_step_difference'], 1e-10, row)
                    self.assertLess(row['background_ricci_residual'], 1e-10, row)

    def test_half_response_fails_equation(self):
        for channel in ('number', 'pair'):
            row = exchange.field_equation_check(0.75, 0.17, 0.8, channel, scale=0.5)
            self.assertGreater(row['einstein_residual'], 0.01)

    def test_pure_gauge_integral_and_missing_tr_control(self):
        for h in (0.6, 0.75, 1.25):
            for channel in ('number', 'pair'):
                value = exchange.integrate(lambda r: exchange.gauge_contraction(r, h, channel))[0]
                self.assertLess(abs(value), 1e-10)
            incomplete = exchange.integrate(lambda r: exchange.gauge_contraction(r, h, 'pair', False))[0]
            self.assertGreater(abs(incomplete), 0.01)

    def test_metric_directional_derivative_at_two_real_steps(self):
        functions = exchange.compiled_jets()
        base = np.asarray(functions['background'](0.75, 0.17, 0.8), dtype=float)
        for channel in ('number', 'pair'):
            tangent = np.asarray(functions[channel](0.75, 0.17, 0.8), dtype=float)
            expected = exchange.linear_action(base, tangent)
            for step in (1e-5, 5e-6):
                derivative = (exchange.mixed_ricci(base+step*tangent)-exchange.mixed_ricci(base-step*tangent))/(2*step)
                self.assertLess(np.max(abs(derivative-expected)), 2e-7)

    def test_renormalization_conditions_are_distinct(self):
        connected_G = Fraction(-9, 2)
        gamma = 3*connected_G/2
        physical_mass_fixed_log = -gamma/105
        bare_mass_benchmark_log = -(gamma+3*Fraction(-9, 4))/105
        self.assertEqual(physical_mass_fixed_log, Fraction(9, 140))
        self.assertEqual(bare_mass_benchmark_log, Fraction(9, 70))
        self.assertNotEqual(physical_mass_fixed_log, bare_mass_benchmark_log)

    def test_invalid_inputs(self):
        for h in (0.5, float('nan'), float('inf')):
            with self.assertRaises(ValueError):
                exchange.exchange(h)
        for channel in ('unknown', ''):
            with self.assertRaises(ValueError):
                exchange.response_components(1, 0.75, channel)
        with self.assertRaises(ValueError):
            exchange.field_equation_check(0.75, 0, 0, 'pair')

    def test_scope_and_numerical_replay(self):
        report = exchange.build()
        exchange.verify_report(json.loads(exchange.OUT.read_text()), report)
        self.assertTrue(report['connected_tree_exchange_matches_radial'])
        for key in ('uses_prior_binding_to_compute_exchange', 'full_boundary_correlator_computed',
                    'independent_bulk_entropy_computed', 'full_order_G_entropy', 'novelty_established'):
            self.assertFalse(report[key])
        changed = copy.deepcopy(report)
        changed['field_equation_checks']['pair'][0]['einstein_residual'] += 0.01
        with self.assertRaises(AssertionError):
            exchange.verify_report(changed, report)


if __name__ == '__main__':
    unittest.main()

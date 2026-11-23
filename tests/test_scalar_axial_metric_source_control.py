from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import scalar_axial_metric_source_control as control


class MetricSourceTests(unittest.TestCase):
    def test_direct_lie_derivative(self):
        residuals = control.symbolic_checks()
        self.assertEqual(len([key for key in residuals if key.startswith('lie_')]), 16)
        for key, residual in residuals.items():
            if key.startswith('lie_') or key.startswith('invariant_'):
                self.assertEqual(residual, '0', key)

    def test_angular_action_and_measure(self):
        residuals = control.symbolic_checks()
        for key in ('angular_action', 'tortoise_measure', 'gauge_is_boundary_minus_ward'):
            self.assertEqual(residuals[key], '0', key)

    def test_canonical_sign(self):
        residuals = control.symbolic_checks()
        for key in ('legendre_momentum', 'hamiltonian_sign', 'hamiltonian_vs_lagrangian'):
            self.assertEqual(residuals[key], '0', key)

    def test_direct_scalar_action(self):
        fixture = control.direct_action_fixture()
        self.assertGreater(abs(fixture['projected']), .01)
        for component in fixture['components']:
            self.assertGreater(abs(component), 1e-3)
        for row in fixture['rows']:
            self.assertLess(row['error'], 2e-6)

    def test_compact_gauge_and_omissions(self):
        for n in (96, 128, 192):
            fixture = control.gauge_fixture(n)
            self.assertLess(abs(fixture['full']), 1e-9)
            self.assertGreater(abs(fixture['omit_radial']), .1)
            self.assertGreater(abs(fixture['omit_tensor']), .1)


if __name__ == '__main__':
    unittest.main()

from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import ns5_pulse_response as control
import audit_ns5_pulse_integral as audit


class NS5PulseTests(unittest.TestCase):
    def test_covariant_null_equations(self):
        self.assertTrue(control.symbolic()['all_zero'])

    def test_compact_smooth_boundary_pulse(self):
        values, derivative = control.pulse(np.array([0, .1, .25, .4, .5]))
        np.testing.assert_allclose(values, [0, 0, 1, 0, 0], atol=1e-14)
        np.testing.assert_allclose(derivative, 0, atol=1e-13)

    def test_affine_vacuum_boundary(self):
        grid = np.linspace(0, .5, 65)
        data = control.boundary(grid, 0., 1)
        x, y, _, _ = control.vacuum(grid, 0)
        np.testing.assert_allclose(data[:, 0], x, atol=1e-12)
        np.testing.assert_allclose(data[:, 1], y, atol=1e-12)

    def test_vacuum_evolution(self):
        row = control.run_case((64, 0., 0.))
        self.assertLess(row['vacuum_endpoint_error'], 1e-5)
        self.assertLess(row['constraint_norm'], 1e-4)

    def test_global_polarization_parity(self):
        plus, _ = control.nonlinear(48, .02, .02)
        minus, _ = control.nonlinear(48, -.02, -.02)
        np.testing.assert_allclose(plus, minus*np.array([1, 1, -1]), atol=1e-12)

    def test_boundary_focusing_is_not_optional(self):
        grid = np.linspace(0, .5, 129)
        vacuum = control.boundary(grid, 0., 1)
        pulse = control.boundary(grid, .02, 1)
        self.assertLess(pulse[-1, 0], vacuum[-1, 0])
        np.testing.assert_allclose(pulse[:, 1], np.log(pulse[:, 0])/2, atol=1e-14)

    def test_integral_wave_transformation(self):
        self.assertEqual(audit.transform_identity(), '0')

    def test_different_wave_formulations(self):
        integral = audit.evaluate(64)
        diamond = control.mixed_response(64)
        self.assertLess(abs(integral['mixed_x']-diamond['mixed_x']), 5e-5)


if __name__ == '__main__':
    unittest.main()

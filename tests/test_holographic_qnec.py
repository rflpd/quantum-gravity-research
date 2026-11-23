from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_qnec_control as control


class QNECTests(unittest.TestCase):
    def test_thermal_and_fg_normalization(self):
        result = control.algebra()
        for key in ('thermal_residual', 'vacuum_residual', 'fg_radial_residual'):
            self.assertEqual(result[key], '0')
        self.assertEqual(result['fg_g2_tt'], 'M/2')
        self.assertEqual(result['fg_g2_xx'], 'M/2')
        self.assertEqual(result['stress_tt'], 'M*c/(24*pi)')
        self.assertNotEqual(result['wrong_sign_residual'], '0')

    def test_constant_mass_variation(self):
        for direction in (-1, 1):
            for lam in (-.02, 0., .02):
                actual = control.area_variation(2., 10., lam, direction)
                expected = (4-4*direction*lam+2*lam*lam)/12
                self.assertLess(abs(actual-expected), 1e-13)

    def test_shell_crossings_and_empty_support(self):
        self.assertEqual(control.shell_intervals(2., -.1, 0., 1), [])
        crossing = control.shell_intervals(2., .5, 0., 1)
        self.assertEqual(len(crossing), 2)
        self.assertAlmostEqual(crossing[0][1], np.pi/6)
        self.assertAlmostEqual(crossing[1][0], 5*np.pi/6)
        self.assertEqual(control.area_variation(2., -.1, 0., 1), 0.)

    def test_thin_gap_by_moving_geodesic(self):
        for direction in (-1, 1):
            for r in (.1, .25, .45):
                actual = control.finite_difference_gap(2., 2*r, direction, .0005)
                self.assertLess(abs(actual-control.thin_gap(r, direction)), 1e-6)

    def test_high_precision_independent_primitive(self):
        for direction in (-1, 1):
            result = control.high_precision_thin(.25, direction)
            self.assertLess(float(result['error']), 1e-30)

    def test_smooth_bulk_and_convolution(self):
        for direction in (-1, 1):
            for t in (.5, 1., 1.4):
                result = control.smooth_case(2., t, 8., direction)
                self.assertLess(result['normalized_difference'], 1e-7)
                self.assertGreaterEqual(result['convolution'], 0.)

    def test_positive_thin_kernels_and_edge_powers(self):
        for r in np.linspace(.001, .499, 101):
            self.assertGreater(control.thin_gap(r, 1), 0)
            self.assertGreater(control.thin_gap(r, -1), 0)
        result = control.algebra()
        for key in ('incoming_leading_residual', 'incoming_next_residual', 'outgoing_leading_residual'):
            self.assertEqual(result[key], '0')

    def test_fixed_dimensionless_scale(self):
        a = control.smooth_gap(2., .9, 8., 1)
        b = control.smooth_gap(4., 1.8, 4., 1)
        self.assertAlmostEqual(a, b, places=12)

    def test_no_finite_sharp_inward_value_at_edge(self):
        with self.assertRaises(ValueError):
            control.thin_gap(.5, 1)
        with self.assertRaises(ValueError):
            control.area_variation(2., 1., 2., 1)


if __name__ == '__main__':
    unittest.main()

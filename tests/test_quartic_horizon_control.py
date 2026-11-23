from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import quartic_horizon_control as control


class QuarticHorizonTests(unittest.TestCase):
    def test_shifted_horizon_regular(self):
        result = control.horizon_operator()
        self.assertTrue(result['passed'])
        self.assertEqual(result['horizon_residuals_metric_t_metric_r_speed_potential'], ['0']*4)

    def test_metric_and_transformed_slope_agree(self):
        result = control.horizon_operator()
        self.assertEqual(result['slope_correction'], result['metric_slope_correction'])
        self.assertNotEqual(result['slope_correction'], '0')

    def test_exact_boundary_coefficients(self):
        result = control.horizon_operator()
        self.assertEqual(result['slope_GR'], '1/(2*M)')
        self.assertEqual(result['slope_correction'], '-1/(4*M)')
        self.assertEqual(result['quadratic_speed_correction'], '-9/(4*M**2)')
        self.assertEqual(result['potential_slope_correction'], '-11*(2*J + 21)/(64*M**3)')

    def test_omitted_shift_detected(self):
        result = control.horizon_operator()
        self.assertNotEqual(result['unshifted_speed_residual'], '0')
        self.assertNotEqual(result['unshifted_potential_residual'], '0')

    def test_frobenius_substitution(self):
        result = control.frobenius_check()
        self.assertTrue(result['passed'])
        self.assertEqual(result['next_residual'], '0')
        self.assertNotEqual(result['omitting_quadratic_speed_residual'], '0')


if __name__ == '__main__':
    unittest.main()

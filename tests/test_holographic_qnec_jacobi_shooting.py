from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_qnec_jacobi_shooting as shooting


class MultipleShootingTests(unittest.TestCase):
    def test_independent_thermal_coefficients(self):
        row = shooting.calculate_case(0., thermal=True)
        self.assertTrue(row['all_integrations_success'])
        self.assertLess(row['norm_error'], 1e-8)
        self.assertLess(row['matching_residual'], 1e-9)
        self.assertLess(row['identity_error'], 1e-8)
        self.assertLess(row['finite_difference_ode_error'], 1e-6)
        with shooting.mp.workdps(50):
            A1, A2 = shooting.jacobi.static_coefficients('0', 1)
            self.assertLess(float(abs(row['A1']-A1)), 1e-9)
            self.assertLess(float(abs(row['A2']-A2)), 1e-9)

    def test_time_dependent_constraints(self):
        row = shooting.calculate_case(.0005)
        self.assertTrue(row['all_integrations_success'])
        self.assertLess(row['norm_error'], 1e-8)
        self.assertLess(row['matching_residual'], 1e-9)
        self.assertLess(row['identity_error'], 1e-8)
        self.assertLess(row['finite_difference_ode_error'], 1e-6)


if __name__ == '__main__':
    unittest.main()

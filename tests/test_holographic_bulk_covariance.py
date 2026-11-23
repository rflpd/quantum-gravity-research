import sys
import unittest
from pathlib import Path

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_covariance as covariance


class CovarianceTests(unittest.TestCase):
    def test_analytic_and_operator_controls(self):
        with mp.workdps(50):
            for row in covariance.controls():
                self.assertLess(row['operator_form_relative_error'], 1e-40)
                self.assertLess(row.get('analytic_relative_error', 0), 1e-40)

    def test_general_connection_matrices(self):
        with mp.workdps(50):
            gamma = covariance.connections(mp.mpf(2))
            self.assertEqual(gamma[0], -mp.eye(3)/2)
            self.assertEqual(gamma[1][0, 1], mp.mpf('.5'))
            self.assertEqual(gamma[1][1, 0], mp.mpf('-.5'))

    def test_metric_covariantly_constant(self):
        with mp.workdps(50):
            p = covariance.point_values(('.8', '.3', '-.2'))
            h, dh, _ = covariance.jets(lambda q: mp.eye(3)/q[0]**2, p)
            for i, gamma in enumerate(covariance.connections(p[0])):
                self.assertLess(covariance.norm(dh[i]-gamma.T*h-h*gamma), mp.mpf('1e-40'))

    def test_scalar_h_is_tt_but_not_homogeneous(self):
        with mp.workdps(50):
            p = covariance.point_values(('.8', '.3', '-.2'))
            h, dh, ddh = covariance.jets(covariance.scalar_hessian, p)
            residual = -covariance.laplacian_connection(p, h, dh, ddh)-2*h
            self.assertLess(covariance.norm(residual-h)/covariance.norm(h), mp.mpf('1e-40'))
            self.assertLess(covariance.norm(covariance.divergence(p, h, dh)), mp.mpf('1e-40'))
            self.assertLess(abs(sum(h[i, i] for i in range(3))), mp.mpf('1e-40'))

    def test_complete_tensor_has_resolved_separated_residual(self):
        row = covariance.case((('.8', '.3', '-.2'), (0, 1)))
        self.assertTrue(row['nonzero_resolved'])
        for key in ('operator_form_relative_error', 'precision_relative_error',
                    'trace_relative_error', 'divergence_relative_error'):
            self.assertLess(row[key], 1e-30)

    def test_separated_source_leg_symmetry(self):
        with mp.workdps(45):
            a = covariance.evaluate(('.8', '.3', '-.2'), (0, 1), 45)
            b = covariance.evaluate(('.8', '.3', '-.2'), (1, 0), 45)
            self.assertEqual(a['value'], b['value'])
            self.assertEqual(a['residual'], b['residual'])

    def test_input_validation(self):
        for point in ((0, 0, 0), (-1, 0, 0), (1, 'nan', 0), (1, 0), (1, 0, 0, 0)):
            with self.assertRaises(ValueError):
                covariance.point_values(point)
        for workers in (0, 33):
            with self.assertRaises(ValueError):
                covariance.make_report(workers)


if __name__ == '__main__':
    unittest.main()

from fractions import Fraction as F
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import plane_wave_vertex as plane


class PlaneWaveVertexTests(unittest.TestCase):
    def setUp(self):
        context = mp.workdps(60)
        context.__enter__()
        self.addCleanup(context.__exit__, None, None, None)
        self.tolerance = mp.mpf('1e-45')

    def test_frozen_inputs_and_disk(self):
        self.assertEqual(plane.load_config()['resources']['new_stored_source_bytes_max'], 0)
        with patch.object(plane, 'digest', return_value='0'*64):
            with self.assertRaisesRegex(ValueError, 'Frozen'):
                plane.load_config()
        with patch.object(plane.shutil, 'disk_usage') as disk:
            disk.return_value.free = 1
            with self.assertRaisesRegex(ValueError, 'reserve'):
                plane.load_config()

    def test_background_independent_curvature(self):
        for h in ([0, 0], [1, -1], [1, 1]):
            g, inv, gamma, dgamma, riemann, ricci = plane.background(h, '.3')
            self.assertLess(max(abs(v) for v in g*inv-mp.eye(4)), self.tolerance)
            self.assertLess(abs(ricci[0, 0]-sum(h)), self.tolerance)
            for i in range(2):
                self.assertLess(abs(riemann[1][i+2][0][i+2]-h[i]*g[i+2, i+2]), self.tolerance)
            self.assertTrue(all(abs(ricci[i, j]) < self.tolerance for i in range(4) for j in range(4) if (i, j) != (0, 0)))

    def test_full_modes_and_longitudinal_negative_control(self):
        row = plane.mode_row([1, -1], '.3', '5', plane.PLUS, self.tolerance)
        self.assertTrue(row['pass'])
        self.assertTrue(row['omission_detection_required'])
        self.assertTrue(row['omission_detected'])
        self.assertGreater(row['without_hvv']['divergence_max_abs'], mp.mpf('.1'))
        self.assertGreater(row['without_hvv']['Lichnerowicz_max_abs'], mp.mpf('.1'))
        cross = plane.mode_row([1, -1], '.3', '5', plane.CROSS, self.tolerance)
        self.assertTrue(cross['pass'])
        self.assertFalse(cross['omission_detection_required'])

    def test_mode_domains(self):
        for h, u, omega in (([1, 1], 0, 1), ([1, -1], 2, 1), ([0, 0], 0, 0), ([0], 0, 1)):
            with self.assertRaises(ValueError):
                plane.mode_residual(h, u, omega, plane.PLUS)
        for bad in ('nan', 'inf', True):
            with self.assertRaises(ValueError):
                plane.mode_residual([bad, 0], 0, 1, plane.PLUS)
        for p in ([[0, 0], [0, 0]], [[1, 0], [0, 1]], [[0, 1], [0, 0]], [[1]]):
            with self.assertRaises(ValueError):
                plane.polarization(p)

    def test_flat_vertex_and_gauss_hermite(self):
        for p in (plane.CROSS, plane.PLUS):
            for q in (plane.CROSS, plane.PLUS):
                row = plane.vertex_row([0, 0], '.5', '.2', 2, p, q, self.tolerance, 1e-11, 4)
                self.assertTrue(row['pass'])
                self.assertEqual(row['reduced_vertex'], 4*int(p == q))

    def test_vertex_xi_independence_and_reciprocity(self):
        values = []
        for xi in ('.2', '.5', '.8'):
            row = plane.vertex_row([1, -1], '1', xi, 2, plane.PLUS, plane.PLUS, self.tolerance, 1e-11, 4)
            self.assertTrue(row['pass'])
            self.assertGreater(abs(row['hvv_contribution']), mp.mpf('.1'))
            values.append(row['Wick_vertex'])
        self.assertLess(max(abs(v-values[0]) for v in values), self.tolerance)
        rotated = [[1, 1], [1, -1]]
        a = plane.vertex_row([1, -1], '.5', '.2', 2, plane.PLUS, rotated, self.tolerance, 1e-11, 4)
        b = plane.vertex_row([1, -1], '.5', '.2', 2, rotated, plane.PLUS, self.tolerance, 1e-11, 4)
        self.assertTrue(a['pass'] and b['pass'])
        self.assertLess(abs(a['Wick_vertex']-b['Wick_vertex']), self.tolerance)

    def test_gaussian_fourth_moments(self):
        self.assertEqual(plane.gaussian_expectation({(4, 0): 1}, [2j, 3j]), -12)
        self.assertEqual(plane.gaussian_expectation({(2, 2): 1}, [2j, 3j]), -6)
        self.assertEqual(plane.gaussian_expectation({(3, 1): 1}, [2j, 3j]), 0)

    def test_vertex_invalid_parameters(self):
        for t, xi, omega in ((0, '.5', 1), (2, '.5', 1), ('.1', 0, 1), ('.1', 1, 1), ('.1', '.5', -1)):
            with self.assertRaises(ValueError):
                plane.vertex_polynomial([1, -1], t, xi, omega, plane.CROSS, plane.PLUS)
        for order in (0, 2, True):
            with self.assertRaises(ValueError):
                plane.hermite_expectation({(0, 0): 1}, 1, mp.mpf('.5'), [1, 1], order)

    def test_exact_curvature_coefficients(self):
        self.assertEqual(plane.exact_series([1, -1], plane.CROSS, plane.CROSS), [4, 0, F(1, 15)])
        self.assertEqual(plane.exact_series([1, -1], plane.PLUS, plane.PLUS), [4, 0, F(11, 15)])
        self.assertEqual(plane.exact_series(['-1/3', '1/3'], plane.CROSS, plane.CROSS), [4, 0, F(1, 135)])
        for p in (plane.CROSS, plane.PLUS):
            self.assertEqual(plane.exact_series([1, 1], p, p), [4, 2, F(17, 30)])
        self.assertEqual(plane.exact_series([1, -1], plane.CROSS, plane.PLUS), [0, 0, 0])

    def test_small_t_controls(self):
        for h in ([0, 0], [1, -1], [1, 1]):
            for p in (plane.CROSS, plane.PLUS):
                row = plane.series_row(h, p, p, ['.01', '.005'], mp.mpf(10))
                self.assertTrue(row['pass'])

    def test_full_batch_and_unresolved_claims(self):
        result = plane.calculate(json.loads(plane.CONFIG.read_text()))
        self.assertTrue(result['all_checks_pass'])
        self.assertEqual(len(result['mode_cases']), 24)
        self.assertEqual(len(result['vertex_cases']), 144)
        self.assertEqual(len(result['series_cases']), 16)
        self.assertEqual(sum(r['omission_detection_required'] for r in result['mode_cases']), 4)
        for name in ('full_contact_terms', 'full_curved_Ward_identity', 'global_causal_contour',
                     'curvature_operator_matching', 'physical_gravitational_QNM_shift'):
            self.assertIsNone(result[name])
        json.dumps(plane.serial(result), allow_nan=False)


if __name__ == '__main__':
    unittest.main()

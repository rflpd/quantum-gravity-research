import sys
import unittest
from pathlib import Path

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_gauge_bridge as bridge


class GaugeBridgeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.controls = bridge.local_controls()

    def test_full_coefficient_identity(self):
        self.assertTrue(all(r['relative_error'] < 1e-35 for r in self.controls['coefficients']))

    def test_coordinate_gauge_derivatives(self):
        self.assertTrue(all(r['relative_error'] < 1e-35 for r in self.controls['coordinate_components']))

    def test_vectorized_physical_sheets(self):
        self.assertTrue(all(r['vectorized_relative_error'] < 1e-9 for r in self.controls['coefficients']))

    def test_failed_direct_dimension_substitution(self):
        self.assertTrue(all(r['naive_defect_relative_error'] < 1e-35 for r in self.controls['coefficients']))
        with mp.workdps(40):
            z = mp.mpf(2)
            g0, _, h = bridge.scalars_mp(z)
            naive = z*(z-mp.sqrt(z*z-1))/(4*mp.pi)-g0
            self.assertLess(abs(naive-h-1/(4*mp.pi)), mp.mpf('1e-35'))

    def test_dimension_limit(self):
        for row in bridge.dimension_control():
            errors = [r['relative_error'] for r in row['series']]
            self.assertLess(errors[-1], 1e-3)
            self.assertTrue(all(b < a for a, b in zip(errors, errors[1:])))

    def test_geometry_mixed_derivatives(self):
        with mp.workdps(40):
            x, y = tuple(map(mp.mpf, ('.8', '.3', '-.2'))), tuple(map(mp.mpf, ('.6', '0', '0')))
            z, p, q, mixed, _, _ = bridge.geometry_mp(x, y)
            for i in range(3):
                for j in range(3):
                    def varying(a, b):
                        xx, yy = list(x), list(y)
                        xx[i], yy[j] = a, b
                        return bridge.geometry_mp(xx, yy)[0]
                    actual = mp.diff(lambda a: mp.diff(lambda b: varying(a, b), y[j]), x[i])
                    self.assertLess(abs(actual-mixed[i, j]), mp.mpf('1e-35'))

    def test_fields_remain_tracefree(self):
        config = (2, 2, 128, 64)
        for cap in (True, False):
            points, _, tensor = bridge.field_nodes(config, cap)
            metric = bridge.ward.metric(points[:, 1])
            trace = np.sum(np.diagonal(tensor, axis1=-2, axis2=-1)*metric, axis=-1)
            self.assertLess(np.linalg.norm(trace)/np.linalg.norm(tensor), 1e-10)

    def test_invalid_worker_count(self):
        for workers in (0, 29):
            with self.assertRaises(ValueError):
                bridge.run_case((2, 2, 128, 64), workers)


if __name__ == '__main__':
    unittest.main()

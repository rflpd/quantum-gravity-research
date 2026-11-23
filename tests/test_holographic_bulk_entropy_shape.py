import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_entropy_shape as shape


class EntropyShapeTests(unittest.TestCase):
    def test_map_is_null_and_reflected(self):
        v = np.array([0., .5, 2., 10., 100.])
        future = shape.horizon_coordinates(v, .7)
        past = shape.horizon_coordinates(v, .7, side=-1)
        np.testing.assert_allclose(future[-1], 0., atol=1e-14)
        np.testing.assert_allclose(future[0], -past[0], atol=1e-15)
        np.testing.assert_allclose(future[1], past[1], atol=1e-15)

    def test_null_stress_independent_of_metric(self):
        v = np.array([0., .5, 2., 10.])
        actual = shape.null_pair_stress(v, .7, 24)
        expected = shape.kernel_stress(v, .7)
        np.testing.assert_allclose(actual, expected, rtol=1e-7, atol=1e-13)

    def test_horizon_reflection(self):
        v = np.array([0., .5, 2.])
        np.testing.assert_allclose(shape.null_pair_stress(v, .7, 16),
            shape.null_pair_stress(v, .7, 16, side=-1), rtol=1e-13, atol=1e-16)

    def test_half_flux_and_endpoint(self):
        flux = shape.flux_shape(.7, 64, 24)
        self.assertLess(abs(flux/shape.endpoint_shape(.7)-1), 1e-6)

    def test_invalid_horizon_input(self):
        for kwargs in ({'v': -1, 'y': 0}, {'v': 0, 'y': np.nan},
                       {'v': 0, 'y': 0, 'side': 0}, {'v': 0, 'y': 0, 'radius': 2}):
            with self.assertRaises(ValueError):
                shape.horizon_coordinates(**kwargs)


if __name__ == '__main__':
    unittest.main()

import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_nonuniform_uv as subject


class NonuniformUVTests(unittest.TestCase):
    def test_uniform_exact_limit(self):
        ell = .16
        expected = np.array([3., -1., 0.])/(8*np.sqrt(np.pi)*ell**3)
        np.testing.assert_allclose(subject.independent_plane(ell, 0.), expected, atol=1e-12, rtol=1e-12)

    def test_shape_even_and_nonnegative(self):
        for p in (.5, 1., 2.):
            self.assertGreater(subject.shape_exact(.08, p), 0.)
            self.assertEqual(subject.shape_exact(.08, p), subject.shape_exact(.08, -p))

    def test_finite_scale_shift(self):
        p, wall = 1.3, .04
        expected = -wall*p**4*np.log(2)/(128*np.pi)
        self.assertAlmostEqual(subject.finite_limit(p, wall, 2)-subject.finite_limit(p, wall, 1), expected, places=14)


if __name__ == '__main__':
    unittest.main()

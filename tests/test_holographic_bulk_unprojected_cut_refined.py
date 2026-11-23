import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_unprojected_cut_refined as refined


class RefinedUnprojectedTests(unittest.TestCase):
    def test_chirp_against_discrete_sum(self):
        rng = np.random.default_rng(3153)
        values = rng.normal(size=(9, 7))+1j*rng.normal(size=(9, 7))
        for axis in (0, 1):
            a, h = refined.LD('.21'), refined.LD('.03')
            computed = refined.chirp_sum(values, a, h, 13, axis=axis)
            moved = np.moveaxis(values, axis, -1)
            transform = np.exp(2j*(a+h*np.arange(moved.shape[-1]))[:, None]*np.arange(13))
            expected = np.moveaxis(moved@transform, -1, axis)
            self.assertLess(refined.base.relative(computed, expected), 1e-14)

    def test_support_transform(self):
        coeff = refined.moments(256, 512, 32)
        for p, q in ((0, 0), (2, 0), (0, 2), (10, 3), (32, 17)):
            self.assertLess(refined.base.relative(coeff[p, q], refined.base.direct_moment(p, q)), 1e-7)

    def test_adm_no_second_time_derivative(self):
        for row in refined.adm_controls():
            self.assertLess(row['relative_error'], 1e-10)
        j = refined.base.single_jet(3, 2, .8, .17, .31)
        expected = refined.adm_constraints(.8, j)
        j[4] += 1000
        np.testing.assert_array_equal(refined.adm_constraints(.8, j), expected)


if __name__ == '__main__':
    unittest.main()

import sys
from pathlib import Path
import unittest

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_kernel_constraint as constraint


class ConstraintKernelTests(unittest.TestCase):
    def test_operator_delta_and_tail(self):
        self.assertEqual(constraint.symbolic(), dict(radial_equation='0', delta_flux='-1', scaled_boundary_tail='1/3'))

    def test_kernel_and_derivative(self):
        for delta in (1e-15, 1e-6, .4, 7., 100., 1e8):
            actual = constraint.green(delta)
            with mp.workdps(60):
                d = mp.mpf(delta)
                q = lambda w: (w*mp.log((w+1)/(w-1))/2-1)/(2*mp.pi)
                expected = [float(q(1+d)), float(mp.diff(q, 1+d))]
            np.testing.assert_allclose(actual, expected, rtol=1e-12, atol=0.)

    def test_original_wedge_image(self):
        z = np.geomspace(.01, 10, 30)
        k, kz = constraint.kernel(z, np.zeros_like(z), .8, 1.2)
        reflected, rdz = constraint.kernel(z, np.zeros_like(z), .8, -1.2)
        np.testing.assert_array_equal(k, reflected)
        np.testing.assert_array_equal(kz, rdz)

    def test_duffy_area(self):
        for z, x in ((.8, 1.2), (.9, 1.6)):
            p, w = constraint.quadrature(8, z, x, .03)
            self.assertAlmostEqual(w.sum(), (1.4-.03)*3.7, places=13)
            self.assertGreater(np.min(p[:, 0]), .03)
            self.assertLess(np.max(p[:, 0]), 1.4)

    def test_invalid_kernel(self):
        for d in (0., -1., np.nan):
            with self.assertRaises(ValueError):
                constraint.green(d)


if __name__ == '__main__':
    unittest.main()

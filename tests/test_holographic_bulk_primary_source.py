import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_primary_source as subject


class PrimarySourceTests(unittest.TestCase):
    def test_invalid_inputs(self):
        for dimension in (2., np.nan, np.inf):
            with self.assertRaises(ValueError):
                subject.kernel_field(dimension, 1.)
        with self.assertRaises(ValueError):
            subject.mode_field(3., -1.)
        with self.assertRaises(ValueError):
            subject.mode_field(3., 1., True)
        with self.assertRaises(ValueError):
            subject.global_wedge((3., 1., 32, 32, 64))

    def test_field_representations(self):
        r = np.array([0., .5, 1., 2., 10.])
        a = subject.kernel_field(3., r)
        b = subject.mode_field(3., r)
        np.testing.assert_allclose(a[0], b[0], rtol=1e-7, atol=1e-14)
        np.testing.assert_allclose(a[1], b[1], rtol=1e-7, atol=1e-14)
        self.assertLess(abs(a[1][0]), 1e-14)

    def test_dimension_derivative(self):
        r = np.array([.5, 2.])
        a = subject.kernel_field(3., r)
        step = 1e-4
        b, c = subject.kernel_field(3.+step, r), subject.kernel_field(3.-step, r)
        for index in (0, 1):
            np.testing.assert_allclose((b[index]-c[index])/(2*step), a[index+2], rtol=1e-6)

    def test_global_energy(self):
        self.assertLess(subject.global_energy()['relative_error'], 1e-7)

    def test_two_wedge_charts(self):
        actual = subject.global_wedge((3., subject.BALL, 96, 64, 128))['coefficient']
        self.assertGreater(actual, 0.)
        self.assertLess(abs(subject.plane_wedge(subject.BALL, 64)/actual-1), 1e-6)


if __name__ == '__main__':
    unittest.main()

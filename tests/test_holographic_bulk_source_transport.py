import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_source_transport as subject


class SourceTransportTests(unittest.TestCase):
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            subject.log_moment(3., .5)
        with self.assertRaises(ValueError):
            subject.angular_modes(1., maxell=-1)
        with self.assertRaises(ValueError):
            subject.direct_field(3., 1., .2, logarithm=True, plane_fixed=True)

    def test_moments_and_reflection(self):
        for ell in (0, 1, 2, 6):
            a = subject.log_moment(3., ell)
            self.assertLess(abs(a/subject.direct_moment(3., ell)-1), 1e-8)
            self.assertEqual(a, subject.log_moment(3., -ell))

    def test_full_angular_field(self):
        r, angle = np.array([1., 2.]), np.array([.2, .7])
        f, dr = subject.angular_modes(r)
        ell = np.arange(25)[:, None]
        direct = subject.direct_field(3., r, angle, logarithm=True)
        for actual, expected in ((np.sum(f*np.cos(ell*angle), axis=0), direct[0]),
                                 (np.sum(dr*np.cos(ell*angle), axis=0), direct[1]),
                                 (np.sum(-ell*f*np.sin(ell*angle), axis=0), direct[2])):
            np.testing.assert_allclose(actual, expected, rtol=1e-7, atol=1e-14)

    def test_finite_transport_field(self):
        step = 1e-4
        r, angle = np.array([1., 2.]), np.array([.2, .7])
        plus = subject.direct_field(3.+step, r, angle, plane_fixed=True)
        minus = subject.direct_field(3.-step, r, angle, plane_fixed=True)
        fixed_plus = subject.direct_field(3.+step, r, angle)
        fixed_minus = subject.direct_field(3.-step, r, angle)
        logarithm = subject.direct_field(3., r, angle, logarithm=True)
        for index in range(3):
            response = (plus[index]-minus[index]-fixed_plus[index]+fixed_minus[index])/(2*step)
            np.testing.assert_allclose(response, -logarithm[index], rtol=1e-6, atol=1e-12)


if __name__ == '__main__':
    unittest.main()

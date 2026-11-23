from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from direct_wave_horizon_series import series


class HorizonSeriesTest(unittest.TestCase):
    def test_original_radial_equation(self):
        for omega in (-.5, .5, .7):
            a, lam = .7, 4.
            rp = 1+np.sqrt(1-a*a)
            kh = omega-a/rp
            poly = series(a, omega, 2, lam, 12)
            for gap in (.001, .01, .1):
                r = rp+gap
                delta = gap*(2*np.sqrt(1-a*a)+gap)
                dp = 2*(r-1)
                d = r*r+a*a
                k = omega*d-2*a
                # Divide R, R', R'' by their common nonzero horizon factor.
                u = 2*dp/delta-1j*kh*d/delta
                up = 4/delta-2*dp*dp/delta**2-1j*kh*(2*r/delta-d*dp/delta**2)
                h, hp, hpp = poly(gap), poly.deriv()(gap), poly.deriv(2)(gap)
                terms = [delta*(hpp+2*u*hp+(up+u*u)*h),
                         -dp*(hp+u*h),
                         ((k*k+2j*dp*k)/delta-8j*omega*r-lam)*h]
                self.assertLess(abs(sum(terms))/sum(abs(t) for t in terms), 1e-9)

    def test_normalization_and_domain(self):
        self.assertEqual(series(.7, .5, 2, 4.)(0), 1)
        with self.assertRaises(ValueError):
            series(1., .5, 2, 4.)
        with self.assertRaises(ValueError):
            series(.7, .5, 2, 4., -1)


if __name__ == '__main__':
    unittest.main()

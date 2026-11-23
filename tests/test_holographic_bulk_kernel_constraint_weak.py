import sys
from pathlib import Path
import unittest

import numpy as np
import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_kernel_constraint_weak as weak


class WeakKernelTests(unittest.TestCase):
    def test_kernel_gradient(self):
        for z, x in ((.2, .1), (.7, 1.4), (1.2, 3.)):
            actual = weak.kernel_jet(z, x, .8, 1.2)
            with mp.workdps(50):
                zz, xx = mp.mpf(z), mp.mpf(x)
                def k(a, b):
                    w=1+((a-mp.mpf('.8'))**2+(b-mp.mpf('1.2'))**2)/(2*a*mp.mpf('.8'))
                    return (w*mp.log((w+1)/(w-1))/2-1)/(2*mp.pi)
                expected=[float(k(zz, xx)), float(mp.diff(lambda a:k(a,xx), zz)),
                          float(mp.diff(lambda b:k(zz,b), xx))]
            np.testing.assert_allclose(actual, expected, rtol=1e-12, atol=1e-15)

    def test_image_normal_derivative(self):
        k, kz, kx = weak.kernel_jet(.7, 0., .8, 1.2)
        reflected = weak.kernel_jet(.7, 0., .8, -1.2)
        self.assertEqual(k, reflected[0])
        self.assertEqual(kz, reflected[1])
        self.assertEqual(kx, -reflected[2])


if __name__ == '__main__':
    unittest.main()

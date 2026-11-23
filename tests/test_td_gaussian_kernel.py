import unittest
import numpy as np
from scripts.td_gaussian_kernel import rate_kernel, spectral_kernel, rate


class KernelTests(unittest.TestCase):
    def test_spectral(self):
        for x in (.01,.1,1.,10.):
            self.assertLess(abs(rate_kernel(x)-spectral_kernel(x))/rate_kernel(x),1e-8)

    def test_limits_scaling(self):
        self.assertEqual(rate_kernel(0),0)
        x=1e-4
        self.assertAlmostEqual(rate_kernel(x)/(x*x/(12*np.sqrt(np.pi))),1,places=8)
        self.assertAlmostEqual(rate(2.,1.,1.)/rate(1.,1.,1.),4)
        self.assertAlmostEqual(rate(1.,2.,2.)/rate(1.,1.,1.),.5)

    def test_invalid(self):
        for args in ((1,1,0),(-1,1,1),(1,-1,1),(1,1,np.nan)):
            with self.assertRaises(ValueError):
                rate(*args)

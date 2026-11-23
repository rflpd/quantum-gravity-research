import unittest
import numpy as np
from scripts.sparc_adaptive_stellar import adaptive_log_integral


class AdaptiveStellarTests(unittest.TestCase):
    def test_narrow_peak_with_tiny_normalization(self):
        result=adaptive_log_integral(lambda x:-700.-.5*((x-1.23)/.02)**2,-32.,32.)
        self.assertAlmostEqual(result['log_integral'],-700.+np.log(.02*np.sqrt(2*np.pi)),places=8)

    def test_two_separated_peaks(self):
        result=adaptive_log_integral(lambda x:np.logaddexp(-.5*((x-1.1)/.1)**2,
                                                          -.5*((x+2.2)/.2)**2),-24.,24.)
        self.assertAlmostEqual(result['log_integral'],np.log(.3*np.sqrt(2*np.pi)),places=8)

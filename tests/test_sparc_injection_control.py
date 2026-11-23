import unittest
import numpy as np
from scripts.sparc_injection_control import smooth_shape_injection
from scripts.sparc_predictive_statistic import shape_discrepancy


class InjectionTests(unittest.TestCase):
    def test_shape_amplitude_orthogonality_and_size(self):
        radius=np.array([.5,1.,2.,4.,7.,10.])
        noiseless=np.array([20.,40.,55.,60.,65.,70.])
        error=np.arange(5.,11.)
        injection=smooth_shape_injection(radius,noiseless,error)
        self.assertAlmostEqual(float(np.dot(injection/error,noiseless/error)),0.,places=11)
        self.assertAlmostEqual(float(np.mean((injection/error)**2)),4.,places=12)

    def test_amplitude_injection_known_shape_invariant(self):
        f=np.arange(1.,7.)
        data=f+np.array([.3,-.1,.5,-.3,.1,.7])
        self.assertAlmostEqual(float(shape_discrepancy(data,f,np.ones(6))),
                               float(shape_discrepancy(data+.2*f,f,np.ones(6))),places=12)

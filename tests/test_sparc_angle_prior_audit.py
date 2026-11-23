import unittest
import numpy as np
from scipy.integrate import quad
from scripts.sparc_angle_prior_audit import PhysicalAnglePrior, adaptive_log_density


class AnglePriorTests(unittest.TestCase):
    def test_adaptive_and_fixed_angle(self):
        meta = [20.,4.,60.,5.]
        prior = PhysicalAnglePrior(meta,256)
        for a in (.5,1.,1.5):
            adaptive = adaptive_log_density(a,meta)
            self.assertLess(abs(np.log(prior.density(a))-adaptive['log_density']),1e-7)

    def test_normalized_prior(self):
        prior = PhysicalAnglePrior([20.,4.,90.,1.],256)
        value,error = quad(lambda a:float(prior.density(a)),0,np.inf,epsabs=1e-8)
        self.assertAlmostEqual(value,1.,places=7)
        self.assertLess(error,1e-7)

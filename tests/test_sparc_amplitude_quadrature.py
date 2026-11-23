import unittest
import numpy as np
from scipy.integrate import quad
from scripts.sparc_amplitude_quadrature import AmplitudePrior, amplitude_statistics


class AmplitudeTests(unittest.TestCase):
    def test_prior_normalization_including_edge_on(self):
        for meta in ([20.,4.,54.,10.], [100.,10.,90.,1.]):
            prior = AmplitudePrior(meta,64)
            integral,error = quad(lambda a: float(prior.density(a)),0,np.inf,epsabs=1e-8)
            self.assertAlmostEqual(integral,1.,places=7)
            self.assertLess(error,1e-7)

    def test_exact_likelihood_reduction(self):
        shape = np.array([[20.,30.,40.]])
        observed,error = np.array([19.,33.,39.]),np.array([2.,3.,1.])
        center,precision,peak = amplitude_statistics(shape,observed,error)
        for amplitude in (.5,1.,2.):
            direct = -.5*np.sum(((observed-amplitude*shape)/error)**2+np.log(2*np.pi*error**2))
            reduced = peak-.5*precision*(amplitude-center)**2
            self.assertAlmostEqual(direct,float(reduced[0]),places=10)

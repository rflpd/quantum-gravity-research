import unittest
import numpy as np
from scipy.stats import norm
from scripts.sparc_importance_repair import mixture_draws, estimate, hessian


class StandardNormal:
    def ppf(self, u):
        return norm.ppf(u)

    def logpdf(self, z):
        return norm.logpdf(z).sum(axis=1)


class ImportanceTests(unittest.TestCase):
    def test_known_gaussian_integral(self):
        # N(y | z, sigma), z~N(0,1), integrates to N(y | 0,sqrt(1+sigma^2)).
        y, sigma = 3., .2
        variance = 1/(1+1/sigma**2)
        mean = y/(1+sigma**2)
        z, ratio = mixture_draws(StandardNormal(), np.array([mean]),
                                  np.array([[2*variance]]), 16, 9101)
        result = estimate(norm.logpdf(y, loc=z[:,0], scale=sigma), ratio,
                          np.ones(len(z),bool))
        expected = norm.logpdf(y, scale=np.sqrt(1+sigma**2))
        self.assertLess(abs(result['log_integral']-expected), .01)
        self.assertGreater(result['importance_ess'], 1000)

    def test_hessian(self):
        matrix = np.array([[3.,.4],[.4,2.]])
        np.testing.assert_allclose(hessian(lambda x: .5*x@matrix@x,np.array([1.,2.])),matrix,atol=1e-7)

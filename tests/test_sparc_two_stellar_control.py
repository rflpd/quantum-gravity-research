import unittest
import numpy as np
from scripts.sparc_two_stellar_control import log_cubature


class TwoStellarTests(unittest.TestCase):
    def test_correlated_gaussian(self):
        covariance=np.array([[.04,.018],[.018,.09]])
        precision=np.linalg.inv(covariance)
        mean=np.array([1.2,-.7])
        def target(z):
            x=z-mean
            return -700.-.5*np.einsum('ni,ij,nj->n',x,precision,x)
        result=log_cubature(target,limit=8.,rtol=1e-6)
        expected=-700.+np.log(2*np.pi)+.5*np.linalg.slogdet(covariance)[1]
        self.assertEqual(result['status'],'converged')
        self.assertLess(abs(result['log_integral']-expected),1e-5)

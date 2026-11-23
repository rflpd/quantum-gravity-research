import unittest
import numpy as np
from scripts.sparc_correlated_noise_control import correlation_matrix


class CorrelatedNoiseTests(unittest.TestCase):
    def test_identity_marginals_and_positive_definiteness(self):
        radius = np.array([.5,1,2,4,7,10])
        np.testing.assert_array_equal(correlation_matrix(radius,0),np.eye(6))
        for rho in (.5,.9):
            matrix = correlation_matrix(radius,rho)
            np.testing.assert_array_equal(np.diag(matrix),np.ones(6))
            factor = np.linalg.cholesky(matrix)
            np.testing.assert_allclose(factor@factor.T,matrix,atol=1e-15)
            self.assertAlmostEqual(matrix[0,1],rho/np.e)

    def test_invalid_inputs(self):
        for radius,rho in (([0,1],.5),([1,np.nan],.5),([1,2],1),([1,2],-.1)):
            with self.assertRaises(ValueError):
                correlation_matrix(radius,rho)

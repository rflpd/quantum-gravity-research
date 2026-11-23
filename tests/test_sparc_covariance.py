import json
from pathlib import Path
import unittest
import numpy as np
from scipy.stats import multivariate_normal
from scripts.sparc_covariance import GaussianCovariance
from scripts.sparc_correlated_noise_control import correlation_matrix
from scripts.sparc_amplitude_quadrature import integrate_order
from scripts.sparc_angle_prior_audit import PhysicalAnglePrior


class CovarianceTests(unittest.TestCase):
    def test_normalized_likelihood_matches_multivariate_normal(self):
        c = np.array([[4.,1.],[1.,9.]])
        f,y = np.array([2.,5.]),np.array([3.,8.])
        center,precision,peak,_ = GaussianCovariance(c).statistics(f,y)
        for amplitude in (-1.,0.,1.,2.):
            actual = peak-.5*precision*(amplitude-center)**2
            self.assertAlmostEqual(actual,multivariate_normal.logpdf(y,mean=amplitude*f,cov=c),places=12)

    def test_known_shape_chi_square_moments(self):
        rng = np.random.default_rng(9601)
        f = np.array([1.,2.,4.,3.,2.,1.])
        c = correlation_matrix(np.array([.5,1.,2.,4.,7.,10.]),.9)
        gaussian = GaussianCovariance(c)
        y = 1.3*f+rng.normal(size=(100000,6))@gaussian.factor.T
        discrepancy = gaussian.statistics(f,y)[3]
        self.assertLess(abs(discrepancy.mean()-5),.04)
        self.assertLess(abs(discrepancy.var()-10),.2)

    def test_diagonal_integral_matches_existing(self):
        path = Path(__file__).resolve().parents[1]/'data/derived/sparc-synthetic-validation-v1/results.json'
        case = json.loads(path.read_text())['cases'][0]
        data = np.array(case['data'])
        args = (data,case['metadata'],32,32,128)
        plain = integrate_order(*args,prior_factory=PhysicalAnglePrior,predictive=True)
        full = integrate_order(*args,prior_factory=PhysicalAnglePrior,predictive=True,
                               covariance=np.diag(data[:,2]**2))
        for key in ('log_integral','log_numerator','probability'):
            self.assertAlmostEqual(plain[key],full[key],places=11)

    def test_invalid_covariance_rejected(self):
        for c in (np.ones((2,3)),np.array([[1.,2.],[0.,1.]]),np.diag([1.,-1.]),np.ones((2,2))):
            with self.assertRaises((ValueError,np.linalg.LinAlgError)):
                GaussianCovariance(c)

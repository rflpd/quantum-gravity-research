import unittest
import numpy as np
from scripts.sparc_forward_model import predict_velocity
from scripts.sparc_nuisance_pilot import log_likelihood, summarize


class IntegrationTests(unittest.TestCase):
    def test_scalar_reference_likelihood(self):
        data = np.array([[1.,100.,2.,-10.,20.,10.,0.,0.],
                         [2.,110.,3.,5.,30.,20.,0.,0.]])
        pars = np.array([[1.,60.,.5,.7],[1.2,55.,.6,.8]])
        logl, valid = log_likelihood(data, pars, 60.)
        self.assertTrue(valid.all())
        for i,p in enumerate(pars):
            prediction = predict_velocity(data,p[0],p[1],60.,p[2],p[3])
            expected = -.5*np.sum(((data[:,1]-prediction)/data[:,2])**2+np.log(2*np.pi*data[:,2]**2))
            self.assertAlmostEqual(logl[i], expected, places=10)

    def test_constant_and_conditioned_domain(self):
        result = summarize(np.array([-3.,-3.,-np.inf]), np.array([True,True,False]))
        self.assertAlmostEqual(result['log_integral'], -3.)
        self.assertAlmostEqual(result['importance_ess'], 2.)
        self.assertEqual(result['valid_prior_fraction'], 2/3)

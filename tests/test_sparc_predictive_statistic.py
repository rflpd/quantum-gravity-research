import unittest
import numpy as np
from scripts.sparc_predictive_statistic import shape_discrepancy


class PredictiveStatisticTests(unittest.TestCase):
    def test_invariant_to_added_amplitude(self):
        shape = np.array([1.,2.,3.,4.])
        y = np.array([2.,5.,5.,9.])
        sigma = np.array([1.,2.,1.,3.])
        self.assertAlmostEqual(float(shape_discrepancy(y,shape,sigma)),
                               float(shape_discrepancy(y+7*shape,shape,sigma)),places=12)
        self.assertAlmostEqual(float(shape_discrepancy(2*shape,shape,sigma)),0.)

    def test_known_shape_simulated_chisquare(self):
        shape = np.arange(1.,7.)
        sigma = np.linspace(.8,1.2,6)
        y = 2*shape+np.random.default_rng(9401).normal(size=(100000,6))*sigma
        values = shape_discrepancy(y,shape,sigma)
        self.assertLess(abs(values.mean()-5),.03)
        self.assertLess(abs(values.var()-10),.15)

    def test_reject_insufficient_points(self):
        with self.assertRaises(ValueError):
            shape_discrepancy([1.],[1.],[1.])

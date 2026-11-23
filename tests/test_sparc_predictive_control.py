import unittest
import numpy as np
from scripts.sparc_predictive_control import weighted_tail


class PredictiveControlTests(unittest.TestCase):
    def test_weighted_average_and_log_scale(self):
        for offset in (0.,-1000.):
            result=weighted_tail(np.log([.25,.75])+offset,np.log([.2,.8]))
            self.assertAlmostEqual(result['probability'],.65,places=12)
            self.assertAlmostEqual(result['log_denominator'],offset,places=12)

    def test_constant_tail(self):
        result=weighted_tail(np.log([.1,.2,.7]),np.full(3,np.log(.4)))
        self.assertAlmostEqual(result['probability'],.4,places=12)

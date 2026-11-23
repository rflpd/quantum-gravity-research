import unittest
import numpy as np
from scripts.sparc_force_domain_bound import invalid_log_bound


class ForceDomainBoundTests(unittest.TestCase):
    def test_single_component_exact_bound(self):
        data=np.zeros((1,8)); data[0,3:6]=[-np.sqrt(.5),1.,0.]
        self.assertAlmostEqual(invalid_log_bound(data),np.log(.5),places=12)

    def test_independent_components_intersection_bound(self):
        data=np.zeros((1,8)); data[0,3:6]=[-1.,np.sqrt(2.),np.sqrt(1/.7)]
        self.assertAlmostEqual(invalid_log_bound(data),np.log(.25),places=12)

    def test_impossible_force(self):
        self.assertEqual(invalid_log_bound(np.zeros((1,8))),0.)

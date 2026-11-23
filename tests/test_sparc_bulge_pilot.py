import unittest
import numpy as np
from scripts.sparc_bulge_pilot import domain_mass, disk_survival


class BulgeDomainTests(unittest.TestCase):
    def test_disk_threshold_half_mass(self):
        data=np.zeros((1,8))
        data[0,3:6]=[-np.sqrt(.5),1.,0.]
        self.assertAlmostEqual(domain_mass(data)['mass'],.5,places=9)

    def test_zero_disk_bulge_threshold(self):
        data=np.zeros((1,8))
        data[0,3:6]=[-np.sqrt(.7),0.,1.]
        self.assertAlmostEqual(domain_mass(data)['mass'],.5,places=9)

    def test_impossible_zero_stellar_force(self):
        self.assertEqual(disk_survival(0.,np.array([-1.]),np.array([0.]),np.array([0.])),0.)

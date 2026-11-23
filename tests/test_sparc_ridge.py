import unittest
import numpy as np
from scripts.sparc_ddo154_ridge import combination,allowed_mass_interval,solve_logc,separation


class RidgeTests(unittest.TestCase):
    def test_identity_and_finite_step(self):
        target = combination(12.,.4)
        self.assertAlmostEqual(solve_logc(target,12.),.4,places=11)
        c = solve_logc(target,12.5)
        self.assertIsNotNone(c)
        self.assertAlmostEqual(combination(12.5,c),target,places=11)

    def test_boundary_stops_not_clipped(self):
        target = combination(12.,0.)
        self.assertAlmostEqual(allowed_mass_interval(target)[1],12.)
        self.assertIsNone(solve_logc(target,12.1))
        self.assertIsNone(solve_logc(target,14.1))

    def test_separation(self):
        self.assertAlmostEqual(separation(np.array([2.,3.]),np.diag([4.,9.])),2.)

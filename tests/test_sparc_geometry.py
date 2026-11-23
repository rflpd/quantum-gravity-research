import unittest
import numpy as np
from scripts.sparc_ddo154_geometry import core_functions,asymptotic_velocity_squared,probability_covariance


class GeometryTests(unittest.TestCase):
    def test_small_core_function(self):
        f,k = core_functions(1e-6)
        self.assertAlmostEqual(float(f/(1e-12/3)),1,places=10)
        self.assertAlmostEqual(float(k),2,places=10)

    def test_large_core_mass_scaling(self):
        r = np.array([1.,2.,3.])
        for model,ratio in (('iso_density',1.),('iso_literal',10**(1/3))):
            a = asymptotic_velocity_squared(r,12.,1.,model)
            b = asymptotic_velocity_squared(r,13.,1.,model)
            np.testing.assert_allclose(b/a,ratio,rtol=1e-12)

    def test_probability_covariance_constraint(self):
        p = np.array([.1,.2,.3,.4])
        c = probability_covariance(p,np.full(4,.1))
        np.testing.assert_allclose(c.sum(axis=0),0,atol=1e-16)
        self.assertGreater(np.linalg.eigvalsh(c).min(),-1e-16)
        np.testing.assert_allclose(probability_covariance(p,np.zeros(4)),0)

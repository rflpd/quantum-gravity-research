"""Checks of the regular origin and finite source-window estimate."""
import sys
from pathlib import Path
import unittest
import numpy as np
from scipy.special import erfc
from scipy.integrate import quad

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_join_dn_plane as plane


class PlaneLimits(unittest.TestCase):
    def test_origin_kernel(self):
        y,w=plane.dn.quadrature(-.6,.6,256)
        eta_mass=w@plane.dn.bump(y)
        value=plane.kernel(0.,np.array([0.]),plane.prepare(np.array([0.]),256))[0,0]
        self.assertAlmostEqual(value,-np.sqrt(np.pi)*eta_mass/8,places=12)
        near=plane.kernel(1e-7,np.array([-1e-7,1e-7]),plane.prepare(np.array([-1e-7,1e-7]),256))
        np.testing.assert_allclose(near,value,atol=1e-8)

    def test_squared_gaussian_tail(self):
        ell=.16
        for separation in (.1,.3,.8):
            a=separation/ell
            scaled=quad(lambda u:np.exp(a*a-u*u),a,np.inf,epsabs=1e-12)[0]
            expected=np.sqrt(np.pi)/2*erfc(a)*np.exp(a*a)
            self.assertAlmostEqual(scaled/expected,1.,places=10)

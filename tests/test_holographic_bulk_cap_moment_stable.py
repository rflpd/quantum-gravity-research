import sys
from pathlib import Path
import unittest
import numpy as np
from scipy.integrate import quad

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_heat_preparation import GAP,cap_filter,cap_leg
from holographic_bulk_cap_moment_stable import cap_leg_stable


class StableCapMomentTests(unittest.TestCase):
    def test_legacy_agreement_at_moderate_energy(self):
        b = np.array([-GAP,-.6,-1.])
        for energy in (.5,2.,20.):
            np.testing.assert_allclose(cap_leg_stable(b,.16,energy),cap_leg(b,.16,energy,96),rtol=2e-13,atol=1e-30)

    def test_high_energy_against_scaled_quadrature(self):
        energy,ell,b = 300.,.16,-GAP
        def integrand(y):
            return float(cap_filter(y))*np.exp(-(y-b)**2/(2*ell**2)+energy*(y+GAP/2))/(np.sqrt(2*np.pi)*ell)
        direct = (quad(integrand,-np.inf,-GAP,epsabs=1e-20,epsrel=1e-10)[0]+
                  quad(integrand,-GAP,-GAP/2,epsabs=1e-20,epsrel=1e-10)[0])*np.exp(-energy*GAP/2)
        measured = float(cap_leg_stable(b,ell,energy))
        self.assertTrue(np.isfinite(measured))
        self.assertGreater(measured,0.)
        self.assertLess(abs(measured/direct-1),1e-6)
        self.assertLessEqual(measured,np.exp(-energy*GAP/2))
        with np.errstate(over='ignore',invalid='ignore'):
            self.assertTrue(np.isnan(cap_leg(b,ell,energy,96)))


if __name__ == '__main__':
    unittest.main()

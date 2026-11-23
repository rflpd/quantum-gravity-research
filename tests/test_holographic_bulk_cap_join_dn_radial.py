import sys
from pathlib import Path
import unittest
import numpy as np
from scipy.integrate import quad

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_join_dn_radial as radial


class RadialRemovalTests(unittest.TestCase):
    def test_decay_endpoints_and_derivative(self):
        energy=np.array([.01,1.,100.])
        p,dp=radial.decay(energy,[0.,1.,10.])
        np.testing.assert_array_equal(p[:,0],np.ones(3))
        np.testing.assert_allclose(dp,-energy[:,None]*p)
        self.assertTrue(np.all(p[:,1:]<=p[:,:-1]))

    def test_tail_envelope_integral(self):
        for r in (.5,1.,3.,8.):
            # Integrate the scaled envelope to avoid tiny-tail absolute tolerances.
            value=quad(lambda z:(np.exp(-2)+.5+.5*z*z)*np.exp(r*r-z*z),
                       r,np.inf,epsabs=1e-12)[0]
            self.assertLessEqual(value,radial.tail_bound(r)*np.exp(r*r))

    def test_unknown_kind_restores_globals(self):
        before=radial.dn.Z,radial.dn.radial
        with self.assertRaises(ValueError):
            radial.calculate_case(('unknown',17.,radial.BASE))
        self.assertEqual((radial.dn.Z,radial.dn.radial),before)

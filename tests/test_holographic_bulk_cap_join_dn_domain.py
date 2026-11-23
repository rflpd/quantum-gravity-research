"""Numerical checks supporting, not replacing, the weighted-form proof."""
import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_join_dn as dn


class WeightedDomainTests(unittest.TestCase):
    def test_changed_box_basis_normalization(self):
        for length in (3.,4.,5.):
            x,w = dn.quadrature(-length,length,256)
            k = np.arange(1,41)*np.pi/(2*length)
            basis = np.sin(k[:,None]*(x+length))/np.sqrt(length)
            np.testing.assert_allclose((basis*w)@basis.T,np.eye(40),atol=1e-13)

    def test_radial_weighted_bounds(self):
        old = dn.Z
        try:
            for L,T,Z in ((3.,4.,2.),(4.,5.,3.)):
                dn.Z = Z
                emin = np.hypot(np.pi/(2*L),np.pi/(2*T))
                energies = emin*np.array([1.,2.,10.,100.])
                z,w = dn.quadrature(0.,Z,384)
                p,dp = dn.radial(energies,z)
                denominator = -np.expm1(-2*emin*Z)
                gradient = (z*z*(dp*dp+energies[:,None]**2*p*p))@w
                mass = (p*p)@w
                self.assertTrue(np.all(gradient <= 5/(4*energies*denominator**2)))
                self.assertTrue(np.all(mass <= 1/(2*energies*denominator**2)))
        finally:
            dn.Z = old

import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_join_dn_plane as plane


class PlaneKernelChecks(unittest.TestCase):
    def test_kernel_against_direct_complex_field(self):
        q=np.array([-2.3,-.2,.7,1.8])
        c=np.array([.3+.1j,-.2j,.15-.07j,-.11+.2j])
        k=.8
        matrix=plane.kernel(k,q,plane.prepare(q,192))
        predicted=np.vdot(c,matrix@c).real
        y,wy=plane.dn.quadrature(-.6,.6,256)
        z,wz=plane.dn.quadrature(0.,10.,256)
        p,dp=plane.decay(np.hypot(k,q),z)
        basis=np.exp(1j*q[:,None]*y)
        field=(p.T*c)@basis
        dz=(dp.T*c)@basis
        dy=(p.T*(1j*q*c))@basis
        g=z[:,None]**2*np.exp(-z[:,None]**2)
        pot=-.5*(1-z[:,None]**2)*np.exp(-z[:,None]**2)
        integrand=plane.dn.bump(y)*(g/2*(abs(dz)**2+abs(dy)**2-k*k*abs(field)**2)+pot*abs(field)**2)
        measured=wz@integrand@wy
        self.assertLess(abs(measured-predicted),1e-11)

    def test_momentum_symmetry_and_measure(self):
        q,w=plane.momentum_grid(64,8.)
        np.testing.assert_array_equal(q,-q[::-1])
        np.testing.assert_array_equal(w,w[::-1])
        self.assertAlmostEqual(float(np.sum(w)),16.,places=12)
        self.assertAlmostEqual(float(w@np.exp(-q*q)/(2*np.pi)),1/(2*np.sqrt(np.pi)),places=12)

    def test_reflected_source_covariance(self):
        q=np.array([-1.,0.,1.])
        covariance=plane.source_covariance(q,16,128)
        np.testing.assert_allclose(covariance,covariance.T,atol=1e-14)
        np.testing.assert_allclose(covariance,covariance[::-1,::-1],atol=1e-14)
        self.assertGreaterEqual(float(np.linalg.eigvalsh(covariance).min()),-1e-14)

import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_join_dn import radial,form_matrix,quadrature,bump,T,Z


class JoinDNTests(unittest.TestCase):
    def test_radial_solution(self):
        energy = np.array([.7,2.,100.])
        values,_ = radial(energy,np.array([0.,Z]))
        np.testing.assert_allclose(values[:,0],1.,rtol=1e-14)
        np.testing.assert_array_equal(values[:,1],0.)
        z = np.array([.2,.7])
        h = 1e-5
        p,_ = radial(energy[:2],z)
        _,plus = radial(energy[:2],z+h)
        _,minus = radial(energy[:2],z-h)
        np.testing.assert_allclose((plus-minus)/(2*h),energy[:2,None]**2*p,rtol=1e-8)

    def test_form_against_direct_field_quadrature(self):
        kx,my = .8,5
        coefficients = np.array([.3,-.2,.1,.25,-.12])
        matrix = form_matrix(kx,my,96)
        predicted = coefficients@matrix@coefficients
        y,wy = quadrature(-.6,.6,256)
        z,wz = quadrature(0.,Z,128)
        ky = np.arange(1,my+1)*np.pi/(2*T)
        p,dp = radial(np.hypot(kx,ky),z)
        basis = np.sin(ky[:,None]*(y+T))/np.sqrt(T)
        derivative = ky[:,None]*np.cos(ky[:,None]*(y+T))/np.sqrt(T)
        field = (p.T*coefficients)@basis
        dz = (dp.T*coefficients)@basis
        dy = (p.T*coefficients)@derivative
        g = z[:,None]**2*np.exp(-z[:,None]**2)
        pot = -.5*(1-z[:,None]**2)*np.exp(-z[:,None]**2)
        integrand = bump(y)*(g/2*(dz*dz+dy*dy-kx*kx*field*field)+pot*field*field)
        measured = wz@integrand@wy
        self.assertLess(abs(measured/predicted-1),1e-8)


if __name__ == '__main__':
    unittest.main()

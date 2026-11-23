import sys
from pathlib import Path
import unittest
import numpy as np
from scipy.fft import fft, ifft

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_curved_source_assembly as curved


class CurvedAssemblyTests(unittest.TestCase):
    def test_gradient_covariance_operator(self):
        n = 31
        y = np.arange(n)*2*np.pi/n
        q = np.fft.fftfreq(n,d=1/n)
        f = np.cos(y)+.3*np.sin(2*y)
        sigma = 1+.2*np.cos(3*y)
        frequency = fft(f)
        df = ifft(1j*q*frequency).real
        R = np.pi*np.hypot(.7,q)/(1+.04*np.hypot(.7,q))**3
        J = .1/(1+.04*q*q)
        diagonal = np.mean(2*curved.covariance_quadratic(f[None,:],df[None,:],frequency[None,:],sigma,q,R,J))
        sh = fft(sigma)/n
        matrix = np.empty((n,n),complex)
        for a in range(n):
            for b in range(n):
                matrix[a,b]=(R[a]+R[b]+(q[a]-q[b])*(q[a]*J[a]-q[b]*J[b]))*sh[(a-b)%n]
        fh = frequency/n
        direct = np.vdot(fh,matrix@fh).real
        self.assertAlmostEqual(diagonal,direct,places=10)

    def test_uniform_heat_direction(self):
        dy,y,q,sw,phases,sigma = curved.base.setup(3,65,10.)
        U0,U1 = curved.heat_parts(q,phases,np.ones_like(y),dy,20)
        time=.16**2/2
        expected0=ifft(2*time*q*q*phases*np.exp(-time*q*q),axis=1).real/dy
        expected1=ifft(time*phases*np.exp(-time*q*q),axis=1).real/dy
        np.testing.assert_allclose(U0,expected0,atol=1e-12)
        np.testing.assert_allclose(U1,expected1,atol=1e-12)

import sys
import unittest
from pathlib import Path

import numpy as np
from scipy.fft import fftfreq

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_position import wall_slope


class CapPositionTests(unittest.TestCase):
    def test_constraint_inversion(self):
        N,dx = 16,.25
        X,Y = np.meshgrid(np.arange(N)*dx,np.arange(N)*dx)
        kx,ky = np.meshgrid(2*np.pi*fftfreq(N,dx),2*np.pi*fftfreq(N,dx))
        a = np.cos(2*np.pi*X/(N*dx))
        tx,ty = np.sin(2*np.pi*X/(N*dx)),np.sin(2*np.pi*Y/(N*dx))
        _,residual,trace = wall_slope(a,tx,ty,kx,ky,np.zeros((2,2)),dx)
        self.assertLess(residual,1e-12)

    def test_periodic_reflection(self):
        N = 16
        x = -2+4*np.arange(N)/N
        f = np.sin(np.pi*x/2)
        np.testing.assert_allclose(f[(-np.arange(N))%N],-f,atol=1e-14)

    def test_odd_coordinate_reflection(self):
        N = 17
        x = .25*(np.arange(N)-N//2)
        np.testing.assert_allclose(x[(N-1-np.arange(N))%N],-x)


if __name__ == '__main__':
    unittest.main()

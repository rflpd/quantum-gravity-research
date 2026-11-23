import sys
from pathlib import Path
import unittest
import numpy as np
from numpy.polynomial.legendre import leggauss

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_metric import source_grid
from holographic_bulk_cap_log_continuous import planar_density


class ContinuousLogTests(unittest.TestCase):
    def test_frozen_source_measure(self):
        n = 24
        u,wu = leggauss(n)
        v,wv = leggauss(2*n)
        zc = np.exp(-(u+1)[:,None]-.5+1j*np.pi*(v+1)[None,:])
        jacobian = (2*np.abs(zc)/np.abs(1+zc)**2)**2
        x,y,weight = source_grid(n,2*n)
        reconstructed = planar_density(x,y).reshape(n,2*n)*jacobian*wu[:,None]*np.pi*wv[None,:]
        np.testing.assert_allclose(reconstructed.ravel(),weight,rtol=2e-11,atol=1e-18)

    def test_outside_support(self):
        np.testing.assert_array_equal(planar_density(np.array([0.,0.,0.]),np.array([1.,-1.,0.])),0.)


if __name__ == '__main__':
    unittest.main()

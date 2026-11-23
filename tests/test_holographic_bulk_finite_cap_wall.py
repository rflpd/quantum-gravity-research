import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_finite_cap_wall import kernel,unsmeared_density
from holographic_bulk_prepared_energy import density
from holographic_bulk_heat_preparation import GAP


class FiniteCapWallTests(unittest.TestCase):
    def test_kernel_derivatives(self):
        k,z,a,h = np.array([.2,1.,8.]),.08,np.array([.3,.6]),1e-5
        _,dz,da = kernel(k,z,a)
        dz_fd = (kernel(k,z+h,a)[0]-kernel(k,z-h,a)[0])/(2*h)
        da_fd = (kernel(k,z,a+h)[0]-kernel(k,z,a-h)[0])/(2*h)
        np.testing.assert_allclose(dz,dz_fd,rtol=1e-7,atol=1e-8)
        np.testing.assert_allclose(da,da_fd,rtol=1e-7,atol=1e-8)

    def test_fourier_normalization(self):
        for a in (.3,.6,1.2):
            for z in (.02,.08):
                self.assertLess(abs(unsmeared_density(z,a)/density(z,a)-1),1e-7)

    def test_uniform_sign_bound(self):
        a0,z = GAP/2,.02
        lower = 1.5/z**2-18/(z*z+a0*a0)
        self.assertGreater(lower,0)
        self.assertLess(z,a0/np.sqrt(11))


if __name__ == '__main__':
    unittest.main()

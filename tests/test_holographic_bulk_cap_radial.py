import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_radial import Mode,weight
from holographic_bulk_heat_outer import source_fourier


class CapRadialTests(unittest.TestCase):
    def test_zero_heat_source(self):
        self.assertLess(abs(weight((1.,.7),(.3,.6),0.)-source_fourier((1.,.7),64,128)),1e-13)

    def test_constraints(self):
        m = Mode(1.2,(.3,.6),.2+.1j,.08)
        _,zz,zi = m.stress(.08)
        self.assertLess(abs(np.trace(m.Pi)+16*np.pi*.08*zz),1e-11)
        np.testing.assert_allclose(1j*1.2*np.array([-m.Pi[1,1],m.Pi[0,1]]),16*np.pi*zi,rtol=1e-12)

    def test_radial_shear(self):
        m = Mode(1.2,(.3,.6),.2,.08)
        self.assertGreater(abs(m.C0[0,1]),1e-4)
        np.testing.assert_allclose(m.value(.6),m.direct(.6),rtol=1e-10,atol=1e-10)


if __name__ == '__main__':
    unittest.main()

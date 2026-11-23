import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_boundary import source_density,scaled_zero


class CapBoundaryTests(unittest.TestCase):
    def test_inverse_source_jacobian(self):
        for s,phi in ((.3,.1),(1.,2.),(1.7,5.)):
            c = np.exp(-s-.5+1j*phi)
            w = 1j*(c-1)/(c+1)
            omega = 2*abs(c)/abs(1+c)**2
            j = np.exp(-s-1/s-1/(2-s))
            self.assertAlmostEqual(float(source_density(w.real,w.imag))*omega**2,
                                   omega**3*j/(2*np.pi),places=14)

    def test_reflection_and_gap(self):
        self.assertEqual(source_density(.1,.5),source_density(.1,-.5))
        self.assertEqual(source_density(.1,0.),0.)

    def test_source_boundary_limit(self):
        target = -np.sqrt(2)*source_density(0.,-.5)/4
        self.assertLess(abs(scaled_zero((0.,-.5),.0025)/target-1),.01)


if __name__ == '__main__':
    unittest.main()

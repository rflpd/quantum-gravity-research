import sys
import unittest
from pathlib import Path

import numpy as np
import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_sourced_weak as weak


class SourcedWeakTests(unittest.TestCase):
    def test_radial_green_kernel_identity(self):
        Q,b,e = sp.symbols('Q b e',positive=True)
        q=Q+b
        raw=1/q**2-b*e/(Q*q)
        scalar=e/q+1/q**2
        self.assertEqual(sp.simplify(scalar-raw-e/Q),0)

    def test_stable_kernel_against_direct(self):
        radius,p,beta,cutoff=2.1,1.,3.,.02
        c,h,w=weak.angles(96)
        Q=np.sqrt(radius**2+p*p/4+radius*p*c)+np.sqrt(radius**2+p*p/4-radius*p*c)
        n=-2*(radius**2*h-p*p/4)
        q=Q+beta
        expected={'heat':n/q**2,
            'radial':n*np.exp(-q*cutoff)*(1/q**2-beta*cutoff/(Q*q)),
            'endpoint':n*np.exp(-q*cutoff)/Q}
        for kind,value in expected.items():
            self.assertAlmostEqual(weak.angular_kernel(radius,p,beta,cutoff,kind),float(value@w),delta=1e-13)

    def test_zero_momentum(self):
        for kind in ('heat','radial','endpoint'):
            self.assertEqual(weak.pairing(.01,0.,3.,kind),0.)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            weak.pairing(0.,1.,3.,'heat')
        with self.assertRaises(ValueError):
            weak.pairing(.01,1.,3.,'unknown')


if __name__=='__main__':
    unittest.main()

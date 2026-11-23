import sys
import unittest
from pathlib import Path

import numpy as np
import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_sourced_trace as trace


class SourcedTraceTests(unittest.TestCase):
    def test_kinetic_endpoint_identity(self):
        Q,b,e,r=sp.symbols('Q b e r',positive=True)
        q=Q+b
        raw=2*r*(1/q**2-b*e/(Q*q))
        scalar=2*r*(e/q+1/q**2)
        self.assertEqual(sp.simplify(scalar-raw-2*r*e/Q),0)

    def test_angular_endpoint_against_direct(self):
        u,p,b,w,e=2.1,1.,3.,.04,.02
        c,_,weights=trace.angles(96)
        r=np.sqrt(u*u+p*p/4+u*p*c)
        s=np.sqrt(u*u+p*p/4-u*p*c)
        direct=2*r*s/(r+s)*np.exp(-(r+s+b)*e)-u*np.exp(-(2*u+b)*e)
        actual=trace.angular_difference(u,p,b,w,e,'endpoint')
        self.assertAlmostEqual(actual,float(direct@weights),delta=1e-13)

    def test_uv_trace_moment(self):
        u,e,p=sp.symbols('u e p',positive=True)
        result=e/(2*sp.pi)*sp.integrate(sp.exp(-2*e*u)*(-p*p/16-e*u*p*p/8),(u,0,sp.oo))
        self.assertEqual(sp.simplify(result+p*p/(32*sp.pi)),0)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            trace.pairing(.01,1.,3.,0.,'heat')
        with self.assertRaises(ValueError):
            trace.pairing(.01,1.,3.,.04,'unknown')

    def test_zero_momentum_difference(self):
        for kind in ('heat','radial','endpoint','scalar_endpoint'):
            self.assertEqual(trace.pairing(.01,0.,3.,.04,kind),0.)


if __name__=='__main__':
    unittest.main()

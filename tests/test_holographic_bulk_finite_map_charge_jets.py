"""Supplement: direct Lorentzian continuation, independent of symbolic jets."""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_finite_map_charge as charge


def direct_time_data(t,z,x):
    bx,eta,w=charge.prepared.source_grid(32,64)
    dx=x-bx
    f,ft,dt,dtx=0j,0j,0j,0j
    nodes,weights=np.polynomial.legendre.leggauss(32)
    for sign in [-1,1]:
        e=1j*t-sign*eta
        den=z*z+dx*dx+e*e
        f+=np.dot(w,z**3/den**3)
        ft+=np.dot(w,-6j*z**3*e/den**4)
        for u,weight in zip(z*(nodes+1)/2,z*weights/2):
            d=u*u+dx*dx+e*e
            measure=weight*(z*z-u*u)
            dt+=measure*np.dot(w,-6j*u*u*e/d**4)
            dtx+=measure*np.dot(w,48j*u*u*dx*e/d**5)
    return np.array([f,-charge.C*(dt+2*z*z*ft)/4,charge.C*dtx/(2*z*z)]).real


class LorentzianJetTests(unittest.TestCase):
    def test_surviving_time_jets(self):
        y=.7; R=charge.prepared.BALL
        z,x=R/np.cosh(y),R*np.tanh(y)
        d=charge.fields(y,32,64)
        F,_,_,_=charge.scalar_data(z,x,32,64,24)
        base=direct_time_data(0.,z,x)
        h=5e-5
        plus,minus=direct_time_data(h,z,x),direct_time_data(-h,z,x)
        self.assertLess(abs((plus[0]-2*base[0]+minus[0])/h**2-F[(2,0,0)]),1e-7)
        self.assertLess(abs((plus[1]-minus[1])/(2*h)-d['dv'][0,0]),1e-8)
        self.assertLess(abs((plus[2]-minus[2])/(2*h)-d['dhc'][0,0,2]),1e-8)


if __name__=='__main__': unittest.main()

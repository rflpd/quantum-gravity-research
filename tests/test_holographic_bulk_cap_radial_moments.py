import sys
from pathlib import Path
import unittest
import math
import numpy as np
from mpmath import mp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_radial_moments as moments


class RadialMomentTests(unittest.TestCase):
    def test_samples_and_switch(self):
        for n in (2,4):
            for s in (0.,31.999999,32.,32.000001,2048.,4096.):
                self.assertLess(abs(float(moments.moment(s,n))/moments.reference(s,n)-1),1e-10)

    def test_exact_arithmetic_remainder(self):
        with mp.workdps(80):
            for n in (2,4):
                for ss in (32,128):
                    s=mp.mpf(ss)
                    partial=sum((-1)**j*mp.factorial(n+2*j)/(mp.factorial(j)*s**(n+2*j+1)) for j in range(9))
                    actual=mp.quad(lambda u:u**n*mp.exp(-u-(u/s)**2),[0,1,10,mp.inf])/s**(n+1)
                    bound=mp.factorial(n+18)/(mp.factorial(9)*s**(n+19))
                    self.assertLess(abs(partial-actual),bound)

    def test_kernel_mixed_energy_blocks(self):
        q=np.array([-1024.,-20.,0.,.2,3.,1024.])
        prepared=moments.plane.prepare(q,192)
        k=.7
        A=prepared[0]
        energy=np.hypot(k,q)
        total=energy[:,None]+energy[None,:]
        difference=q[:,None]-q[None,:]
        expected=A*(moments.moment(total,4)-(2+k*k+difference*difference/4)*moments.moment(total,2))
        np.testing.assert_allclose(moments.moment_kernel(k,q,prepared),expected,rtol=1e-11,atol=1e-14)

    def test_old_quadrature_negative_control(self):
        z,w=moments.plane.dn.quadrature(0.,10.,192)
        old=float(w@(z*z*np.exp(-z*z-2048*z)))
        self.assertGreater(abs(old/moments.reference(2048.,2)-1),.01)

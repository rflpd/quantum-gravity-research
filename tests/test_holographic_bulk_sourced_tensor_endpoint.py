"""Tensor endpoint synthesis; distinguish DN from canonical bulk stress."""
import unittest
import sys
from pathlib import Path

import mpmath as mp
import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_normal_finite as finite


class TensorEndpointTests(unittest.TestCase):
    def test_tensor_coefficient_from_polarizations(self):
        p,t,l=sp.symbols('p t l')
        # E=(tr E/2) I+E_TF; l=P_i P_j E_ij.
        combined=-t*p**2/(64*sp.pi)+3*(l-t*p**2/2)/(64*sp.pi)
        self.assertEqual(sp.simplify(combined-(6*l-5*p*p*t)/(128*sp.pi)),0)

    def test_uniform_endpoint_laurent_coefficients(self):
        e,w=sp.symbols('e w',positive=True)
        t1,t2,t3=sp.symbols('t1 t2 t3')
        trace=t1*e+t2*e**2/2+t3*e**3/6
        net=trace/(16*sp.pi*e**3)
        scalar=trace/(16*sp.pi*e**2*(w+e))
        scalar_finite=sp.limit(scalar-t1/(16*sp.pi*w*e),e,0)
        gravity_finite=sp.limit(net-scalar-t1/(16*sp.pi*e**2)
            -(t2/(32*sp.pi)-t1/(16*sp.pi*w))/e,e,0)
        self.assertEqual(sp.simplify(scalar_finite-t2/(32*sp.pi*w)+t1/(16*sp.pi*w**2)),0)
        self.assertEqual(sp.simplify(gravity_finite-t3/(96*sp.pi)
            +t2/(32*sp.pi*w)-t1/(16*sp.pi*w**2)),0)

    def test_uniform_scalar_endpoint_matches_saved_warp(self):
        a1,a2,w=sp.symbols('a1 a2 w',nonzero=True)
        tensor=2*a2/(32*sp.pi*w)-2*a1/(16*sp.pi*w**2)
        saved=a2/(16*sp.pi*w)-a1/(8*sp.pi*w**2)
        self.assertEqual(sp.simplify(tensor-saved),0)

    def test_uniform_raw_action_finite_part(self):
        with mp.workdps(60):
            eps,wall,beta=mp.mpf('1e-10'),mp.mpf('.04'),mp.mpf(3)
            for n in (1,2,3,4):
                with self.subTest(n=n):
                    a1,a2,a3=[finite.derivative(j,n,beta) for j in (1,2,3)]
                    def kernel(s):
                        ap=(n*s**(n-1)-beta*s**n)*mp.exp(-beta*s)
                        return ap*(1/s**3-1/((wall+s)*s**2))/(8*mp.pi)
                    raw=mp.quad(kernel,[eps,mp.mpf('1e-5'),wall,1,mp.inf])
                    c2=finite.coefficient(2,n,beta,wall)
                    ren=raw-a1/(16*mp.pi*eps**2)-(a2-a1/wall)/(8*mp.pi*eps)
                    ren-=c2*mp.log(1/eps)/(2*mp.pi)
                    kg=a3/(48*mp.pi)-a2/(16*mp.pi*wall)+a1/(8*mp.pi*wall**2)
                    predicted=finite.canonical_finite(n,beta,wall)-kg
                    self.assertLess(abs(ren-predicted),mp.mpf('2e-7'))
                    if n==4:
                        self.assertEqual(kg,0)
                        self.assertGreater(abs(ren),mp.mpf('1e-5'))


if __name__=='__main__':
    unittest.main()

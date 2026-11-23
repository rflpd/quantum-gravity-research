from fractions import Fraction as Q
import math
from pathlib import Path
import sys
import unittest

import mpmath as mp
from scipy.integrate import quad

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_scalar_remainder as model


class ScalarRemainderTests(unittest.TestCase):
    def test_reviewed_constants_and_precision(self):
        actual=model.constants()
        expected=dict(C_X=506.699177593224,C_D=422.122779269441,
                      C_4log=161.306657317300,C_4=688.293942609927,
                      C_5log=42.514285714286)
        refined=model.constants(dps=90)
        for key,value in expected.items():
            self.assertAlmostEqual(float(actual[key])/value,1,places=12)
            self.assertAlmostEqual(float(actual[key]/refined[key]),1,places=14)

    def test_independent_projection_quadrature(self):
        for A in (Q(1,64),Q(1,256),Q(1,4096)):
            C={k:float(v) for k,v in model.constants(A).items()}
            def integrand(x):
                z=float(A)*(1-x*x)
                if z==0: return 0.
                return (C['C_X']*z**3.25+C['C_D']*z**3.5
                        +(C['C_4']-C['C_4log']*math.log(z))*z**4
                        -C['C_5log']*z**5*math.log(z))/2
            value=quad(integrand,0,1,epsabs=1e-24,epsrel=1e-11)[0]
            actual=model.projected(A)
            self.assertAlmostEqual(value/float(actual['scalar_remainder_bound']),1,places=10)
            exact_stress=Q(32,105)*A**4/(1-A)
            self.assertAlmostEqual(float(actual['stress_tail_bound'])/float(exact_stress),1,places=14)

    def test_gamma_moment_majorants(self):
        with mp.workdps(35):
            a=mp.mpf('.25')
            for n in range(5):
                value=mp.quad(lambda y:abs(a+1j*y)**n*abs(mp.gamma(a+1j*y))**2/mp.pi,[0,1,5,mp.inf])
                self.assertLessEqual(value,model.moment(a,n)*(1+mp.mpf('1e-30')))

    def test_validation_and_decay(self):
        for A in (Q(0),Q(1,8),.01):
            with self.assertRaises(ValueError): model.projected(A)
        with self.assertRaises(ValueError): model.projected(Q(1,16),dps=10)
        with self.assertRaises(ValueError): model.pointwise(Q(1,32),Q(1,64))
        values=[model.projected(Q(1,2**n))['total_remainder_bound']/float(Q(1,2**n)**3)
                for n in (8,12,16)]
        self.assertGreater(values[0],values[1])
        self.assertGreater(values[1],values[2])


if __name__=='__main__':
    unittest.main()

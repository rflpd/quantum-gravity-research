import copy
from fractions import Fraction as Q
import json
import math
from pathlib import Path
import sys
import unittest

import mpmath as mp
import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_scalar_finite as model


class ScalarFiniteTests(unittest.TestCase):
    def test_direct_gauss_derivative(self):
        D=sp.Rational(3,2)
        square_sum=sp.gamma(2*D+2)/(D**2*sp.gamma(D+2)**2)
        self.assertEqual(sp.simplify(405*sp.pi*square_sum/512-sp.Rational(111,40)),-sp.Rational(3,8))
        w=Q(1)
        for m in range(12):
            if m: w*=Q((2*m-3)**2,4*m*(m+1))
            lhs=sp.Rational(w.numerator,w.denominator)/(D-m)**2
            rhs=sp.rf(-D,m)**2/(D**2*sp.factorial(m)*sp.factorial(m+1))
            self.assertEqual(lhs,rhs)

    def test_constant_bounds(self):
        pi,log2=model.constants()
        with mp.workdps(100):
            for bounds,value in ((pi,mp.pi),(log2,mp.log(2))):
                actual=[mp.mpf(v.numerator)/v.denominator for v in bounds]
                self.assertLess(actual[0],value)
                self.assertLess(value,actual[1])

    def test_positive_series_certificate(self):
        a=model.certificate()
        b=model.certificate(64,256)
        self.assertGreater(Q(b['B']['lower']),Q(a['B']['lower']))
        self.assertLess(Q(b['B']['upper']),Q(a['B']['upper']))
        for report in (a,b):
            self.assertGreater(Q(report['gap']['lower']),21)
            self.assertLess(Q(report['gap']['upper']),25)
            self.assertGreater(Q(report['a1']['lower']),-16)
            self.assertLess(Q(report['a1']['upper']),-13)
        diagnostic=model.integral_diagnostic()
        self.assertLess(float(Q(b['B']['lower'])),diagnostic['B'])
        self.assertGreater(float(Q(b['B']['upper'])),diagnostic['B'])

    def test_outward_decimal_conversion(self):
        for value in (Q(1,3),Q(-1,3),Q(-7,2),Q(2),Q(1,100000)):
            for places in (0,2,10):
                low=Q(model.decimal_outward(value,places))
                high=Q(model.decimal_outward(value,places,True))
                self.assertLessEqual(low,value)
                self.assertGreaterEqual(high,value)
                self.assertLess(high-low,Q(2,10**places))

    def test_validation(self):
        for pair in ((1,4),(4,0),(2.5,4)):
            with self.assertRaises(ValueError): model.positive_sum(*pair)
        with self.assertRaises(ValueError): model.constants(0)
        with self.assertRaises(ValueError): model.atan_bounds(1,4)
        with self.assertRaises(ValueError): model.decimal_outward(Q(1),-1)
        with self.assertRaises(ValueError): model.integral_diagnostic(1)

    def test_exact_replay_and_negative_control(self):
        result=model.build()
        model.verify(json.loads(model.OUT.read_text()),result)
        wrong=copy.deepcopy(result)
        low=Q(wrong['certificate']['gap']['lower'])
        wrong['certificate']['gap']['lower']=str(low+Q(1,10**80))
        with self.assertRaises(AssertionError): model.verify(wrong,result)
        for key in ('closed_form_for_remaining_integral_proved','floating_diagnostics_certified',
                    'finite_G_remainder_controlled','publication_error_established','novelty_established'):
            self.assertFalse(result[key])


if __name__=='__main__':
    unittest.main()

import copy
from fractions import Fraction as Q
import json
import math
from pathlib import Path
import sys
import unittest

import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_entropy_finite as model


class EntropyFiniteTests(unittest.TestCase):
    def test_projection_and_width_coefficient(self):
        p=sp.symbols('p',positive=True)
        J=sp.sqrt(sp.pi)*sp.gamma(p+1)/(4*sp.gamma(p+sp.Rational(3,2)))
        self.assertEqual(sp.simplify(J.subs(p,3)),sp.Rational(8,35))
        d=sp.digamma(4)-sp.digamma(sp.Rational(9,2))
        self.assertEqual(sp.simplify(d-2*sp.log(2)), -sp.Rational(319,210))
        a1,K=sp.symbols('a1 K')
        constant=sp.Rational(1,840)+sp.Rational(1,280)*(a1+2*K*(d-2*sp.log(2)))
        self.assertEqual(sp.simplify(constant-(sp.Rational(1,840)+a1/280-319*K/29400)),0)
        self.assertEqual(sp.simplify(constant.subs(K,-sp.Rational(9,2))-a1/280),sp.Rational(2941,58800))
        self.assertEqual(sp.simplify(constant.subs({a1:-36,K:-9})), -sp.Rational(437,14700))

    def test_exact_coefficient_interval_and_entropy_sign(self):
        data=model.coefficients()
        low,high=(Q(data['theta6_constant'][key]) for key in ('lower','upper'))
        self.assertLess(low,high)
        self.assertGreater(low,Q(-3,1000))
        self.assertLess(high,Q(-29,10000))
        self.assertEqual(Q(data['entropy_theta6_constant']['lower']),-high)
        self.assertEqual(Q(data['entropy_theta6_constant']['upper']),-low)
        self.assertGreater(Q(data['difference_from_formal']['lower']),Q(26,1000))
        self.assertLess(Q(data['entropy_contact_invariant_gap']['upper']),0)

    def test_contact_invariant_projection(self):
        a,K=sp.symbols('a K')
        ell=-K/70
        f=-sp.Rational(1,840)-a/280+319*K/29400
        invariant=f+sp.Rational(1,840)-(sp.Rational(103,210)-2*sp.log(2))*ell
        target=-(a-(5-8*sp.log(2))*K)/280
        self.assertEqual(sp.simplify(invariant-target),0)

    def test_amplitude_arithmetic(self):
        value=model.amplitude_prediction(8)
        A=Q(value['A'])
        self.assertEqual(A,Q(1,256))
        self.assertEqual(Q(value['omitted_stress_tail_bound']),Q(32,105)*A**4/(1-A))
        a=model.scalar.integral_diagnostic()['a1']
        d=2*math.log(2)-319/210
        direct=2/5*float(A)**2+float(A)**3*((8/35)*(a-9*math.log(float(A))-9*d)+12/35)
        self.assertLess(float(Q(value['Qsmall']['lower'])),direct)
        self.assertGreater(float(Q(value['Qsmall']['upper'])),direct)

    def test_positive_stress_tail_coefficients(self):
        for n in range(100):
            coefficient=Q(6*(n+1),(n+2)*(n+3))
            self.assertLessEqual(coefficient,1)
            self.assertGreater(coefficient,0)
        p=sp.Rational(4)
        J4=sp.sqrt(sp.pi)*sp.gamma(p+1)/(4*sp.gamma(p+sp.Rational(3,2)))
        self.assertEqual(sp.simplify(sp.Rational(3,2)*J4),sp.Rational(32,105))

    def test_validation(self):
        for n in (0,3,4.5):
            with self.assertRaises(ValueError): model.amplitude_prediction(n)

    def test_replay_and_negative_control(self):
        result=model.build()
        model.verify(json.loads(model.OUT.read_text()),result)
        wrong=copy.deepcopy(result)
        lower=Q(wrong['coefficients']['theta6_constant']['lower'])
        wrong['coefficients']['theta6_constant']['lower']=str(lower+Q(1,10**80))
        with self.assertRaises(AssertionError): model.verify(wrong,result)
        wrong=copy.deepcopy(result)
        wrong['rows'][-1]['remainder_components']['fifth_log']*=1.01
        with self.assertRaises(AssertionError): model.verify(wrong,result)
        self.assertFalse(result['independent_gravitational_derivation'])
        self.assertFalse(result['floating_entropy_values_certified'])
        self.assertFalse(result['physical_higher_G_remainder_bounded'])


if __name__=='__main__':
    unittest.main()

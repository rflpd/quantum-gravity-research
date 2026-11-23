import copy
import json
import math
from pathlib import Path
import sys
import unittest

import mpmath as mp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_moving_interaction as model


class MovingInteractionTests(unittest.TestCase):
    def test_static_limit(self):
        for z in (.03,.15,.4):
            a=model.exchange(z,z,**model.mellin.REFINED)['total']
            b=model.mellin.full_exchange(z,**model.mellin.REFINED)['total']
            self.assertLess(abs(a-b),2e-14)
        a=.08
        actual=model.coefficient(a,a,nodes=32,**model.mellin.REFINED)
        expected=model.mellin.entropy_coefficient(a,nodes=32,**model.mellin.REFINED)
        self.assertLess(abs(actual-expected),2e-14)

    def test_off_diagonal_symmetry(self):
        p,m=.03,.1
        a=model.exchange(p,m,**model.mellin.REFINED)['total']
        b=model.exchange(m,p,**model.mellin.REFINED)['total']
        c=(p*m/((1-p)*(1-m)))**1.5*model.exchange(1-p,1-m,**model.mellin.REFINED)['total']
        self.assertLess(abs(a-b),1e-15)
        self.assertLess(abs(a-c),1e-10)

    def test_spatial_bound_majorizes_each_pairing(self):
        with mp.workdps(40):
            for ap,am in ((mp.mpf('.03'),mp.mpf('.2')),(mp.mpf('.2'),mp.mpf('.03'))):
                for a,b in ((mp.mpf('.1'),mp.mpf('.4')),(mp.mpf('.4'),mp.mpf('.1'))):
                    def integrand(x):
                        U=ap*am*(1-x*x)**2
                        V=(1-ap*(1-x*x))*(1-am*(1-x*x))
                        return (U**(a+b)*V**(-b)+U**(mp.mpf('1.5')-b)*V**(a+b-mp.mpf('1.5'))
                                +U**(mp.mpf('1.5')-a)*V**(-b))/2
                    value=mp.quad(integrand,[0,1])
                    self.assertLess(value,model.spatial_bound(ap,am,a,b))
                    self.assertAlmostEqual(float(model.spatial_bound(ap,ap,a,b)
                                                 /model.budget.spatial_bound(ap,a,b)),1,places=13)

    def test_static_bound_reduction_and_precision(self):
        for plus,minus in ((.08,.08),(.04,.15)):
            a=model.bounds(plus,minus)
            b=model.bounds(plus,minus,dps=90)
            for k in ('pole_bound','mesh_bound','frequency_tail_bound','covered_error_bound'):
                self.assertLess(abs(a[k]/b[k]-1),1e-13)
                if plus==minus:
                    self.assertLess(abs(a[k]/model.budget.bounds(plus)[k]-1),1e-12)

    def test_validation(self):
        for p,m in ((0,.1),(.1,1),(math.nan,.1)):
            with self.assertRaises(ValueError): model.exchange(p,m)
        with self.assertRaises(ValueError): model.coefficient(.1,.1,nodes=1)
        with self.assertRaises(ValueError): model.bounds(.1,0)
        with self.assertRaises(TypeError): model.exchange(.1,.2,D=2)
        with self.assertRaises(TypeError): model.exchange(.1,.2,H=1.1)

    def test_report_replay_and_bound_negative_control(self):
        result=model.build()
        model.verify_report(json.loads(model.OUT.read_text()),result)
        self.assertTrue(result['full_three_pairing_moving_correlator_evaluated'])
        for key in ('slope_total_error_bounded','floating_roundoff_bounded','finite_G_remainder_bounded','novelty_established'):
            self.assertFalse(result[key])
        wrong=copy.deepcopy(result)
        wrong['rows'][-1]['mesh_bound']*=2
        with self.assertRaises(AssertionError): model.verify_report(wrong,result)


if __name__=='__main__':
    unittest.main()

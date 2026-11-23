import copy
import json
import math
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

from scipy.special import digamma

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_moving_fourpoint as model


class MovingFourpointTests(unittest.TestCase):
    def test_modular_positions_detect_invisible_cross_ratio_error(self):
        pp=model.mapped_pair(1.2,.08)
        pm=model.mapped_pair(.2,.08,reverse=True)
        u=.4
        plus=model.modular_positions(pp,u)
        correct=model.modular_positions(pm,u,inverse=True)
        wrong=model.modular_positions(pm,u)
        self.assertLess(model.verify_modular_positions(plus,correct,u),1e-12)
        with self.assertRaises(AssertionError): model.verify_modular_positions(plus,wrong,u)
        self.assertLess(abs(model.cross_ratio(pm,u,True)-model.cross_ratio(pm,u,False)),1e-14)

    def test_static_gate_is_enforced(self):
        original=model.static.project
        with patch.object(model.static,'project',side_effect=lambda *a,**k:(2*original(*a,**k)[0],0.)):
            with self.assertRaisesRegex(AssertionError,'Static regression failed'): model.build()

    def test_raw_coordinate_map(self):
        for q in (-2., -.3, 0., .8, 3.):
            pair = model.mapped_pair(q, .08)
            expected_angle = math.atan(.16/(q*q+1-.08**2))
            self.assertAlmostEqual(math.atan2(pair[0].imag, pair[0].real), expected_angle, places=13)
            for u in (-2., -.4, 0., 1.):
                expected = math.sin(expected_angle)**2/math.cosh(math.pi*u)**2
                for reverse in (False, True):
                    actual = model.cross_ratio(pair[::-1] if reverse else pair, u, inverse=reverse)
                    self.assertLess(abs(actual/expected-1), 1e-12)

    def test_free_appell_and_static_limit(self):
        for plus,minus in ((.05,.3),(.4,.1),(.2,.2)):
            for D in (1.2,1.5,2.5):
                direct = model.project(plus,minus,lambda p,m:model.free_connected(p,m,D))[0]
                self.assertLess(abs(direct/model.free_appell(plus,minus,D)-1), 1e-11)
        for a in (.04,.2,.4):
            self.assertLess(abs(model.project(a,a,model.free_connected)[0]
                                /model.static.project(a,model.static.free_connected)[0]-1), 1e-12)

    def test_log_projection_and_diagonal(self):
        for plus,minus in ((.03,.08),(.2,.1),(.15,.15)):
            direct = model.project(plus,minus,lambda p,m:-4.5*(p*m)**1.5*math.log(p*m))[0]
            self.assertLess(abs(direct/model.scalar_log(plus,minus)-1), 1e-10)
        a=.15
        self.assertLess(abs(model.scalar_log(a,a)/(-9*model.static.projected_power(a,3,True))-1),1e-12)

    def test_stress_and_frozen_log_slope(self):
        t,c=.5,.7
        errors=[]
        for r in (.04,.02,.01):
            angles=model.angles(t,c,r)
            actual=model.project(*angles,model.stress_connected)[0]
            expected=model.prediction(t,c,r)['stress_R4']
            errors.append(abs(actual/expected-1))
        self.assertTrue(all(3.9<a/b<4.1 for a,b in zip(errors,errors[1:])))
        values=[]
        for r in (.04,.02):
            p,m=model.angles(t,c,r)
            W=(math.sin(p)*math.sin(m))**2
            values.append((math.log(W),model.scalar_log(p,m)/W**1.5))
        slope=(values[0][1]-values[1][1])/(values[0][0]-values[1][0])
        self.assertAlmostEqual(slope,-36/35,places=12)

    def test_validation(self):
        for args in ((0,.5,1),(0,-.1,1),(math.nan,.1,1)):
            with self.assertRaises(ValueError): model.mapped_pair(*args)
        with self.assertRaises(ValueError): model.project(.1,math.pi/2,model.free_connected)
        with self.assertRaises(ValueError): model.free_appell(.1,.2,1)
        with self.assertRaises(ValueError): model.free_connected(1,.1)
        with self.assertRaises(ArithmeticError): model.project(.1,.2,lambda p,m:math.nan)
        self.assertEqual(model.scalar_log(0,.1),0)

    def test_report_replay_and_negative_controls(self):
        result=model.build()
        model.verify_report(json.loads(model.OUT.read_text()),result)
        self.assertFalse(result['full_moving_interaction_evaluated'])
        self.assertFalse(result['finite_G_remainder_bounded'])
        self.assertFalse(result['novelty_established'])
        wrong=copy.deepcopy(result)
        wrong['rows'][-1]['Q0']*=2
        with self.assertRaises(AssertionError): model.verify_report(wrong,result)
        wrong=copy.deepcopy(result)
        wrong['coordinate_checks'][0]['relative_error']=.01
        with self.assertRaises(AssertionError): model.verify_report(wrong,result)


if __name__=='__main__':
    unittest.main()

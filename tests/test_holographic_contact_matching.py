import copy
import json
import math
from pathlib import Path
import sys
import unittest
import mpmath as mp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_contact_matching as model


class ContactMatchingTests(unittest.TestCase):
    def test_gamma_overflow_does_not_silently_zero_the_contact(self):
        with mp.workdps(60):
            expected=float(-mp.gamma(119)/(8*mp.pi*mp.gamma(60)**4))
        self.assertNotEqual(expected,0)
        self.assertLess(abs(model.mellin_constant(60,1)/expected-1),1e-12)
        with self.assertRaises(ArithmeticError): model.mellin_constant(1000,1)
        self.assertEqual(model.mellin_constant(1000,0),0)

    def test_radial_and_mellin_normalization(self):
        for D in (1.2,1.5,2.5):
            expected=1/(8*math.pi*(2*D-1))
            radial=model.radial_shift(D,1)[0]
            mellin=-model.mellin_constant(D,1)*model.barnes_moment(D)
            self.assertLess(abs(radial/expected-1),1e-12)
            self.assertLess(abs(mellin/expected-1),1e-12)
            self.assertGreater(abs(3*mellin/expected-1),1)

    def test_identical_factor_and_one_body_cancellation(self):
        for coupling in (1.,-72*math.pi):
            expected=coupling/(16*math.pi)
            for linear,constant in ((0,0),(.2,-.4),(-.3,.6)):
                value=model.oscillator_shift(1.5,coupling,linear,constant)
                self.assertAlmostEqual(value,expected,places=13)

    def test_exact_discriminator(self):
        result=model.exact_diagnostic()
        row=result['D_3_2']
        self.assertEqual(result['match_identity'],'0')
        self.assertEqual(row['lambda_match'],'-72*pi')
        self.assertEqual(row['delta_K'],'-9/2')
        self.assertEqual(row['entropy_log_change'],'9/140')
        self.assertEqual(row['moving_slope_change'],'-36/35')
        self.assertEqual(row['remove_all_regular_K'],'-45/4')
        self.assertNotEqual(row['remove_all_regular_K'],row['K_formal'])

    def test_contact_crossing_and_stress_order(self):
        for zp,zm in ((.03,.1),(.2,.4)):
            value=model.contact(zp,zm)
            weight=(zp*zm/((1-zp)*(1-zm)))**1.5
            self.assertLess(abs(weight*model.contact(1-zp,1-zm)/value-1),1e-9)
        ratios=[abs(model.contact(z,z)/z**2) for z in (.01,.003,.001)]
        self.assertTrue(ratios[0]>ratios[1]>ratios[2])
        self.assertLess(ratios[-1],.001)

    def test_validation(self):
        for D in (1,math.inf,math.nan):
            with self.assertRaises(ValueError): model.radial_shift(D,1)
        with self.assertRaises(ValueError): model.contact(.1,0)
        with self.assertRaises(ValueError): model.contact_kernel(contour=.8)
        with self.assertRaises(ValueError): model.oscillator_shift(1.5,1,size=4)

    def test_report_scope_and_replay(self):
        result=model.build()
        model.verify_report(json.loads(model.OUT.read_text()),result)
        self.assertTrue(result['inferred_coupling_is_a_fit_to_one_datum'])
        for key in ('baseline_action_changed','full_VMFT_completion_identified',
                    'stable_UV_completion_established','new_physics_established'):
            self.assertFalse(result[key])
        wrong=copy.deepcopy(result)
        wrong['rows'][0]['mellin_projection']*=3
        with self.assertRaises(AssertionError): model.verify_report(wrong,result)


if __name__=='__main__':
    unittest.main()

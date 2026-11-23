import copy
import json
import math
from pathlib import Path
import sys
import unittest

import mpmath as mp
import numpy as np
import sympy as sp

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_stress_completion as model


class StressCompletionTests(unittest.TestCase):
    def test_exact_scalar_limits(self):
        z=sp.symbols('z',positive=True)
        a=9*(-(1+z)/(1-z)**4+2*z-1)
        b=9*(-2/(1-z)**3-(2*z-1)*sp.log(1-z)-2)
        self.assertEqual(sp.limit(a,z,0),-18)
        self.assertEqual(sp.limit(b,z,0),-36)
        self.assertEqual(sp.limit((a+18)*sp.log(z),z,0),0)

    def test_block_identity_and_diagonal(self):
        with mp.workdps(60):
            for value in ('.1','.3','.7'):
                z=mp.mpf(value)
                k=lambda w: w*w*mp.hyp2f1(2,2,4,w)
                elementary=6*((1-2/z)*mp.log(1-z)-2)
                self.assertLess(abs(k(z)-elementary),mp.mpf('1e-55'))
                independent=mp.mpf('1.5')*(k(z)+(z/(1-z))**3*k(1-z)
                                +z**3*mp.re(k(1/(1-z))))
                self.assertAlmostEqual(model.block_sum_diagonal(float(z)),float(independent),places=10)

    def test_monodromy_algebra(self):
        z,b,d=sp.symbols('z b d',nonzero=True)
        u=sp.symbols('U',positive=True)
        actual=4*sp.pi*sp.I*d*d*((1-2/z)-(1-2/b)-u**d*((2*z-1)-(2*b-1)))
        target=8*sp.pi*sp.I*d*d*(z-b)*(1/u-u**d)
        self.assertEqual(sp.simplify((actual-target).subs(u,z*b)),0)
        expected=18*math.pi*(5*math.sqrt(5)/8-4/5)
        self.assertAlmostEqual(model.predicted_monodromy(1+.5j),expected,places=12)
        self.assertGreater(expected,0)

    def test_continued_loop_and_reset_negative_control(self):
        for sign in (1,-1):
            row=model.loop(orientation=sign)
            model.check_loop(row)
            self.assertGreater(sign*row['change'],0)
        wrong=model.loop(reset_branches=True)
        self.assertEqual(wrong['change'],0)
        with self.assertRaises(AssertionError): model.check_loop(wrong)

    def test_validation(self):
        for z in (0,1,-.1,float('nan')):
            with self.assertRaises(ValueError): model.block_sum_diagonal(z)
        for kwargs in ({'radius':1},{'points':32},{'orientation':0}):
            with self.assertRaises(ValueError): model.loop(**kwargs)
        with self.assertRaises(ValueError): model.euclidean_block_sum(np.array([1]),[0,0,0])

    def test_report_and_scope(self):
        new=model.build()
        model.verify(json.loads(model.OUT.read_text()),new)
        wrong=copy.deepcopy(new)
        wrong['completion_delta_a1']['lower']='0'
        with self.assertRaises(AssertionError): model.verify(wrong,new)
        for key in ('block_sum_single_valued','block_sum_identified_with_entire_VMFT',
                    'completion_unique_from_monodromy','completion_is_independent_derivation_of_full_exchange',
                    'publication_error_established','novelty_established'):
            self.assertFalse(new[key])


if __name__=='__main__':
    unittest.main()

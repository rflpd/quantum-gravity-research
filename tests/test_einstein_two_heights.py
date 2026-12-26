"""Controls for the integer rounding, joint covariance and variation budget."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import sys
import unittest
from flint import arb as R, ctx

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_two_heights as joint


class Joint(unittest.TestCase):
    def setUp(self):
        self.saved = ctx.prec
        ctx.dps = 65

    def tearDown(self):
        ctx.prec = self.saved

    def test_prefix_area(self):
        data = [(Q(j*j,5),Q(100)+Q((j*41)%101,101)) for j in range(1,400)]
        count = mass = moment = 0
        for (t,m),(n,d,a) in zip(data,joint.rounded(data),strict=True):
            self.assertEqual(a,t*(count-mass)-moment)
            self.assertLessEqual(abs(a),Q(2*isqrt(5*t.numerator//t.denominator),5))
            self.assertLess(abs(d),1)
            self.assertLess(abs(n-m),2)
            count += n
            mass += m
            moment += (n-m)*t
            self.assertEqual(d,count-mass)
            self.assertGreater(n-1,0)

    def test_wrong_order(self):
        with self.assertRaises(ValueError):
            list(joint.rounded([(2,10),(1,11)]))

    def test_template_and_missing_prefix(self):
        delta = joint.obstruction()
        self.assertGreater(delta,R('.025'))
        for start in (1,23,10000):
            self.assertLess(abs(joint.template(10**8,start)-delta),R('1e-10'))
        self.assertLess(abs(joint.template(32)),R('.001'))

    def test_lattice(self):
        fine = joint.lattice(16)
        self.assertTrue(joint.lattice(16,3).contains(fine))
        self.assertLess(abs(fine),R('0.00004'))

    def test_constants(self):
        loss,atom,perstep,slope = joint.floor_constants()
        self.assertLess(loss,R('.028'))
        self.assertGreater(atom,R('2e-27'))
        self.assertGreater(perstep,R('.89'))
        self.assertGreater(slope,R('3.6e-15'))

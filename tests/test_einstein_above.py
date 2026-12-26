import json
from pathlib import Path
import sys
import unittest
from flint import arb as R, arb_poly as Poly, ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from einstein_above import COEFFICIENTS, filter_cap, finite
from einstein_occupation_moving import ROOT, validate, comparison, parse
from einstein_occupation_controls import angular


class Above(unittest.TestCase):
    def setUp(self):
        self.old=ctx.prec
        ctx.dps=92

    def tearDown(self):
        ctx.prec=self.old

    def test_filter(self):
        h=R(1)/16
        rate=R(123)/100
        c,cap=filter_cap(h,rate,COEFFICIENTS)
        for d in [R(0),R(1)/12,R(1),R(2),R(3)]:
            x=(-R.pi()*h*d).exp()
            v=Poly(c)(x)*(-R.pi()*rate*d).exp()
            if d==1:
                self.assertTrue(0<v<cap)
            elif d==0 or d==3:
                self.assertTrue(v<0)
            else:
                self.assertTrue(v.contains(0))

    def test_other_angle(self):
        p=2*R.pi()
        d=R('9.25')
        for der in (False,True):
            a=comparison(R(1)/4,R(3)/4,d,-1,2,der)*(-p*R(21)/4).exp()
            self.assertTrue(a.overlaps(angular(d,1,2,der)[0]))

    def test_missing(self):
        cut=R(32001)/1000
        data=json.loads((ROOT/'occupation-joint.json').read_text())
        for points in data.values():
            self.assertFalse(any(j in (13,14) and 10*(t+525)<32001 for t,j in points))
        pts,r=parse(json.loads((ROOT/'occupation-moving.json').read_text()),171)
        box=R(0,r.upper())
        self.assertEqual(validate(pts,box),2478753459531899444461670)
        self.assertTrue(all(d+box>=cut for d,j,n in pts if j in (13,14)))
        with self.assertRaises(AssertionError):
            validate(pts+[(R('9.01'),0,1)],box)
        with self.assertRaises(AssertionError):
            validate(pts+[(R('9.5'),2,2)],box)

    def test_spin_join(self):
        self.assertTrue((R(8)*168/21).sqrt()==8)
        for lo,hi in finite(R(23)/100,11,14):
            self.assertTrue(lo>5000 and hi<5*10**9)

    def test_limit_by_positive_series(self):
        from math import factorial
        from einstein_threshold_ratio import cumulative,limits
        a=R(21)/4
        for d in [R(1)/12,R(1)/6,R(2)]:
            u=(d/2).sqrt()
            x,y=(2*R.pi()*u)**2*(2*a),(2*R.pi()*u)**2*(2*a-4)
            scale=2*(R(2)/a).sqrt()*u
            partial=scale*sum((x**k-y**k)/factorial(2*k+1) for k in range(1,23))
            # Drop the negative series in the tail and majorize the first by a geometric sum.
            remainder=scale*x**23/factorial(47)/(1-x/(48*49))
            self.assertTrue(0<cumulative(d)-partial<remainder)
        self.assertTrue(R('6.47615')<limits()[3]<R('6.47616'))

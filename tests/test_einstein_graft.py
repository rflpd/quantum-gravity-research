"""Short E82–83 regressions. The full proof also needs einstein_graft.py."""
import json
from pathlib import Path
import sys
import unittest

from flint import arb as R, arb_poly as P, ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_graft as joint


class JointTests(unittest.TestCase):
    def setUp(self):
        self.saved=ctx.prec
        ctx.dps=110

    def tearDown(self):
        ctx.prec=self.saved

    def test_dimension_and_gap(self):
        nodes,active,locked=json.loads((joint.ROOT/'graft-nodes.json').read_text())
        self.assertEqual(len(nodes)+1-len(set(locked)),135)
        self.assertEqual(len(nodes)-len(set(active)),135)
        self.assertEqual(nodes[:2],[[88,0],[88,1]])
        self.assertTrue(all(96<=i<32*127 and 0<=32*j<=i for i,j in nodes[2:]))
        self.assertTrue({40,53}.isdisjoint(active))
        self.assertTrue({0,1}.issubset(locked))

    def test_tail_temperatures(self):
        a,b=R(1)/16,R(3)/8
        with self.assertRaises(ArithmeticError):
            joint.tail(a,b+1)
        with self.assertRaises(ArithmeticError):
            joint.tail(a+R(1)/16,b)
        for l,r,x in joint.tests()+[(R(1)/5,R(9)/5,0)]:
            d=l*r+x*x
            for u,v in [(l,r),(r/d,l/d)]:
                self.assertTrue(joint.tail(u,v).overlaps(joint.tail(v,u)))
        self.assertLess(joint.budget(a,b).log(),310)

    def test_sign_pairing_counterexample(self):
        # Equal counts of both signs at different t do not justify swapping.
        p=R.pi()
        n=((510+768*p).exp()/2).floor()
        self.assertLess(n*((-768*p).exp()+(-1472*p).exp()),R(510).exp())
        self.assertGreater(n*(-128*p-2048*p/16).exp(),joint.tail(R(7)/16,R(1)/8))

    def test_radial(self):
        self.assertGreater(joint.radial(0,P([0]*800+[1])),0)
        with self.assertRaises(ArithmeticError):
            joint.radial(5000,P([1]))
        f=P([1,-2,3])
        for t in (1024,1025,2000):
            ratio=(510-2*R.pi()*(joint.SHIFT+R(5)*t/8)).exp()
            self.assertLess(abs(f(R(t)))*R(t)**4*ratio,joint.radial(4,f))

    def test_packets(self):
        self.assertLess(joint.packet_norm().log(),477)

"""Regression checks for direct responses and the open interval proof."""
from pathlib import Path
import sys
import unittest
from flint import arb as R, ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from einstein_cell_control import packet, packets, solve, challenge
from einstein_cell_cost import direct, tables, bound
from einstein_occupation import occupation
from einstein_band import functional, interpolate, nodes


class Occupation(unittest.TestCase):
    def setUp(self):
        self.prec=ctx.prec
        ctx.dps=230

    def tearDown(self):
        ctx.prec=self.prec

    def test_branch_boundary(self):
        for j in range(3):
            lo=483+100*j
            outside=packet(j*161)
            last=packet(lo+99)
            self.assertEqual(last[2],19)
            self.assertEqual(outside[2],-1)
            self.assertTrue(last[-1].overlaps(outside[-2]))
            for i in range(19):
                left=packet(lo+5*i+4)
                right=packet(lo+5*i+5)
                self.assertEqual((left[2],right[2]),(i,i+1))
                self.assertTrue(left[-1].overlaps(right[-2]))
                self.assertLess(left[-2],right[-1])

    def test_direct_mass(self):
        table=tables()
        for i in range(20):
            a,b=3+R(i)/20,3+R(i+1)/20
            for j in range(3):
                width=((b+(b*b-j*j).sqrt())/(a+(a*a-j*j).sqrt())).log()
                factor=1 if j==0 else 2
                self.assertTrue((factor*width*direct(table,i,j)).contains(1))

    def test_packets(self):
        self.assertEqual(len(packets()),57)
        w=solve()
        self.assertGreater(sum(w)*10**26,R('2.30429e25'))
        signs=challenge(w)
        self.assertLess(signs[0],0)
        self.assertLess(signs[2],0)

    def test_overlap_bound(self):
        self.assertGreater(bound(tables(),3,'fixed'),R('2.304e25'))

    def test_shared_roots(self):
        other=[R(x) for x in nodes(20)]
        f,v=functional(20)
        h,w=interpolate(other,other)
        self.assertTrue(v.overlaps(w))
        self.assertTrue(all(f[i].overlaps(h[i]) for i in range(f.degree()+1)))

    def test_vacuum_sign_and_edge(self):
        self.assertIsNone(occupation('3','4.2'))
        self.assertGreater(occupation('3','4.3'),R('2.55e20'))
        self.assertGreater(occupation('3.76','4.74',60,True),R('1.42e23'))
        self.assertIsNone(occupation('3.80','4.70',60,True))

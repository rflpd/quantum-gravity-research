"""E78–81. Fast regressions independent of the two 700-digit high solves."""
import json
from pathlib import Path
import sys
import unittest

from flint import arb as R, arb_mat as M, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_two as two
import einstein_two_cap as cap


class SpinTwo(unittest.TestCase):
    def setUp(self):
        self.saved = ctx.prec
        ctx.dps = 110

    def tearDown(self):
        ctx.prec = self.saved

    def test_closed_band_control(self):
        from einstein_strip import integers
        groups = integers(json.loads((two.ROOT/'strip-88.json').read_text()))
        self.assertTrue(all(t-R('1e-220') > 3 for t,j,_ in groups if j==2))
        pts, ids = json.loads((two.ROOT/'two-nodes.json').read_text())
        self.assertEqual(len(pts)+1-len(two.LOCKED), 133)
        self.assertTrue(all(i>=96 for i,j in pts if j==2))
        self.assertEqual(len(set(ids)), 7)
        self.assertTrue({40,53}.isdisjoint(ids))
        self.assertTrue({0,1}.issubset(two.LOCKED))

    def test_envelope(self):
        # Check the unprojected Taylor column at both endpoints and inside.
        rows = two.low(25)+two.low(25)[:27]
        identity = M([[int(i==j) for j in range(140)] for i in range(140)])
        ids = json.loads((two.ROOT/'two-nodes.json').read_text())[1]
        out = two.envelope(rows, identity, ids)
        for t in (R(11)/4,R(23)/8,R(3)):
            col = two.column(rows,t,2)+[two.equation(t,2,s) for s in two.tests()]
            col += [two.term(t,2,*two.pairs()[i],0) for i in ids]
            for x,y in zip(out[:-1],col,strict=True):
                self.assertTrue(x.overlaps(two.MASS*(-16*R.pi()).exp()*y))
                self.assertTrue(x.contains(0))
        self.assertTrue(out[-1].is_zero())

    def test_rounding(self):
        self.assertGreater(two.ranges([(R(3),2,R(1))],[R('.8')])[0],R('.1'))
        with self.assertRaises(ArithmeticError):
            two.ranges([(R(3),2,R(1))],[R('.95')])

    def test_cap(self):
        B,V=cap.base()
        f=cap.fixed(B,2)
        self.assertEqual(cap.upper(V,f),296472490411450259012)
        with self.assertRaises(ArithmeticError):
            cap.upper(-V,f)
        for t in (two.GAP,R(23)/8,R(3)):
            self.assertTrue(f(t).overlaps(cap.fixed(B,-2)(t)))
            self.assertGreater(f(t)*(-2*R.pi()*(t-two.GAP)).exp(),1)

    def test_added_derivatives(self):
        h=R('1e-24')
        p=2*R.pi()
        for s in two.tests()[7:]:
            approx=(( -p*h).exp()*two.equation(4+h,2,s)
                    -(p*h).exp()*two.equation(4-h,2,s))/(2*h)
            self.assertLess(abs(approx-two.derivative(R(4),2,s)),R('1e-34'))

"""Small E44/E45 controls. Run both full contraction checks separately."""
from pathlib import Path
import json
import sys
import unittest

from flint import arb as R, arb_poly as P, ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_first_check as check
import einstein_first_bound as bound
import einstein_first_search as search
from einstein_first_integer import derivative


class First(unittest.TestCase):
    def setUp(self):
        self.old = ctx.dps
        ctx.dps = 420

    def tearDown(self):
        ctx.dps = self.old

    def test_domain_and_extra_row(self):
        for j in (0,1):
            data = json.loads((check.ROOT/f'first-{j}.json').read_text())
            fixed,pts,r = check.domain(data)
            self.assertEqual(fixed[1],j)
            self.assertEqual(len(pts),157)
            self.assertLess(check.extra_harmonic(data),-10**8)
            data['points'][0][0]='8.25'
            with self.assertRaises(ValueError):
                check.domain(data)
        data = json.loads((check.ROOT/'first-1.json').read_text())
        data['fixed'][2]+=1
        with self.assertRaises(ValueError):
            check.domain(data)

    def test_recurrences(self):
        polys = check.polynomials()
        p = 2*R.pi()
        y = R(3).sqrt()
        for d,j in ((R(8),0),(R(1),1),(R(137)/12,4),(R(80),16)):
            for derive in (False,True):
                a = check.values(d,j,1,polys,derive)
                a[-2] *= y
                a[-1] *= 3
                b = (derivative if derive else search.column)(d,j)
                self.assertEqual(len(b),157)
                for v,w in zip(a,b,strict=True):
                    self.assertTrue(v.overlaps(w*(-p*d).exp()))

    def test_weight_and_grid_failure(self):
        shift = (R(21)/4).sqrt()-(R(21)/4).sqrt()
        self.assertTrue((-2*R.pi()*shift*shift).exp().contains(1))
        # Point samples at both ends pass. A narrow interior dip must fail.
        x = P([-R(57)/8,1])
        f = x*x-R(1)/10000
        lo,hi = R(85)/12,R(86)/12
        self.assertTrue(f(lo)>0 and f(hi)>0)
        with self.assertRaises(ArithmeticError):
            bound.cover(f,lo,hi)
        self.assertGreater(bound.cover(x*x+R(1)/10000,lo,hi),0)

    def test_whole_domain(self):
        B = bound.blocks()
        V,counts,_ = bound.verify(B,64)
        self.assertGreater(V,0)
        self.assertGreater(counts[1],counts[0])
        self.assertLess(bound.row(B,1)(R(11)/4),0)
        self.assertGreater(bound.row(B,1)(R(47)/16),0)
        self.assertGreater(bound.row(B,2)(R(11)/4),0)
        self.assertGreater(bound.row(B,3)(R(3)),0)
        B[0] = -B[0]
        with self.assertRaisesRegex(ArithmeticError,'tail'):
            bound.verify(B)


if __name__=='__main__':
    unittest.main()

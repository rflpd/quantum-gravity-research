"""E51. Replay all orders with scripts/einstein_path.py separately."""
from fractions import Fraction
import json
from pathlib import Path
import sys
import unittest
from flint import arb as R, ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_hierarchy as h
import einstein_jet as cert
import einstein_path as path


class Hierarchy(unittest.TestCase):
    def setUp(self):
        self.prec = ctx.prec
        ctx.dps = 220

    def tearDown(self):
        ctx.prec = self.prec

    def test_bounds_and_domain(self):
        for n in (1,2,22,23,199):
            self.assertLess(max(h.budgets(n)),0.25)
        with self.assertRaises(ValueError):
            h.sizes(0)
        k,g,_,_ = h.sizes(3)
        for i,j in ((11*g//4-1,0),(3*g-1,3),(k*g+1,1)):
            with self.assertRaises(ValueError):
                h.column(3,i,j)
        for i,j in ((11*g//4,0),(3*g,3),(k*g,-k)):
            self.assertEqual(len(h.column(3,i,j)),6)

    def test_grid_rounding_and_diagonal(self):
        n = 7
        _,g,_,den = h.sizes(n)
        i = 3*g+1
        t = R(i)/g
        v = h.jets(t,3,n)
        for est,exact in zip(h.column(n,i,3),v,strict=True):
            self.assertLess(abs(exact*den-est),1)
        q = (-2*R.pi()*(t+R(21)/4)).exp()
        index = 0
        for f in cert.polynomials([(0,n)])[0]:
            d = f.degree()
            self.assertTrue(sum(v[index:index+d+1]).overlaps(q*f(t)))
            index += d+1
        self.assertEqual(index,len(v))

    def test_theta_and_escape(self):
        # Small Poisson-invariant lattice as a normalization check only.
        rows = [R(0)]*12
        for m in range(-8,9):
            for n in range(-8,9):
                col = h.jets(R(m*m+n*n)/2,m*n,5)
                rows = [x+y for x,y in zip(rows,col,strict=True)]
        self.assertLess(max(map(abs,rows)),R('1e-95'))
        # An atom can disappear in any fixed jet while a hotter trace grows.
        t = R(100)
        count = 2**600
        self.assertLess(count*max(map(abs,h.jets(t,0,5))),R('1e-85'))
        self.assertGreater(count*(-R.pi()*t).exp(),R('1e40'))

    def test_first_stages(self):
        for spin in (0,1):
            packet = json.loads((cert.ROOT/f'orbit-{spin}.json').read_text())
            a = path.branch(packet,1)
            self.assertEqual(a,path.parent(path.branch(packet,2),1))
            self.assertLess(path.score(a,1),1)
            self.assertGreater(path.score({},1),1)
            with self.assertRaises(ValueError):
                path.score({(3,0):Fraction(1,2)},1)

    def test_obstructions(self):
        cases = json.loads((cert.ROOT/'jet.json').read_text())
        self.assertEqual([(c['spin'],c['cut']) for c in cases],[(0,15),(1,15),(0,14)])
        for case in cases:
            _,v,c,m = cert.verify(case)
            self.assertGreater(v-c-m,R('1e-10'))
            self.assertEqual(Fraction(case['radius']),Fraction(1,2000 if case['cut']==15 else 10**8))
            self.assertGreater(v-c-m,cert.chiral_norm(case['coefficients'])*5/2**25)
        with self.assertRaises(ValueError):
            cert.blocks(['1']*77)


if __name__=='__main__':
    unittest.main()

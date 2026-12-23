from fractions import Fraction
from math import gcd
from pathlib import Path
import sys
import unittest

from flint import arb as R,acb as C,ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_spacing as spacing
import einstein_farey as farey
import einstein_tower as tower
import einstein_midpoint as midpoint


class RationalImages(unittest.TestCase):
    def setUp(self):
        ctx.dps = 85

    def test_localization(self):
        self.assertLess(spacing.check()['bound'],3000000)
        for n in (1,2,3,16,70):
            c = spacing.fejer_coeff(n)
            self.assertEqual(sum(c),n*n)
            self.assertLessEqual(sum(map(abs,c)),n*n*7**n)
            for y in (Fraction(0),Fraction(1,5),Fraction(2,3)):
                v = sum(b*y**k for k,b in enumerate(c))
                self.assertTrue(0<=v<=n*n and v*(1-y)<=1)

    def test_sparse(self):
        self.assertEqual(tower.window(2),(140,Fraction(462245,4)))
        self.assertEqual(tower.window(3),(211,Fraction(1051202,9)))
        bounds = tower.bounds()
        self.assertLess(bounds['moment_fraction'],R('1e-400'))
        self.assertLess(bounds['second_fraction'],R('1e-100'))
        for b in (2,3):
            v,n = tower.level(67200,b,1)
            self.assertEqual(2*v*67200,Fraction(21,4*b*b))
            self.assertGreater(n,10**2200)
        with self.assertRaises(ValueError):
            tower.level(67200,2,0)

    def test_farey(self):
        for K in (1,2,3,13,32):
            arcs = list(farey.arcs(K))
            self.assertEqual(sum(v-u for f,u,v in arcs),1)
            for i,(f,u,v) in enumerate(arcs):
                self.assertEqual(arcs[i-1][2],u+int(i==0))
                for x in (v-f,f-u):
                    self.assertTrue(Fraction(1,2*K)<=x*f.denominator<=Fraction(1,K+1))

    def test_second(self):
        bound = farey.bound()
        self.assertLess(bound['remainder'],R('1e-100'))
        self.assertGreater(bound['second'],R('.05'))
        self.assertGreater(farey.cross(67200,1,0)[0].real,0)
        self.assertGreater(farey.cross(67200,2,1)[0].real,R('.23'))
        self.assertLess(farey.cross(67201,2,1)[0].real,R('-.23'))
        a = farey.cross(67201,3,1)[0]
        b = farey.cross(67201,3,2)[0]
        self.assertTrue(a.conjugate().overlaps(b) and a.imag<0)

    def test_midpoint(self):
        self.assertLess(midpoint.bounds(),R('1e-1000'))
        for j,b,m in ((67200,2,0),(68891,3,0),(68891,2,5)):
            v,n = midpoint.sample(j,b,m)
            self.assertGreater(n,10**2200)
            self.assertEqual(v*2*j,Fraction(21*(2*m+1)**2,16*b*b))
            # Validate rounding without the adaptive precision schedule.
            with ctx.workdps(2550):
                raw = sum(midpoint.term(j,b,v,q)
                          for q in range(1,midpoint.geometry(j,b,m)[1]+1))
                self.assertTrue(abs(raw-n)<1)
        with self.assertRaises(ValueError):
            midpoint.geometry(68891,3,-1)

    def test_phases(self):
        # Sum each transformed vacuum directly, bypassing Kloosterman grouping.
        j,b,m = 68891,3,0
        v,cut = midpoint.geometry(j,b,m)
        self.assertEqual(cut,162)
        t = R(v.numerator)/v.denominator
        a,p = R(21)/4,2*R.pi()
        for q in (1,2,3,5,15,162,163):
            raw = C(0)
            for f in range(q):
                if gcd(f,q)!=1:
                    continue
                phase = C(0,-p*pow(f,-1,q)/q).exp()
                def kernel(x,z):
                    return (p*(2*a*x).sqrt()/q).cosh()-z*(p*((2*a-4)*x).sqrt()/q).cosh()
                raw += C(0,-p*j*f/q).exp()*kernel(j+t,phase)*kernel(t,phase.conjugate())
            raw *= 4*(a/(2*j)).sqrt()/(q*b*(j+t).sqrt())
            self.assertTrue(raw.overlaps(C(midpoint.term(j,b,v,q))))
        self.assertTrue(midpoint.sums(163,j)[0].contains(-1))


if __name__=='__main__':
    unittest.main()

"""E84–85. Positive, corrupted and non-reflection-symmetric inputs."""
from pathlib import Path
import sys
import unittest
from flint import arb as R,ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_census as census
import einstein_middle as middle


class CountTests(unittest.TestCase):
    def setUp(self):
        self.saved=ctx.prec
        ctx.dps=160

    def tearDown(self):
        ctx.prec=self.saved

    def test_square(self):
        census.control()
        with self.assertRaises(ValueError):
            census.census(census.square_tail,2,1,35)

    def test_corrupt(self):
        w=middle.weights()
        w[1][1]+=1
        with self.assertRaises(ArithmeticError):
            middle.audit(w,False)

    def test_strip(self):
        result=middle.recover(middle.weights(),middle.strip_middle())
        self.assertTrue(all(b < -R('1e43') for b in result.values()))

    def test_signed_synthetic(self):
        # Supply S differences directly from a mock omitted band. This
        # checks inversion and conventions without assuming a full solution.
        p=R.pi()*2
        levels=[(R(11)/4,-1,4*10**18),(R(23)/8,2,10**19),
                (R(3)-R('1e-50'),-2,10**17),(R(11)/4,0,5)]
        def trace(x,y):
            return [sum(n*y.sqrt()*(-p*t*y).exp()*f(p*x*j)
                        for t,j,n in levels) for f in (R.cos,R.sin)]
        vals=[]
        for x,y,u,v in middle.points():
            a,b=trace(x,y)
            c,d=trace(u,v)
            vals.append((a-c+R('1e-21'),b-d-R('1e-21')))
        result=middle.recover(middle.weights(),vals)
        self.assertEqual({j:w.unique_fmpz() for j,w in result.items()},
                         {-2:10**17,-1:4*10**18,0:5,1:0,2:10**19})

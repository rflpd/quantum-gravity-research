"""Local regression checks for E27–29. Full operator replay is separate."""
import json
from pathlib import Path
import sys
import unittest

from flint import arb as R, ctx

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
import einstein_niebur as niebur
import einstein_repair as rep
import einstein_band_response as response

TABLE = ROOT/'data/derived/einstein/niebur-94.json'


class Repair(unittest.TestCase):
    def setUp(self):
        self.previous = ctx.dps
        ctx.dps = 130

    def tearDown(self):
        ctx.dps = self.previous

    def test_scalar_pair(self):
        d = rep.diagonal(0,0,{},4)
        self.assertEqual(d[0],12)
        self.assertTrue((d[1]+8*R.pi()**2*R(2).zeta()/R(3).zeta()).contains(0))
        self.assertEqual(rep.basis(0,R(-1),3)[0],0)
        mixed = rep.diagonal(1,0,{},4)
        self.assertTrue((mixed[1]+8*R.pi()**2/R(3).zeta()).contains(0))

    def test_zeroth_and_hecke(self):
        self.assertEqual(niebur.scalar(0),2)
        d = rep.diagonal(2,2,{1:[R(2),R(3)],4:[R(8),R(11)]},2)
        self.assertEqual(d,[5,-14])
        self.assertEqual(rep.basis(1,R(-1),4),[1,-1,1,-1])

    def test_alias_and_k(self):
        pi = R.pi()
        r = (-pi/2).exp()
        self.assertLess(2*10**16*(r**282/(1-r)+R(2).sqrt()*r**285/(1-r**3)),R('1e-170'))
        self.assertLess(4/((2*pi*R('1.2')*115).exp()-1)+(-pi*R('6.4').sinh()).exp()/pi,
                        R('1e-355'))
        for n in range(36):
            self.assertLess(niebur.scalar(n)*2**n,10000)

    def test_direct(self):
        data = json.loads(TABLE.read_text())
        for j in [1,2,4,6]:
            for n in (3,10,19):
                c = R(data["values"][n][j-1])
                A = 4*R.pi()**2*j
                m = 32
                error = 4*A**n*(A/((2*n+1)*(m+1)**2)).exp()/(R(2*n).fac()*(2*n-1)*R(m)**(2*n-1))
                self.assertLess(abs(c-rep.direct(j,n,m)),error)

    def test_tail(self):
        # Largest energy product through scalar observations at 3.08.
        z = 16*R.pi()**2*9*R('3.08')
        ratio = z/(451*452)
        self.assertLess(1000*z**225/R(450).fac()/(1-ratio),R('1e-175'))

    def test_moments(self):
        G,c = response.gram(4,[rep.basis(j,R(3),4) for j in range(3)])
        self.assertTrue(G[0,0].contains(1))
        self.assertTrue(c[0,0].contains(-2))
        self.assertTrue((c[0,8]-8*(R(3)/2).acosh()).contains(0))
        self.assertTrue((G[4,4]-2*R(3).acosh()).contains(0))

    def test_band_interpolation(self):
        for j in range(3):
            scale = rep.basis(j,R(3),12)
            values = [R(1+i) for i in range(12)]
            p = response.local_polynomial(values,j,scale)
            for t in [R(11)/4, R(23)/8, R(3)]:
                x = 8*t-23
                if not j:
                    a,b = (R(11)/4).sqrt(),R(3).sqrt()
                    x = (2*t.sqrt()-a-b)/(b-a)
                actual = sum(a*b/c for a,b,c in zip(values,rep.basis(j,t,12),scale))
                self.assertTrue((p(x)-actual).contains(0))

    def test_independent_quadrature(self):
        table = rep.tables(TABLE,142,68)
        _,norm,values = rep.project(table,142,48,[(0,R(61)/20)])
        self.assertTrue(R("2.80e-32") < norm < R("2.82e-32"))
        intercept,slope = values[0]
        self.assertTrue(-R("3.64e25") < intercept < -R("3.63e25"))
        self.assertTrue(36178 < slope < 36179)


if __name__=="__main__":
    unittest.main()

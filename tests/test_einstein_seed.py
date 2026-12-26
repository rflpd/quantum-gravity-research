"""Signed scalar corrections. Run the large angular solves separately."""
import json
from pathlib import Path
import sys
import unittest

from flint import arb as R, arb_mat as M, ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_seed as seed


class Seed(unittest.TestCase):
    def setUp(self):
        self.saved = ctx.dps
        ctx.dps = 245

    def tearDown(self):
        ctx.dps = self.saved

    def test_partition(self):
        a = seed.bins(16)
        for i in (0,1,2,5,225):
            power = R(1)/2 if i==1 else i-1
            expected = ((R(3)/2).log() if not i else
                        (1-(R(2)/3)**power)/power)
            self.assertTrue(sum(a[i,j] for j in range(16)).overlaps(expected))
        with self.assertRaises(ValueError):
            seed.bins(2,5,8)

    def test_uncertain_inverse_rejected(self):
        with self.assertRaises(ArithmeticError):
            seed.enclose(M([[R(1,2)]]),M([[1]]))

    def test_challenges(self):
        v = (-6*R.pi()).exp()
        for kind in (16,17):
            a,g = seed.challenge(kind)
            self.assertTrue(sum(g.values()).contains(0))
            for i,c in a.items():
                self.assertTrue((c*v**(19-i)*(R(19)/i).sqrt()).overlaps(g[i]))
            for x in (R(1)/2,R(1)):
                q = (14304-568739*x+2018845*x**2-2461638*x**3+1000000*x**4)/10**6
                base = x**12*(1-x)**7 if kind==16 else x**10*(1-x)*q**2
                actual = sum(c*x**i for i,c in a.items())
                self.assertTrue(actual.overlaps(base+a[20]*x**20))
                self.assertGreater(actual,0)

    def test_holdout(self):
        data = json.loads(seed.DATA.with_name('seed.json').read_text())
        w,y = seed.exact(data['validation'])
        self.assertTrue(all((-1)**i*v>0 for i,v in enumerate(w.entries())))
        hankel = M([[y[str(i+j+10)]/R('1e24') for i in range(6)] for j in range(6)])
        self.assertLess(hankel.det(),0)

    def test_seed_certificates(self):
        seed.verify()


if __name__=='__main__':
    unittest.main()

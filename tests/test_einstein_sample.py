"""Regression tests including the full 233-variable contraction."""
from pathlib import Path
import sys
import unittest
from flint import arb as R,ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_echo as echo
import einstein_scalar_compare as scalar
import einstein_sample as sample


class TestSample(unittest.TestCase):
    def setUp(self):
        self.saved=ctx.prec
        ctx.dps=125

    def tearDown(self):
        ctx.prec=self.saved

    def test_contraction(self):
        e0,e1,tail,variation=sample.verify()
        self.assertLess(e0,R('3e-51'))
        self.assertLess(e1,R('4.32e-20'))
        self.assertLess(tail,R('7e-19'))
        self.assertLess(variation,R('3e-8'))

    def test_domain(self):
        fixed,free=sample.data(R('1e-12'))
        self.assertEqual(len(fixed)+len(free),1562)
        self.assertEqual(len(sample.grid()),466)
        self.assertLess(sample.costs(),R('.117'))
        with self.assertRaises(ValueError):
            sample.data(R(1))

    def test_scalar(self):
        delta,unit=scalar.control()
        self.assertTrue(delta.contains(0))
        self.assertLess(unit,R('-.001'))
        error,per_copy=scalar.finite()
        self.assertGreater(per_copy,10**6*error)

    def test_average(self):
        t,p,c,r=echo.onset(16*R.pi(),R(1)/4)
        self.assertTrue(t.contains(R(11)/4))
        self.assertTrue(p.is_zero())
        self.assertTrue(c.contains(R(1)/4))
        self.assertGreater(r,0)
        with self.assertRaises(ValueError):
            echo.onset(R(3),R(0))

    def test_echo(self):
        upper,lower=echo.control()
        self.assertLess(upper*10**13,lower)
        with self.assertRaises(ValueError):
            echo.norm(15,R(3))
        with self.assertRaises(ValueError):
            echo.images(17,R(1),-2)
        for j in (-2,1,2):
            for t in (R(abs(j)),R(11)/4,R(3)):
                terms=echo.images(17,t,j)
                self.assertEqual(terms[0],(j,t,1))
                self.assertTrue(all(v>3 for h,v,s in terms[1:]))
                shifted=[x[1] for x in terms[2:]]
                self.assertTrue((sum(shifted)-(17**2+1)*t).contains(0))
                if t==abs(j):
                    self.assertTrue(shifted[0].overlaps(shifted[1]))

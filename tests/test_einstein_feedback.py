import json
import sys
import unittest
from pathlib import Path
from flint import arb as R,ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_infinite as tail
import einstein_infinite_check as witness
from einstein_infinite_probe import diagnostic
import einstein_low_spin as low
import einstein_moments as moments


class Feedback(unittest.TestCase):
    def setUp(self):
        ctx.dps = 100

    def test_growth_and_cut(self):
        v,n = tail.pair(948)
        self.assertTrue(n>R('1.3e269') and v<R(1)/24)
        self.assertLess(tail.diagonal_bound(),R('1e-850'))
        self.assertLess(tail.low_error(),R('1e-824'))
        self.assertLess(tail.beyond(6400),R('8e-263'))
        with self.assertRaises(ValueError):
            tail.pair(947)
        with self.assertRaises(ValueError):
            tail.sums([(R(1)/19,R(2))])

    def test_infinite(self):
        data = json.loads(witness.CASE.read_text())
        out = witness.check(data,cut=6600)
        self.assertTrue(R(out['contraction'])<R('5e-84'))
        self.assertTrue(R(out['correction'])<R('1e-260'))
        data.pop('extension')
        with self.assertRaises(ValueError):
            witness.check(data)

    def test_mismatch(self):
        core,series,ratio = diagnostic()
        self.assertTrue(R('2.48e-58')<ratio<R('2.49e-58'))
        self.assertTrue(R('3.58e-122')<series<R('3.59e-122'))
        self.assertTrue(core>0)

    def test_angular(self):
        rows = low.check()
        for j,(u,v,count,actual) in enumerate(rows):
            self.assertTrue(count>10**22)
            self.assertTrue(actual>u if j<2 else actual<u)
            self.assertTrue(u.contains(moments.samples(32)[j]))
            self.assertTrue(v.contains(moments.samples(30)[j]))

    def test_moment(self):
        data = json.loads(moments.CASE.read_text())
        caps = moments.check(data)
        for value,cap in zip(caps,('12.28','12.41','12.82')):
            self.assertTrue(R(12)<value<R(cap))
        data[0][2] = [0]
        with self.assertRaises(ArithmeticError):
            moments.check(data)


if __name__=='__main__':
    unittest.main()

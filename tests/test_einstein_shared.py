import json
import sys
from pathlib import Path
import unittest

from flint import arb as R,ctx

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from einstein_correlated import ROOT,limits,SHORT,LONG
from einstein_shared_check import certify
from einstein_shared_probe import probe,CASE
import einstein_shared_verify as real
import einstein_image as image


class Shared(unittest.TestCase):
    def setUp(self):
        ctx.dps = 80

    def test_correlations(self):
        for k,factor in ((30,69),(32,41)):
            _,e,f = limits(k)
            self.assertTrue(e>0 and f>0 and factor<8*e/f<factor+1)

    def test_domain(self):
        data = json.loads(CASE.read_text())
        with self.assertRaises(ValueError):
            certify(data,SHORT)
        pt = next(p for p in data['points'] if p[1]>0)
        pt[2] += 1
        with self.assertRaises(ValueError):
            certify(data,LONG)
        pt[2] -= 1
        pt[1] = 300
        with self.assertRaises(ValueError):
            certify(data,LONG)

    def test_signed_probe(self):
        out = probe(json.loads(CASE.read_text()))
        self.assertTrue(R('2.31e-6')<out['relative']<R('2.32e-6'))
        self.assertTrue(R('7.88e12')<out['residual']<R('7.90e12'))
        self.assertTrue(out['image']<0 and out['fraction']<R('0.019'))

    def test_integer(self):
        for ks in (SHORT,LONG):
            data = json.loads((ROOT/f'shared-integer-{len(ks)}.json').read_text())
            out = certify(data,ks)
            self.assertTrue(R(out['contraction'])<R('1e-220'))
            self.assertTrue(R(out['max_ratio'])<R('1e-20'))
            self.assertEqual(out['bands'],4*len(ks))

    def test_real(self):
        for ks in (SHORT,LONG):
            data = json.loads((ROOT/f'shared-{len(ks)}.json').read_text())
            out = real.check(data,ks)
            self.assertTrue(R(out['minimum_weight'])>0)
            data['points'][0][1] = 10
            with self.assertRaises(ValueError):
                real.check(data,ks)

    def test_exchange(self):
        data = json.loads((ROOT/'exchange.json').read_text())
        original = json.loads((ROOT/'shared-15.json').read_text())
        old = set(map(tuple,original['points']))
        new = set(map(tuple,data['points']))
        self.assertEqual(old-new,{(189,4),(234,0),(338,21)})
        self.assertEqual(new-old,{(163,3),(176,4),(289,17)})
        out = image.check(LONG,data)
        self.assertEqual(out['negative'],0)
        self.assertTrue(R(out['minimum_weight'])>0)
        self.assertTrue(R(out['max_band_ratio'])<R('0.273'))
        # The reference normalization can be signed on a new support.
        self.assertTrue(R(out['min_ratio'])<0)

    def test_image(self):
        short = image.check(SHORT)
        self.assertEqual(short['negative'],0)
        self.assertTrue(R(short['max_band_ratio'])<R('0.023'))
        full = image.check(LONG)
        self.assertEqual(full['negative_levels'],[[178,9],[189,4],[338,21]])
        self.assertTrue(R(full['weight'])<0)
        self.assertTrue(R(full['error'])<R('1e-35'))


if __name__=='__main__':
    unittest.main()

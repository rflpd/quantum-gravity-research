import hashlib
import json
from pathlib import Path
import sys
import unittest
from flint import arb, ctx

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import modular_spin_bound as dual
import modular_spin_verify as primal
import modular_spin_integer as integer
from modular_spin_review_case import prepare
from modular_spin_review_drill import build
from modular_bootstrap_controls import verify

ROOT=primal.ROOT
BAD='band-80-12'
GOOD='band-80-12-dense4'


def read(name):
    return json.loads((ROOT/(name+'.json')).read_text())


class Trial(unittest.TestCase):
    def test_between_sample_failure(self):
        data=read(BAD)
        ctx.dps=500
        f,g=dual.polys(80,data['coeff'])
        t=arb(1004)/100-arb(21)/4
        self.assertTrue(f(t)+100*g(t)<arb('-0.0055'))
        self.assertTrue(dual.verify(data)['failures'])
        with self.assertRaises(ArithmeticError):
            integer.run(BAD)

    def test_proof(self):
        data=read(GOOD)
        result=dual.verify(data)
        self.assertEqual(result['failures'],[])
        self.assertTrue(arb(result['vacuum'])>0)
        saved=read(GOOD+'-integer')
        self.assertEqual(integer.run(GOOD),saved)
        self.assertEqual(saved['sha256'],hashlib.sha256((ROOT/(GOOD+'.json')).read_bytes()).hexdigest())
        self.assertEqual(saved['continuous_strict_lower_W'],'0.0000227')

    def test_primal_controls(self):
        for name in ('control-20-12','band-20-12','control-40-12','band-40-12','control-80-12'):
            data=read(name)
            result=primal.check(data)
            self.assertTrue(arb(result['minimum_weight'])>0)
            if data['restricted']:
                self.assertEqual(result['band_weight'],'0')
            if data['P']==80:
                self.assertTrue(arb(result['band_weight'])>0)
        data=read('band-20-12')
        data['support'][0]=[8*data['den'],data['den']]
        with self.assertRaises(ValueError):
            primal.check(data)

    def test_product_expansion(self):
        for m in range(1,78,2):
            verify(m)

    def test_review_baseline(self):
        invalid,valid=build(read(GOOD))
        ctx.dps=500
        f,_=dual.polys(80,invalid['coefficients'])
        self.assertTrue(f(arb(15)/4)<arb('-0.0048'))
        result=dual.verify(dict(P=80,restricted=True,coeff=valid['coefficients']))
        self.assertEqual(result['failures'],[])
        self.assertTrue(arb(result['W'])>0)

    def test_anonymous_packet(self):
        for name in (BAD,GOOD):
            data=read(name)
            case=prepare(data)
            self.assertEqual(case['coefficients'],data['coeff'])
            self.assertEqual(set(case),{'question','assumptions','observable','convention','output','coefficients'})
            data['verdict']='private'
            self.assertEqual(case,prepare(data))


if __name__=='__main__':
    unittest.main()

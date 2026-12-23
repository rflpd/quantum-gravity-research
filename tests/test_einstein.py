import json
from pathlib import Path
import sys
import unittest
from flint import arb as R,ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from einstein_rational import certificate
from einstein_tail import mass,cutoff,bound
from einstein_threshold import validate,ROOT,paired,grid
from modular_integer_verify import CASE,parse


class Threshold(unittest.TestCase):
    def test_old_box(self):
        ctx.dps = 500
        points,r = parse(json.loads(CASE.read_text()))
        self.assertEqual(sum(d-abs(j)+r<R(21)/4 for d,j,n in points),37)
        with self.assertRaises(ValueError):
            paired(CASE)

    def test_boundary(self):
        mesh = grid(20,12,False,False)
        self.assertIn((99,36),mesh)
        self.assertNotIn((98,36),mesh)
        data = json.loads((ROOT/'S-20-12.json').read_text())
        data['support'][0] = [98,36]
        with self.assertRaises(ValueError):
            validate(data,'S')

    def test_controls(self):
        for mode in ('S','ST'):
            for p in (20,40,80):
                data = json.loads((ROOT/f'{mode}-{p}-12.json').read_text())
                self.assertEqual(data['P'],p)
                result = validate(data,mode)
                self.assertEqual(result['atoms'],p+p//2-1+(3 if mode=='ST' else 0))

    def test_paired(self):
        result = paired(ROOT/'paired.json')
        self.assertTrue(R(result['twist_lower'])>R('6.49'))
        self.assertTrue(R(result['contraction'])<R('5e-254'))
        self.assertTrue(R(result['gap'])>8)

    def test_tail(self):
        ctx.dps = 100
        self.assertGreater(certificate(),55489*10**116)
        result = bound()
        self.assertTrue(R(result['remaining'])>R('5.5e120'))
        self.assertTrue(R(result['bulk_ratio'])<R('.818'))
        self.assertTrue(R(result['tail_ratio'])<R('.082'))
        self.assertEqual(cutoff(R(1)/2,R(2),10),89)
        with self.assertRaises(ValueError):
            mass(R(1))
        with self.assertRaises(ValueError):
            cutoff(R(0),R(2),1)


if __name__=='__main__':
    unittest.main()

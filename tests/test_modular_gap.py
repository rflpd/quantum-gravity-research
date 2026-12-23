"""Validation of stored gap controls, independent of search and its conditioning."""
import json
from pathlib import Path
import sys
import unittest
from flint import arb, ctx

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from modular_gap_verify import DEST, check, extra, lattice, verify


class GapControls(unittest.TestCase):
    def test_lattice(self):
        lattice()

    def test_odd_phase_and_hessian(self):
        ctx.dps = 90
        for j in (1,3,6):
            a,b,c = extra(arb(8),0)
            u,v,w = extra(arb(8),j)
            sign = (-1)**j
            self.assertTrue((a-u).contains(0))
            self.assertTrue((b-sign*v).contains(0))
            term = (2*arb.pi()*(1-arb(3).sqrt()/2)*arb(11)/4).exp()
            self.assertTrue((sign*w-c-term*12*arb.pi()**2*j*j).contains(0))

    def test_controls(self):
        for p in (20,40,80):
            for mode,n in [('old',3),('thermal',2),('full',0)]:
                with self.subTest(p=p,mode=mode):
                    result = verify(p,mode)
                    self.assertEqual(len(result['omitted_residuals']),n)
                    for r in result['omitted_residuals']:
                        self.assertFalse(arb(r).contains(0))
                    if mode=='full':
                        self.assertEqual(result['gap'],{20:'17/2',40:'49/6',80:'97/12'}[p])
                    if p==80:
                        self.assertTrue(arb(result['W'])>arb('0.0000227'))

    def test_domain(self):
        data = json.loads((DEST/'full-20.json').read_text())
        den = data['den']
        for pair in ([8*den-1,0],[8*den,8*den],[8*den,1],[8*den,1.0]):
            data['support'][0] = pair
            with self.assertRaises(ValueError):
                check(data,'full')


if __name__=='__main__':
    unittest.main()

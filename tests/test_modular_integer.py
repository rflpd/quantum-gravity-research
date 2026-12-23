"""Replay integer root, negative controls and reserved checks."""
from pathlib import Path
import json
import sys
import unittest
from flint import arb as R, ctx

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from modular_integer_verify import CASE, verify, parse
from modular_integer_search import initial
from modular_integer_diagnostics import diagnostic


class Integral(unittest.TestCase):
    def setUp(self):
        ctx.dps = 700
        self.data = json.loads(CASE.read_text())

    def test_reproduce_counts_and_movement(self):
        ds,js,counts = initial()
        points,r = parse(self.data)
        self.assertEqual(js,[j for d,j,n in points])
        self.assertEqual(counts,[n for d,j,n in points])
        self.assertEqual(counts[0],171912869450541774261)
        self.assertTrue(max(abs(x-d)+r for x,(d,j,n) in zip(ds,points,strict=True))<R('7.38e-21'))
        self.assertTrue(points[1][0]+r < points[0][0]-r)
        self.assertTrue(all(x-r>8 and x-r>abs(j) for x,j,n in points))
        self.assertEqual(sum(n for d,j,n in points if d+r<9 and j),468817553474184877138)

    def test_proof(self):
        result = verify(self.data)
        self.assertTrue(R(result['contraction'])<R('3e-253'))
        self.assertTrue(R(result['correction'])<R('5e-439'))
        self.assertTrue(R(result['W'])>R('0.0000227'))

    def test_bad_quantum_numbers(self):
        orig = self.data['points'][0]
        for pair in (['7.999',0,1],['9',9,1],['9',1.5,1],['9',0,0],['9',0,1.0],['9',0,True]):
            self.data['points'][0] = pair
            with self.assertRaises(ValueError):
                parse(self.data)
        self.data['points'][0] = orig
        self.data['radius'] = '0'
        with self.assertRaises(ValueError):
            parse(self.data)

    def test_one_more_state_invalidates_this_certificate(self):
        self.data['points'][0][2] += 1
        with self.assertRaisesRegex(ArithmeticError,'no contraction proof'):
            verify(self.data)

    def test_held_out_independent_sum(self):
        reports = list(diagnostic())
        self.assertEqual([item['b'] for item in reports],['2/3','4/5'])
        self.assertTrue(all(item['excludes_box'] for item in reports))
        self.assertTrue(R(reports[0]['relative'])<0<R(reports[1]['relative']))
        # Rebuild vacuum from four signed levels, then sum differences by atom.
        pts,r = parse(self.data)
        pts = [(d+R(0,r.upper()),j,n) for d,j,n in pts]
        pts.extend((R(u+v),u-v,(-1)**(u+v)) for u in (0,1) for v in (0,1))
        p = 2*R.pi()
        for b,report in zip((R(2)/3,R(4)/5),reports):
            def row(d):
                t = d-R(21)/4
                return (-p*d).exp()*((p*(1-b)*t).exp()-(p*(1-1/b)*t).exp()/b)
            residual = sum(n*row(d) for d,j,n in pts)
            self.assertTrue(R(report['residual']).contains(residual))


if __name__=='__main__':
    unittest.main()

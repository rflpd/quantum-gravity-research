"""Small E46 checks. Run the full contraction proof separately."""
from pathlib import Path
import json
import sys
import unittest

from flint import arb as R, ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_angular_check as check
import einstein_angular_search as search
from einstein_first_integer import derivative
from einstein_first_check import polynomials, values


class Angular(unittest.TestCase):
    def setUp(self):
        self.old = ctx.dps
        ctx.dps = 420

    def tearDown(self):
        ctx.dps = self.old

    def test_modes(self):
        self.assertEqual(check.MODES,tuple(search.MODES))
        self.assertEqual(search.SIZE,187)
        rows = {(m,n) for m,k in check.MODES for n in range(1,k+1,2)}
        self.assertEqual(len(rows),184)
        for order in range(1,22,2):
            for m in range(0,order,2):
                self.assertIn((m,order-m),rows)
        for d,j in ((R(1),1),(R(41)/4,5),(R(31),9)):
            for deriv in (False,True):
                vals = values(d,j,1,polynomials(check.MODES),deriv)
                vals[-2] *= R(3).sqrt()
                vals[-1] *= 3
                ref = (derivative if deriv else search.column)(d,j,search.MODES)
                for v,w in zip(vals,ref,strict=True):
                    self.assertTrue(v.overlaps(w*(-2*R.pi()*d).exp()))

    def test_extension(self):
        grid = set(search.support())
        for j in (0,1):
            nodes = json.loads((check.ROOT/f'angular-nodes-{j}.json').read_text())
            self.assertEqual(len(set(map(tuple,nodes))),187)
            self.assertTrue(set(map(tuple,nodes))<=grid)
            packet = json.loads((check.ROOT/f'angular-{j}.json').read_text())
            self.assertEqual(packet['fixed'][1],j)
            count,r,t = check.extension(packet)
            self.assertEqual(count,102-j)
            self.assertLess(r,-65*10**15)
            self.assertLess(t,126*10**14)
            self.assertEqual(check.extension(packet,R(1025)/16)[0],175)
            with self.assertRaisesRegex(ArithmeticError,'unresolved'):
                check.extension(packet,9)
            packet['points'][0][0]='24'
            with self.assertRaisesRegex(ValueError,'ambiguous'):
                check.extension(packet)


if __name__=='__main__':
    unittest.main()

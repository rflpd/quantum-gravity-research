"""E47–48. Verify the joins and attack the counting interpretation."""
import json
from pathlib import Path
import sys
import unittest

from flint import arb as R, ctx
root = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'scripts'))
import einstein_rank as rank


class Rank(unittest.TestCase):
    def setUp(self):
        self.saved = ctx.dps
        ctx.dps = 66

    def tearDown(self):
        ctx.dps = self.saved

    def test_repeated_levels_endpoint_and_negative_tail(self):
        # Vandermonde columns. Three distinct positive sites, one counted
        # twice, a heavily populated endpoint and one negative site.
        atoms = [(8,2),(8,10**14),(7,6),(6,1),(5,10**27),(2,2)]
        def entry(k):
            return R(sum(n*(x-5)*x**k for x,n in atoms),R('1e-20'))
        self.assertEqual(rank.inertia([[entry(i+j) for i in range(4)]
                                       for j in range(4)]),3)
        with self.assertRaisesRegex(ArithmeticError,'pivot'):
            rank.positive_count([[R(0,1)]])

    def test_controlled_errors(self):
        # Identity center, positive diagonal despite the broad off-diagonal.
        # An enclosure also containing [[1,2],[2,1]] cannot prove rank two.
        a = R(1,R('0.01'))
        for size,expected in [('0.1',2),('2',0)]:
            b = R(0,R(size))
            self.assertEqual(rank.inertia([[a,b],[b,a]]),expected)
        with self.assertRaises(ValueError):
            rank.thermal(R(0),R(1))

    def test_small_spin_counts(self):
        rows,counts = rank.low()
        self.assertEqual(rows,[[1]*5+[0]*9,[2]*5+[1]*3+[0]*6,
                               [4]*3+[3]*4+[2]*3+[1]*4])
        self.assertEqual(counts,[4]*10)
        self.assertEqual(2*sum(rows[-1])-rows[-1][0],64)
        with self.assertRaises(ValueError):
            rank.low_rank([R(1)]*24,150)

    def test_earlier_packets_missing_sectors(self):
        for case in (0,1):
            data = json.loads((root/f'data/derived/einstein/angular-{case}.json').read_text())
            for d,j,_ in [data['fixed']]+data['points']:
                if 10<=j<=13:
                    self.assertGreater(R(d)-R(data['radius']),24)

    def test_middle_and_infinite_range(self):
        self.assertEqual(rank.mid(),[4]*158)
        self.assertEqual(rank.high(),[4]*16)
        with self.assertRaises(ValueError):
            rank.high(blocks=0)
        with self.assertRaises(ValueError):
            rank.projected(R(1),R(2),1,3,[0]*128)


if __name__=='__main__':
    unittest.main()

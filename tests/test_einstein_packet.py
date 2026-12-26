"""Quick checks for E60. The 125-equation replay is separate."""
from pathlib import Path
import sys
import unittest

from flint import arb as R, arb_poly, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_packet as p
import einstein_packet_cost as cost
import einstein_packet_probe as probe
import einstein_packet_rows as rows


class Packet(unittest.TestCase):
    def setUp(self):
        self.prec = ctx.prec
        ctx.dps = 85

    def tearDown(self):
        ctx.prec = self.prec

    def test_first_rule(self):
        data = p.levels(23, 1)
        self.assertEqual(len(data), 36)
        self.assertTrue(all(0 < d < 2 and type(c) is int and c > 0 for d, c in data))
        self.assertTrue(sum(w*t**71 for t, w in p.rule(36, ctx.prec)).overlaps(R(1)/72))
        with self.assertRaises(ValueError):
            p.levels(22, 1)
        with ctx.workdps(12), self.assertRaises(ArithmeticError):
            list(p.block(23, 0))

    def test_projections(self):
        pts = {j: p.levels(j, 9) for j in [23, 81, 129]}
        for l, r in list(probe.probes())[-2:]:
            _, worst = probe.check(pts, l, r)
            self.assertLess(worst, R('1e-12'))
        pts[23] = []
        with self.assertRaises(ArithmeticError):
            probe.check(pts, l, r)

    def test_tail_domain(self):
        inputs = list(cost.cases())
        self.assertEqual(len(inputs), 219)
        self.assertTrue(all(p.tail(l, r, p.spin_end(l)) > 0 for l, r, _ in inputs))
        with self.assertRaises(ValueError):
            p.tail(R(1)/10, R(1)/4, 750)
        with self.assertRaises(ValueError):
            rows.bound(2, arb_poly([0]*398+[1]))

    def test_sign_pair(self):
        data = p.levels(23, 9)
        for (l, r, x), y in zip(cost.cases(), cost.contribution(23), strict=True):
            if x == 0 and r > 1:
                continue
            direct = sum(c*((-R.pi()*((l+r)*d+46*l)).exp()
                            +(-R.pi()*((l+r)*d+46*r)).exp()) for d, c in data)
            self.assertTrue(y.overlaps(direct*(46*R.pi()*x).cos()))

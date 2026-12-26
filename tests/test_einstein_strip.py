"""E58–59 quick checks. Full interval solves are separate."""
import json
from pathlib import Path
import sys
import unittest

from flint import arb as R, acb as C, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_strip as fit
import einstein_twist as twist


class Strip(unittest.TestCase):
    def setUp(self):
        self.old = ctx.prec
        ctx.dps = 115

    def tearDown(self):
        ctx.prec = self.old

    def test_actual_half_step_exceptions(self):
        # The bound on the old grid has to omit both of these allowed points.
        from einstein_chiral import grid
        hits = [(i/32, j) for i, j in grid() if 44 < j < 130 and 32 < i-32*j < 112]
        self.assertEqual(hits, [(46.5, 45), (47.5, 46)])
        self.assertFalse(any(j > 47 for _, j in hits))

    def test_support(self):
        margin, copies = fit.strip(44)
        self.assertGreater(fit.strip(47)[1], R("6.87e67"))
        self.assertGreater(margin, R('9e41'))
        self.assertGreater(copies, R('6e66'))
        self.assertEqual(len(fit.pairs()), 205)
        data = json.loads((fit.ROOT/'strip-88.json').read_text())
        pts = fit.integers(data)
        self.assertEqual(len(pts), 128)
        self.assertEqual([(int(j)) for t, j, c in pts if 44 < j < 130 and 1 < t-j < 3.5], [83, 86])
        data[1][2] += 1
        with self.assertRaises(ValueError):
            fit.integers(data)

    def test_missing_spin_budget(self):
        pts = fit.integers(json.loads((fit.ROOT/'strip-88.json').read_text()))
        self.assertFalse(any(23 <= j <= 82 for _, j, _ in pts))
        lower, _ = twist.concentration()[0]
        self.assertGreater(lower+R('0.0323'), 1)
        self.assertLess(1-lower, R('0.34')*R('0.0323'))

    def test_derivative(self):
        # Central difference checks the exponential factor in all seven new rows.
        p = 2*R.pi()
        t, j, h = R(4), 3, R('1e-24')
        for s in fit.samples():
            diff = ((-p*h).exp()*fit.equation(t+h, j, s)
                    -(p*h).exp()*fit.equation(t-h, j, s))/(2*h)
            true = fit.derivative(t, j, s)
            self.assertLess(abs(diff-true), R('1e-40')*(1+abs(true)))

    def test_signed_dft(self):
        # Both alias tails survive at the chosen signed residue.
        M, j = 16, 5
        terms = [(5, 3), (-5, 7), (21, 11), (-11, 19), (0, 1), (-1, -2)]
        vals = [sum(c*(2*R.pi()*C(0, k*m)/M).exp() for m, c in terms) for k in range(M)]
        z = C.dft(vals)
        self.assertTrue((z[j]/M).contains(33))
        self.assertTrue((z[M-j]/M).contains(7))
        with self.assertRaises(ValueError):
            list(twist.projected(R(1)/5, R(1), M, [1], R(10)))

    def test_rank_and_count_endpoints(self):
        l, r, h = R(9)/100, R(2), R(1)/10
        c = json.loads((fit.ROOT/'twist-directions.json').read_text())[0]
        moments = twist.sequence(l, r, h, 24, 768, [160, 161, 170])
        rule = twist.filter_rule(c, h, l, r)
        self.assertLess(twist.ratio(moments[160], l, 160, rule), 1)
        self.assertGreater(twist.ratio(moments[161], l, 161, rule), R('1.36'))
        self.assertGreaterEqual(twist.rank(moments[170], h, 0, R(1)/12), 1)
        with self.assertRaises(ValueError):
            twist.rank(moments[170], h, 1, 1)

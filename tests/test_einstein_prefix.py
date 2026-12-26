"""E57. Small full matrices, continuous-cell tests and failures of finite controls."""
from fractions import Fraction
from pathlib import Path
import sys
import unittest

from flint import arb as R, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_prefix as prefix
import einstein_chiral_cap as chiral
import einstein_chiral as fit
from einstein_balance import v
from einstein_tail import vacuum


class Prefix(unittest.TestCase):
    def setUp(self):
        self.prec = ctx.prec
        ctx.dps = 120

    def tearDown(self):
        ctx.prec = self.prec

    def test_cells(self):
        self.assertEqual(len(list(prefix.cells(25))), 15435)
        self.assertEqual(len(list(prefix.rows(25))), 325)
        self.assertEqual(prefix.bounds(3, 8, -2), (Fraction(11, 4), 3))
        self.assertEqual(prefix.bounds(4, 12, 3)[0], 3)
        for ij in ((8, -3), (9, 2), (7, 0)):
            with self.assertRaises(ValueError):
                prefix.bounds(3, *ij)
        for counts in ({(8, 0): -1}, {(8, 0): 0.5}, {(8, 1): prefix.sizes(3)[0]+1}):
            with self.assertRaises(ValueError):
                prefix.totals(3, counts)

    def test_small_matrix(self):
        # All cells at N=3. Direct, independent degree-one and three formulas.
        N = 3
        den = prefix.sizes(N)[1]
        for i, j in prefix.cells(N):
            coeffs = prefix.column(N, (i, j))
            for k in range(17):
                t = R(11)/4+R(k)/64
                p = 2*R.pi()
                x = 2*p*t
                y = 2*p*N
                f = 1-3*x+3*x*x/2-x**3/6
                z = 1-3*y+3*y*y/2-y**3/6
                v = f*(1-y)/z
                w = -N*f/z
                weight = (-p*(t+R(21)/4)).exp()
                for upper, value in zip(coeffs, [1-x, f, v+1-x, v-1+x, w+j, w-j], strict=True):
                    self.assertGreaterEqual(R(upper)/den, weight*value)

    def test_escape(self):
        # One shell near the cutoff with nonvanishing weighted mass.
        # Removing the shell leaves zero mass, so local convergence alone is unsafe.
        N = 9
        count = int((2*R.pi()*(N+R(21)/4)).exp().upper().ceil().unique_fmpz())
        self.assertLess(prefix.totals(N, {(N*N-1, 0): count})[1, 0, 0], 0)

    def test_prefix_and_stronger_cuts(self):
        for which in (88, 90):
            self.assertGreater(min(prefix.totals(9, prefix.control(9, which)).values()), 0)
            self.assertGreater(chiral.parity_ratio(25, prefix.control(25, which)), R('1.2'))
            data = chiral.ratios(f'oriented-{which}')
            self.assertGreater(data[0][1], 60000)
            self.assertGreater(data[1][1], R('9e25'))
        self.assertLess(chiral.cap(R(7)/20, R(17)/10, 20, R(22)), R('5.463e49'))
        with self.assertRaises(ValueError):
            chiral.budget(R(2), R(1))

    def test_normalization(self):
        p = 2*R.pi()
        for l, r, x in fit.samples():
            d = l*r+x*x
            if x == 0:
                expect = (vacuum(l, r)-vacuum(1/l, 1/r)/d.sqrt())*(-p*fit.SHIFT).exp()
            else:
                expect = v(x, l)-v(-x/d, l/d)/d.sqrt()
            self.assertTrue(fit.constant((l, r, x)).overlaps(expect))
            t, j = R(7), 5
            def paired(a, b, angle):
                return sum((-p*((a*(t+k)+b*(t-k))/2-t)).exp()*(p*k*angle).cos()
                           for k in (j, -j))/2
            expected = paired(l, r, x)-paired(1/l, 1/r, 0)/d.sqrt() if x == 0 else (
                paired(l, r, x)-paired(l/d, r/d, -x/d)/d.sqrt())
            self.assertTrue(fit.equation(t, j, (l, r, x)).overlaps(expected))
        with self.assertRaises(ValueError):
            fit.equation(R(8), 2, (R(2), R(3), R(1)/2))

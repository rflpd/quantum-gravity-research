"""E74–76. Regression cases for the two tails and the signed comparison."""
from pathlib import Path
import sys
import unittest
from flint import acb as C, arb as R, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from einstein_radius import envelope, energy
from einstein_window import (WINDOWS, comparison, kernel, signal, spectral_error,
                             term, wave_bound, window)


class Window(unittest.TestCase):
    def setUp(self):
        self.prec = ctx.prec
        ctx.dps = 180

    def tearDown(self):
        ctx.prec = self.prec

    def test_rapidity(self):
        p = 2*R.pi()
        # Use energy variables rather than repeating half-rapidity formulas.
        for j in (1, 2):
            for r in (R(2), R(3)/2, R(5)/2):
                direct = envelope(j, energy(j, r))
                for k in (0, 1):
                    b = term(j, r.log(), k, p*(R(21)/2).sqrt(), p*(R(13)/2).sqrt())
                    self.assertTrue(b.overlaps(direct[k]))
                    if k == 0:
                        # Wrong scale sqrt(j/2) on both half-angle terms.
                        self.assertFalse(term(j, r.log(), 0, p*R(21).sqrt()/2,
                                              p*R(13).sqrt()/2).overlaps(direct[0]))

    def test_wave_kernel(self):
        # A nonzero K-mode, including the folded shift across rapidity zero.
        # Integral tail beyond 5 uses cosh v >= cosh 5 + (v-5)*sinh 5.
        x, r, h = R(12), R(9), R(2).log()
        for shift in (R(0), h):
            def f(v, analytic):
                return (r*v).cos()*(((1-(v-shift).cosh())*x).exp()
                                     + ((1-(v+shift).cosh())*x).exp())
            got = C.integral(f, 0, 5, abs_tol=R('1e-40'), rel_tol=R('1e-40')).real
            tail = 2*((1-(5-shift).cosh())*x).exp()/(x*(5-shift).sinh())
            exact = 2*(r*shift).cos()*kernel(x, r)
            self.assertGreater(abs(exact), R('1e-4'))
            self.assertLess(abs(got-exact)+tail, R('1e-30'))

    def test_limits(self):
        self.assertLess(wave_bound(R(1)).log(), 79)
        self.assertLess(wave_bound(R('1.3')).log(), 153)
        self.assertLess(comparison(), R('2e-9'))
        with self.assertRaises(ValueError):
            spectral_error(R(7), 104, R('1.6'))
        with self.assertRaises(ValueError):
            signal(R(4))

    def test_windows(self):
        results = {line[0]: window(*line) for line in WINDOWS}
        for lo, hi, err, left, right in results.values():
            self.assertTrue(0 < left < lo < hi < right)
        self.assertGreater(results[7][3], R('2.53e12'))
        self.assertGreater(results[12][3], R('6.337e12'))
        self.assertLess(results[12][4], R('6.466e12'))
        self.assertGreater(results[80][3]-results[160][4], R('1.19e11'))
        self.assertGreater(results[100][3]-results[240][4], R('1.04e11'))
        required = (results[8][3]-results[80][4])/(1+comparison())
        self.assertGreater(required, R('7.85e12'))

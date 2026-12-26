"""E72. Control the arithmetic margin and the radius map independently."""
from pathlib import Path
import sys
import unittest
from flint import arb as R, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from einstein_radius import contrast, energy, strip, large_contrast


class Radius(unittest.TestCase):
    def test_gap(self):
        with ctx.workdps(64):
            b = R(101)/100
            for r in (R(1), b):
                self.assertGreater(contrast(r)[-1], R('2.4e12'))
            first, second, bound = strip(b)
            self.assertGreater(first, R('1.06e12'))
            self.assertLess(second, R('2.53e10'))
            self.assertGreater(bound, R('2.09e12'))

    def test_preimages(self):
        with ctx.workdps(64):
            r = R(101)/100
            t = energy(2, r)
            for R2 in (2*r, 2/r):
                # Enumerate both signs of all divisor pairs directly.
                for j in (1, 2):
                    levels = [(n*n/R2+(j//n)**2*R2)/2 for n in (-2, -1, 1, 2)
                              if j % n == 0]
                    target = t if j == 2 else energy(1, R2)
                    self.assertEqual(sum(v.overlaps(target) for v in levels), 2)
                    self.assertLess(target, R(11)/4)
            # At r=2 the second divisor branch enters from R=1.
            self.assertTrue(energy(2, R(2)).overlaps(R(5)/2))
            with self.assertRaises(ValueError):
                contrast(R(2))

    def test_large_difference(self):
        with ctx.workdps(190):
            for a, tolerance in ((6, '.8'), (30, '.04'), (120, '.002')):
                value, limit = large_contrast(R(a))
                self.assertLess(abs(value-limit), R(tolerance))
                self.assertLess(value, -14)

    def test_wave_normalization(self):
        # Compare the two folded rapidities against the Hecke action on
        # a single circle. The signed spin-two divisors have both signs.
        with ctx.workdps(70):
            for R2 in (R(1), R(2), R(3)):
                u, h = R2.log(), R(2).log()
                for y in (R(1)/7, R(3)):
                    p = 2*R.pi()*y
                    wave = 2*sum((-p*(u+e*h).cosh()).exp() for e in (-1, 1))
                    hecke = sum((-p*(n*n/R2+(2//n)**2*R2)/4).exp()
                                for n in (-2, -1, 1, 2))
                    self.assertTrue(wave.overlaps(hecke))
                    self.assertFalse(wave.overlaps(hecke/2))

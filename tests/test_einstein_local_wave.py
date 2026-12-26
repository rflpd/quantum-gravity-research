"""Compact rapidity support, envelope cross-checks and truncation."""
from pathlib import Path
import sys
import unittest
from flint import arb as R, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from einstein_radius import density
from einstein_local_wave import START, band, checks, tail
from einstein_window import wave_bound


class LocalWave(unittest.TestCase):
    def setUp(self):
        self.saved = ctx.prec
        ctx.dps = 65

    def tearDown(self):
        ctx.prec = self.saved

    def test_energy(self):
        for k in (1, 5999, 6931, 7499, 9499):
            h, v = R(2).log(), (R(k)+R('.5'))/10000
            ref = (density(1, (h+v).cosh()) + density(1, (h-v).cosh())
                   - density(2, 2*v.cosh()))
            self.assertTrue(band(k, k+1).contains(ref))

    def test_bounds(self):
        self.assertLess(tail(), R('1e-293'))
        # Regression at the first bin only. The proof is uniform above it.
        s = (R(40)/START).sqrt()
        self.assertLess(wave_bound(R.pi()/2-s).log(), 40/s)
        first, second, third = checks()
        self.assertTrue(R('2.45e12') < first[0] < first[1] < R('2.54e12'))
        self.assertTrue(R('3.11e15') < second[0] < second[1] < R('4.75e15'))
        self.assertIsNone(third[1])
        self.assertGreater((third[0]-first[1])/2, R('1.81e16'))
        # At 0.95 the spin-two gap no longer removes the unknown positive part.
        self.assertGreater(2*R('.95').cosh(), R(11)/4)
        with self.assertRaises(ValueError):
            band(9500, 9600)

"""Fast E55 checks. Run scripts/einstein_mixed_integer.py for the full replay."""
import sys
from pathlib import Path
import unittest
from flint import arb as R, arb_poly as P, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_mixed as mixed
import einstein_mixed_integer as controls
from einstein_hierarchy import jets
from einstein_common import T


class Mixed(unittest.TestCase):
    def setUp(self):
        self.old = ctx.prec
        ctx.dps = 160

    def tearDown(self):
        ctx.prec = self.old

    def test_angle_and_slope(self):
        for j in (0, 1, 2, -3):
            for k, (v, d) in enumerate(mixed.harmonics(R(4), j, 12)):
                f = mixed.fixed([P([])]*k+[P([1])], j)
                self.assertTrue(v.overlaps(f(4)))
                self.assertTrue(d.overlaps(f.derivative()(4)))
            self.assertEqual(mixed.harmonics(R(4), j, 1)[1][0], 16-2*j*j)

    def test_thermal_row(self):
        rows = mixed.low(25)
        self.assertEqual(len(rows), 91)
        for t, j in ((R(3), 2), (-mixed.SHIFT+1, 1)):
            w = (-2*R.pi()*(t+mixed.SHIFT)).exp()
            self.assertLess(abs(w*rows[12][1](t)-sum(jets(t, j, 25)[-26:])), R('1e-105'))
            self.assertTrue(rows[-1][1](t).overlaps(49-4*R.pi()*t))

    def test_angular_interior(self):
        # t^4 (z^2-0.4) has positive endpoint values and is negative at z=0.
        with self.assertRaises(ArithmeticError):
            mixed.tail([T**4*R('0.1'), P([]), P([R('0.5')])], [])
        self.assertGreater(mixed.tail([T**4, P([]), P([R('0.5')])], []), 0)

    def test_obstruction_and_domain(self):
        for n in (88, 89, 90):
            src = controls.packet(n)
            v, err, allowed = controls.challenge(controls.domain(src, n))
            self.assertGreater(v-err, R('4.6e20'))
            self.assertLess(allowed, 677000)
            src[1][2] += 1
            with self.assertRaises(ValueError):
                controls.domain(src, n)
        src = controls.packet(88)
        src[2][0] = '3'
        with self.assertRaises(ValueError):
            controls.domain(src, 88)

    def test_path(self):
        a, b, c = controls.replay(controls.packet(90))
        self.assertTrue(a < 3e-10 and b < 6e-11 and c > 2e26)

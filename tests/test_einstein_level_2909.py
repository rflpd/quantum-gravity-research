"""Checks for the type II comparison at zero antisymmetric field."""
from itertools import product
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from einstein_level_2909 import enumerate_states, signature


class TorusPair(unittest.TestCase):
    def test_spectrum(self):
        raw_p, plus, wp = enumerate_states(1)
        raw_m, minus, wm = enumerate_states(-1)
        self.assertEqual(raw_p, raw_m)
        self.assertEqual(raw_p[316], 8)
        self.assertEqual((plus[316], minus[316]), (0, 8))
        self.assertEqual([n for n in range(305) if plus[n] != minus[n]], [304])
        self.assertEqual((plus[304], minus[304]), (24, 20))
        self.assertEqual(wp, [])
        expected = {(x, (0, 0, 0, w), 0, 1) for s, w, b in
                    product((-1, 1), (-1, 1), (0, 1))
                    for x in [(s, -b*s, -s, 0)]}
        self.assertCountEqual(wm, expected)
        for counts in plus, minus:
            self.assertEqual((counts[308], counts[324]), (4, 84))
            self.assertLessEqual({m for m in counts if 308 < m < 324}, {316})
        self.assertLess(308*101, 312*100)
        self.assertLess(312*101, 316*100)
        self.assertLess(316*101, 320*100)
        self.assertLess(320*101, 324*100)

    def test_generic_witness(self):
        for sign in (1, -1):
            xs = signature(sign, (4, 2, 0, 2))
            ws = signature(sign, (1, 1, 1, 3))
            self.assertEqual((len(xs), len(ws)), (2, 2))
            dots = {abs(sum(i*j for i, j in zip(x, w))) for x in xs for w in ws}
            self.assertEqual(dots, {0} if sign == 1 else {1})

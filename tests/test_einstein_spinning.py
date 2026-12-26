"""E54. Challenge the sign proof, endpoint convention and integer controls."""
import json
import sys
import unittest
from pathlib import Path

from flint import arb as R, arb_poly as P, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import einstein_spinning as spin
import einstein_spinning_integer as integer


class Spinning(unittest.TestCase):
    def setUp(self):
        self.old = ctx.prec
        ctx.dps = 1200

    def tearDown(self):
        ctx.prec = self.old

    def test_signs_and_count(self):
        data = json.loads(spin.SOURCE.read_text())
        coeff = list(map(spin.decimal, data['coefficients']))
        rows = spin.basis(data['released'])
        self.assertEqual(len(rows), 24)
        V, costs, required = spin.verify(rows, coeff)
        self.assertTrue(R('8.64131e-5') < V < R('8.64132e-5'))
        for cost, floor in zip(costs, (1982981509786017906, 1263063020364338623), strict=True):
            self.assertTrue(floor < required/cost < floor+1)
        with self.assertRaisesRegex(ArithmeticError, 'vacuum'):
            spin.verify(rows, [-c for c in coeff])
        with self.assertRaises(ArithmeticError):
            spin.verify(rows, [c if m != 4 else R(0)
                               for c, (m, _, _, _) in zip(coeff, rows, strict=True)])

    def test_separation_of_controls(self):
        w6, w7, miss6, miss7 = spin.controls()
        self.assertTrue(min(w6+w7) > 0)
        self.assertTrue(-753 < miss6 < -752 and 32217 < miss7 < 32218)
        with self.assertRaises(ValueError):
            spin.solve_control([], [(spin.GAP, 1)])

    def test_missing_interior_spin(self):
        # A positive quartic at both spin endpoints can fail inside.
        self.assertTrue(spin.angle(4, 5, 0) > 0 and spin.angle(4, 5, 5) > 0)
        self.assertLess(spin.angle(4, 5, -3), 0)
        with self.assertRaises(ArithmeticError):
            spin.exterior(P([1]), P([]), P([1]))

    def test_integer_controls(self):
        checks = integer.check()
        for j, (boxes, size, miss) in enumerate(checks, 1):
            self.assertEqual([k for t, k, n in boxes if t < 3], [0, j])
            self.assertTrue(size < R('1e-200') and miss < -39)
            self.assertTrue(all((not k or n%2 == 0) and n > 0 for t, k, n in boxes))
            with self.assertRaises(ValueError):
                integer.certify([], boxes[:1]+[(spin.GAP, j, 1)]+boxes[2:])

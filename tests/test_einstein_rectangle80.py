"""End-to-end and negative controls for the public rectangle example."""
from fractions import Fraction
import json
from pathlib import Path
import sys
import tempfile
import unittest

from flint import arb as R, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import einstein_rectangle80 as cert


class Rectangle80(unittest.TestCase):
    def test_grid_and_heat(self):
        with ctx.workdps(150):
            rows = cert.load()
            self.assertLess(cert.heat(rows), R('.276'))
            maximum, holdout, signed = cert.grid(rows)
            self.assertTrue(R('4.74e-41') < maximum < R('4.75e-41'))
            self.assertGreater(holdout, R('1.68e-41'))
            self.assertLess(signed, R('-.02797'))
            self.assertLess(cert.rectangle_limit(), Fraction('8.16e-39'))

    def test_excluded_neighborhood(self):
        with ctx.workdps(150):
            rows = cert.load()
            for radius in (R(0), R(1)/10**9):
                *_, margin = cert.obstruction(rows, radius)
                self.assertGreater(margin, R('5e86'))

    def test_bad_populations(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/'bad.json'
            for field, value, reason in [(0, '0', 'support'), (1, 1000, 'support'),
                                         (2, '1', 'pairing'), (2, '0', 'pairing')]:
                entries = json.loads(cert.FILE.read_text())
                row = next(v for v in entries if v[1])
                row[field] = value
                path.write_text(json.dumps(entries))
                with ctx.workdps(150), self.assertRaisesRegex(ArithmeticError, reason):
                    cert.load(path)

    def test_empty_square_cannot_certify(self):
        with tempfile.TemporaryDirectory() as tmp, ctx.workdps(90):
            path = Path(tmp)/'zero.json'
            path.write_text(json.dumps([0]*29))
            with self.assertRaisesRegex(ArithmeticError, 'no strict obstruction'):
                cert.obstruction(cert.load(), R(0), path)


if __name__ == '__main__':
    unittest.main()

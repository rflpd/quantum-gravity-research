"""E91. Independent reference, normalization and sensitivity."""
from pathlib import Path
import sys
import unittest

from flint import arb as R, ctx

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import einstein_scalar_reference as ref


class Reference(unittest.TestCase):
    def setUp(self):
        self.saved = ctx.prec
        ctx.dps = 410

    def tearDown(self):
        ctx.prec = self.saved

    def test_first_coefficient(self):
        c, _ = next(ref.coefficients(1))
        slope = 68*R.pi()**2*(R(2).zeta()-1)/R(3).zeta()
        self.assertLess(abs(2*R.pi()*c-slope), R('1e-390'))

    def test_independent_integral_and_ambiguity(self):
        report = (ROOT/'scripts/review/e91/verdict.txt').read_text()
        check = R(next(line[10:] for line in report.splitlines()
                       if line.startswith('certified ')))
        value = ref.evaluate()
        self.assertTrue(value.contains(check))
        self.assertLess(abs(value.mid()-check), R('1e-21'))
        self.assertLess(value.rad(), R('2.38e-8'))
        scaled, cold = ref.ambiguity(value)
        self.assertLess(scaled, R('.4'))
        self.assertLess(cold, R('.3'))

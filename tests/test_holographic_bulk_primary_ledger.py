import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_primary_ledger as subject


class PrimaryLedgerTests(unittest.TestCase):
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            subject.energy(last=-1)
        with self.assertRaises(ValueError):
            subject.modular_factor(0.)

    def test_energy_derivative(self):
        e = subject.energy()
        step = 1e-4
        numerical = (subject.energy(3.+step)['energy']-subject.energy(3.-step)['energy'])/(2*step)
        self.assertLess(abs(numerical/e['derivative']-1), 1e-6)

    def test_factor_and_accounting(self):
        report = subject.make_report()
        self.assertTrue(report['all_gates_pass'])
        t = report['conditional_targets']
        self.assertAlmostEqual(t['S1'], t['K1']-t['Q1'])
        self.assertFalse(report['scope']['independent_missing_matter_calculation'])
        self.assertEqual(t['dimension_shift'], -4.5)


if __name__ == '__main__':
    unittest.main()

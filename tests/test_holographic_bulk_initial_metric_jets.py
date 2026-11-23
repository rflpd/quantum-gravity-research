import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_initial_metric_jets as jets


class InitialMetricJetTests(unittest.TestCase):
    def test_each_nonzero_component_checked(self):
        self.assertFalse(jets.qualifies([0., 1e-6, 0., 0.], [100., .001, 100., 1.], False))
        self.assertTrue(jets.qualifies([1e-8, 1e-9, 1e-8, 1e-9], [1., .1, 1., .1], False))

    def test_zero_components_use_absolute_gate(self):
        self.assertTrue(jets.qualifies([0., 1e-9, 0., 1e-9], [1., 0., 1., 0.], True))
        self.assertFalse(jets.qualifies([0., 1e-7, 0., 0.], [1., 0., 1., 0.], True))

    def test_worker_guard(self):
        with self.assertRaises(ValueError):
            jets.make_report(0)


if __name__ == '__main__':
    unittest.main()

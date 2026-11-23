import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from pulsar_sep_orbit_audit import audit


class OrbitDiagnosticTest(unittest.TestCase):
    def test_frozen_capture_and_scope(self):
        result = audit()
        self.assertEqual(result['epochs'], 16)
        self.assertTrue(result['baseline_bytes_identical'])
        self.assertTrue(result['shared_force_law'])
        self.assertFalse(result['global_orbit_error_bound'])
        self.assertFalse(result['physical_model_validated'])


if __name__ == '__main__':
    unittest.main()

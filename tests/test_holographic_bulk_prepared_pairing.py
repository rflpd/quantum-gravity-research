import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_prepared_pairing as pairing


class PreparedPairingTests(unittest.TestCase):
    def test_existing_source_jets(self):
        for row in pairing.controls():
            for name, value in row.items():
                if name != 'point':
                    self.assertLess(value, 1e-9, (row['point'], name))

    def test_current_and_codazzi(self):
        row = pairing.local(np.array([.8, 1.]), np.array([1.9, 2.1]))
        for name, value in row['residuals'].items():
            self.assertLess(value, 1e-9, name)
        self.assertGreater(np.linalg.norm(row['density']), 1e-12)

    def test_independent_third_derivatives(self):
        for row in pairing.third_controls():
            self.assertLess(row['relative_error'], 1e-7, row)

    def test_probe_support(self):
        z, x = np.array([.7, .7, 1.4]), np.array([0., 4., 2.])
        for value in pairing.probe_jets(z, x):
            np.testing.assert_array_equal(value, np.zeros_like(value))
        np.testing.assert_array_equal(pairing.flux(z, x, 256, 64), np.zeros((3, 3)))

    def test_geometry_rejects_invalid_depth(self):
        for function in (pairing.prepared_jets, pairing.probe_jets):
            with self.assertRaises(ValueError):
                function(np.asarray(0.), np.asarray(1.))


if __name__ == '__main__':
    unittest.main()

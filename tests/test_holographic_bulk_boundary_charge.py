import sys
from pathlib import Path
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_boundary_charge import gravity_checks,gap_heat_variation,matrix_control


class BoundaryChargeTests(unittest.TestCase):
    def test_gravity_dictionary(self):
        self.assertTrue(all(gravity_checks().values()))

    def test_cap_gap_does_not_localize_heat(self):
        result = gap_heat_variation(64)
        self.assertLess(result['response'],0)
        self.assertGreater(result['minimum_distance_squared'],result['two_heat_time'])

    def test_metric_variation(self):
        result = matrix_control()
        self.assertLess(result['relative_error'],2e-6)
        self.assertLess(result['cap_diagonal'],0)


if __name__ == '__main__':
    unittest.main()

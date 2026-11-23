import sys
from pathlib import Path
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_inner_chart import current_checks,inversion_data


class InnerChartTests(unittest.TestCase):
    def test_full_hamiltonian_current(self):
        self.assertTrue(all(current_checks().values()))

    def test_inversion_and_mass_control(self):
        checks,_ = inversion_data()
        self.assertTrue(all(checks.values()))


if __name__ == '__main__':
    unittest.main()

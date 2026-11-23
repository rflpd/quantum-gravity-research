from pathlib import Path
import sys
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import scalar_stress_wick_control as wick


class WickTests(unittest.TestCase):
    def test_input_hash(self):
        with patch.object(wick,'sha',return_value='changed'):
            with self.assertRaises(ValueError):
                wick.load_input()

    def test_one_angular_sector_projects_to_zero(self):
        data = wick.load_input()
        value,_ = wick.wick(data['samples'],8,'unruh_horizon',6,selected={(1,0)})
        self.assertLess(abs(value),1e-24)


if __name__=='__main__':
    unittest.main()

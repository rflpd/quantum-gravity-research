import sys
from pathlib import Path
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_charge_transfer import checks


class CapChargeTransferTests(unittest.TestCase):
    def test_full_current_and_control(self):
        self.assertTrue(all(checks().values()))


if __name__ == '__main__':
    unittest.main()

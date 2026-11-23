import sys
from pathlib import Path
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_log_replica import checks


class LogReplicaTests(unittest.TestCase):
    def test_cancellation_and_negative_controls(self):
        self.assertTrue(all(checks().values()))


if __name__ == '__main__':
    unittest.main()

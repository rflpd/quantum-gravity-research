import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_unprojected_ward as ward


class RefinedWardTests(unittest.TestCase):
    def test_resolved_ward_identity(self):
        result = ward.pairing(128, 512)
        self.assertLess(result['relative_error'], 1e-7)
        self.assertGreater(result['source_pairing'], 1e-8)

    def test_known_coarse_failure(self):
        result = ward.pairing(64, 512)
        self.assertGreater(result['relative_error'], 1e-7)


if __name__ == '__main__':
    unittest.main()

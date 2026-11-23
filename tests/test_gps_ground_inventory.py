import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from gps_ground_inventory import inventory


HEADER = ['3.00 RINEX VERSION / TYPE', 'GPS TIME SYSTEM ID', 'END OF HEADER']


class GroundInventoryTests(unittest.TestCase):
    def test_rollover_and_unparsed_values(self):
        _, stations = inventory(HEADER + [
            'AR HOB2 2024 2 4 0 0 0 2 UNREAD UNREAD',
            'AR HOB2 2024 2 5 0 0 0 2 UNREAD UNREAD'])
        self.assertEqual(stations['HOB2']['records'], 2)
        self.assertNotIn(86400, stations['HOB2']['missing_seconds'])
        self.assertEqual(stations['HOB2']['off_grid_seconds'], [])

    def test_duplicate_and_offgrid_not_complete(self):
        row = 'AR HOB2 2024 2 4 0 0 1 2 UNREAD UNREAD'
        _, stations = inventory(HEADER + [row, row])
        self.assertEqual(stations['HOB2']['duplicate_epochs'], {'1': 2})
        self.assertEqual(stations['HOB2']['off_grid_seconds'], [1])
        self.assertFalse(stations['HOB2']['complete_exact_grid'])

    def test_full_grid(self):
        from datetime import datetime, timedelta
        rows = []
        for tick in range(0, 86401, 30):
            t = datetime(2024, 2, 4) + timedelta(seconds=tick)
            rows.append('AR HOB2 ' + t.strftime('%Y %m %d %H %M %S') + ' 2 UNREAD UNREAD')
        _, stations = inventory(HEADER + rows)
        self.assertTrue(stations['HOB2']['complete_exact_grid'])
        self.assertNotIn('USN7', stations)


if __name__ == '__main__':
    unittest.main()

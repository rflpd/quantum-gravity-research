import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from pulsar_sep_boost155_source import Checksums, SHA
from pulsar_sep_boost155_audit import audit


class Boost155Test(unittest.TestCase):
    def test_publisher_checksum_parser(self):
        parser = Checksums()
        parser.feed('<input aria-label="unrelated" value="bad">'
                    '<input aria-label="SHA256 checksum for boost_1_55_0.tar.bz2" value="' + SHA + '">')
        self.assertEqual(parser.values, [SHA])

    def test_frozen_release_control(self):
        result = audit()
        self.assertGreater(result['verified_boost_headers_consumed'], 0)
        self.assertTrue(result['bat_coordinates_unchanged'])
        self.assertFalse(result['full_publication_environment_reproduced'])
        self.assertFalse(result['discovery'])


if __name__ == '__main__':
    unittest.main()

import unittest
from unittest.mock import patch
from scripts.epta_remote_inventory import RangeReader


class Response:
    def __init__(self, status, content_range, data):
        self.status, self.headers, self.data = status, {'Content-Range': content_range}, data
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return False
    def read(self, n):
        return self.data[:n]


class RangeTests(unittest.TestCase):
    def test_valid_range(self):
        reader = RangeReader('https://example.test/zip', 100)
        reader.seek(-4, 2)
        with patch('urllib.request.urlopen', return_value=Response(206, 'bytes 96-99/100', b'abcd')):
            self.assertEqual(reader.read(), b'abcd')
        self.assertEqual(reader.transferred, 4)
        self.assertEqual(reader.read(), b'')

    def test_reject_full_download(self):
        reader = RangeReader('https://example.test/zip', 100)
        with patch('urllib.request.urlopen', return_value=Response(200, None, b'abc')):
            with self.assertRaises(ValueError):
                reader.read(3)

    def test_reject_wrong_offset(self):
        reader = RangeReader('https://example.test/zip', 100)
        with patch('urllib.request.urlopen', return_value=Response(206, 'bytes 1-3/100', b'abc')):
            with self.assertRaises(ValueError):
                reader.read(3)

    def test_budget_before_network(self):
        reader = RangeReader('https://example.test/zip', 100, budget=2)
        with patch('urllib.request.urlopen') as call:
            with self.assertRaises(ValueError):
                reader.read(3)
            call.assert_not_called()

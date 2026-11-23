"""Offline checks for bounded range validation and the retained pilot evidence."""
import hashlib
import json
import unittest
from gw_range_pilot import check_range, Remote, ROOT, OUT, RAW


class RangeTests(unittest.TestCase):
    def test_valid_range(self):
        check_range(206, 'bytes 0-7/20', '8', 0, 7, 20)

    def test_refuse_full_body(self):
        with self.assertRaises(ValueError):
            check_range(200, None, '20', 0, 7, 20)

    def test_wrong_identity(self):
        for header in ('bytes 0-7/21', 'bytes 1-8/20', 'bytes */20', None):
            with self.assertRaises(ValueError):
                check_range(206, header, '8', 0, 7, 20)

    def test_wrong_length(self):
        with self.assertRaises(ValueError):
            check_range(206, 'bytes 0-7/20', '9', 0, 7, 20)

    def test_cached_seek_read_eof(self):
        with Remote({'bytes': 8}) as remote:
            remote.cache[0] = b'abcdefgh'
            remote.seek(2)
            buf = bytearray(3)
            self.assertEqual(remote.readinto(buf), 3)
            self.assertEqual(buf, b'cde')
            remote.seek(-1, 2)
            self.assertEqual(remote.readinto(buf), 1)
            self.assertEqual(remote.readinto(buf), 0)
            self.assertEqual(remote.attempts, [])

    def test_retained_evidence(self):
        result = json.loads((OUT/'result.json').read_text())
        trace = json.loads((OUT/'transport.json').read_text())
        self.assertEqual(result['status'], 'STOPPED_ACCESS_GATE')
        self.assertEqual(len(trace['attempts']), 1)
        self.assertEqual(trace['attempts'][0]['status'], 206)
        headers = {k.lower():v for k,v in trace['attempts'][0]['headers'].items()}
        self.assertNotIn('etag', headers)
        self.assertEqual(trace['blocks'], [])
        self.assertEqual(list(RAW.iterdir()), [])
        self.assertFalse(result['full_container_checksum_verified'])
        self.assertEqual(result['script_sha256'], hashlib.sha256(
            (ROOT/'scripts/gw_range_pilot.py').read_bytes()).hexdigest())
        self.assertEqual(result['manifest_sha256'], hashlib.sha256(
            (ROOT/'data/derived/gw-input-audit-v1/manifest.json').read_bytes()).hexdigest())


if __name__ == '__main__':
    unittest.main()

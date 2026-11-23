import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from pulsar_sep_tempo_verify import canonical, git_hash, verify


class SourceVerification(unittest.TestCase):
    def test_exact_and_ident(self):
        raw = b'// $Id$\r\nint x;\n'
        expected = dict(size=len(raw), sha=git_hash(raw))
        expanded = raw.replace(b'$Id$', ('$Id: '+expected['sha']+' $').encode())
        self.assertEqual(canonical('a.C', raw, expected), (raw, 0))
        self.assertEqual(canonical('a.C', expanded, expected), (raw, 1))
        with self.assertRaises(ValueError):
            canonical('a.txt', expanded, expected)
        with self.assertRaises(ValueError):
            canonical('a.C', expanded.replace(b'int x', b'int y'), expected)
        with self.assertRaises(ValueError):
            canonical('a.C', expanded.replace(expected['sha'].encode(), b'0'*40), expected)

    def test_retained_archive(self):
        result = verify()
        self.assertEqual(len(result['members']), 828)
        self.assertTrue(result['all_canonical_blob_contents_verified'])
        self.assertFalse(result['extracted_or_executed'])


if __name__ == '__main__':
    unittest.main()

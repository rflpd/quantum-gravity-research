import hashlib
import io
import json
import tarfile
import unittest

from scripts import pulsar_sep_inventory as inventory
from scripts import pulsar_sep_rows as rows


class PulsarInventoryTest(unittest.TestCase):
    def test_source_integrity(self):
        receipt = json.loads(inventory.RESULT.read_text())
        metadata = json.loads((inventory.OUT/'record.json').read_text())
        publisher = {f['key']: f for f in metadata['files']}
        self.assertEqual(receipt['record_id'], 13899771)
        self.assertEqual(receipt['retained_source_bytes'], 500376)
        for item in receipt['acquired']:
            path = inventory.ROOT/item['path']
            blob = path.read_bytes()
            self.assertEqual(len(blob), item['bytes'])
            self.assertEqual(hashlib.sha256(blob).hexdigest(), item['sha256'])
            if item['publisher_checksum']:
                self.assertEqual(publisher[path.name]['checksum'], item['publisher_checksum'])
                self.assertEqual(publisher[path.name]['size'], len(blob))
                algorithm, expected = item['publisher_checksum'].split(':')
                self.assertEqual(hashlib.new(algorithm, blob).hexdigest(), expected)
        self.assertEqual(inventory.members(rows.ARCHIVE.read_bytes()), receipt['members'])
        self.assertEqual(hashlib.sha256((inventory.ROOT/'scripts/pulsar_sep_inventory.py').read_bytes()).hexdigest(), receipt['source_sha256'])
        self.assertEqual(hashlib.sha256((inventory.ROOT/'docs/pulsar_sep_selection_scope_20260924.md').read_bytes()).hexdigest(), receipt['scope_sha256'])

    def test_rows_replay(self):
        saved = json.loads(rows.OUTPUT.read_text())
        result = rows.audit(rows.ARCHIVE.read_bytes())
        self.assertEqual(result, {k: v for k, v in saved.items() if k != 'hashes'})
        for path, sha in saved['hashes'].items():
            self.assertEqual(hashlib.sha256((rows.ROOT/path).read_bytes()).hexdigest(), sha)
        self.assertTrue(result['exact_interval_mask'])
        self.assertTrue(result['clipped_subset'])
        self.assertTrue(result['matches_published_active_count'])
        self.assertEqual(result['removed_active_rows'], 1060)
        self.assertTrue(all(f['duplicate_rows'] == 0 for f in result['files'].values()))

    def test_row_schema_and_comments(self):
        row = 'obs 1400 59000.123456789123456 2 ncyobs -i NUPPI -r ROACH -gof 1 -tobs 1200 -bw 128'
        parsed, comments = rows.parse('FORMAT 1\n# '+row+'\n'+row)
        self.assertEqual(len(parsed), 1)
        self.assertEqual(comments, 1)
        self.assertEqual(str(parsed[0]['mjd']), '59000.123456789123456')
        for text in (row, 'FORMAT 1\nJUMP', 'FORMAT 1\n'+row.replace(' 2 ncyobs', ' nan ncyobs')):
            with self.assertRaises(ValueError):
                rows.parse(text)

    def test_unsafe_archive_rejected(self):
        for name, kind in (('../escape', tarfile.REGTYPE), ('link', tarfile.SYMTYPE)):
            buf = io.BytesIO()
            with tarfile.open(fileobj=buf, mode='w:bz2') as archive:
                member = tarfile.TarInfo(name)
                member.type = kind
                member.linkname = '/tmp/target'
                archive.addfile(member)
            with self.assertRaises(ValueError):
                inventory.members(buf.getvalue())


if __name__ == '__main__':
    unittest.main()

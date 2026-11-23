import json
import sys
import unittest
from pathlib import Path
from astropy.io import fits

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from pulsar_sep_stage import ROOT, digest
from retire_jades1175619_frames import OUT, NAMES


class RetiredFramesTest(unittest.TestCase):
    def test_retirement_evidence(self):
        receipt = json.loads((OUT / 'retirement.json').read_text())
        completed = json.loads((OUT / 'completed.json').read_text())
        events = [json.loads(line) for line in (OUT / 'deletion_events.jsonl').read_text().splitlines()]
        self.assertEqual(completed['deleted_files'], 3)
        self.assertEqual({Path(r['path']).name for r in receipt['files']}, set(NAMES))
        self.assertEqual({r['path'] for r in events}, {r['path'] for r in receipt['files']})
        for name, sha in receipt['kept_evidence'].items():
            path = ROOT / name
            if name == 'docs/jades_1175619_candidate_note.md':
                path = OUT / 'candidate_note_before_retirement.md'
            self.assertEqual(digest(path), sha)
        for record in receipt['files']:
            self.assertFalse((ROOT / record['path']).exists())
            self.assertEqual(len(record['sha256']), 64)
            self.assertTrue(record['restore_command'].startswith('curl --fail --location'))
            path = ROOT / record['cutout']
            self.assertEqual(digest(path), record['cutout_sha256'])
            with fits.open(path) as hdus:
                self.assertIn('SCI', hdus)
                for hdu in hdus:
                    self.assertEqual(hdu.verify_checksum(), 1)
                    self.assertEqual(hdu.verify_datasum(), 1)


if __name__ == '__main__':
    unittest.main()

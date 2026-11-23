"""Previously committed groups must not become silently pending work."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

import mpmath as mp
from scripts import allfield_grouped_history as history
from tests.test_allfield_integrated_matrix import fixture
from tests.test_allfield_grouped_matrix import result


class HistoryTest(unittest.TestCase):
    def test_missing_committed_group_and_prefix_corruption(self):
        with mp.workdps(60), tempfile.TemporaryDirectory() as name:
            directory = Path(name)
            layout, rows, _, _ = fixture()
            groups = history.grouped.groups(layout, rows[:698])
            pinned = {'groups': groups, 'baseline_count': 698}
            (directory/'manifest.json').write_text(json.dumps(pinned))
            (directory/'batches').mkdir()
            lookup = {r['spec']['id']: r for r in rows}
            digests = {}
            for g in groups:
                value = result(g, lookup)
                path = directory/f'group-{g["id"]:04d}.json'
                history.grouped.atomic(path, {'result': value, 'sha256': history.grouped.matrix.digest(value)})
                digests[str(g['id'])] = hashlib.sha256(path.read_bytes()).hexdigest()
            batch = {'prefix_digests': {}, 'group_digests': digests, 'new_ids': [0, 1],
                     'groups_before': 0, 'groups_after': 2, 'entries': 700}
            journal = directory/'batches/1.json'
            journal.write_text(json.dumps(batch))
            self.assertTrue(history.audit(directory)['pass'])
            missing = directory/'group-0000.json'
            saved = missing.read_bytes()
            missing.unlink()
            with self.assertRaisesRegex(ValueError, 'missing or changed'):
                history.audit(directory)
            missing.write_bytes(saved)
            bad = deepcopy(batch)
            bad['new_ids'] = [0, 0]
            journal.write_text(json.dumps(bad))
            with self.assertRaisesRegex(ValueError, 'coverage mismatch'):
                history.audit(directory)
            journal.unlink()
            self.assertEqual(history.audit(directory)['unjournaled_groups'], ['0', '1'])

    def test_saved_history(self):
        if not history.OUTPUT.exists():
            self.skipTest('History receipt not written yet')
        receipt = json.loads(history.OUTPUT.read_text())
        self.assertEqual(history.audit(history.grouped.DIRECTORY), receipt['audit'])
        self.assertEqual(receipt['runner_sha256'], hashlib.sha256((history.grouped.ROOT/'scripts/allfield_grouped_history.py').read_bytes()).hexdigest())


if __name__ == '__main__':
    unittest.main()

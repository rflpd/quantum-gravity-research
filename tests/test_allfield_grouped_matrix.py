"""Grouped persistence, resume, failure controls and scientific gate replay."""
from copy import deepcopy
import fcntl
import hashlib
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import mpmath as mp
from scripts import allfield_grouped_matrix as run
from tests.test_allfield_integrated_matrix import fixture


def result(group, lookup):
    rows = [{k: lookup[s['id']][k] for k in ('spec', 'value')} for s in group['specs']]
    spec = group['specs'][0]
    value = {'id': group['id'], 'rows': rows, 'seconds': 1.0,
             'projection_calls': 3 if spec['i'] == spec['j'] else 4}
    if group['id'] % 50 == 0:
        ref = lookup[group['specs'][-1]['id']]
        value['scalar_reference'] = ref
        value['comparison'] = run.vector.summarize([{'rows': [rows[-1]]}], {ref['spec']['id']: ref}, [[ref['spec']]])
    return value


class GroupedMatrixTest(unittest.TestCase):
    def test_atomic_publication_and_validation(self):
        with mp.workdps(60), tempfile.TemporaryDirectory() as name:
            directory = Path(name)
            layout, rows, _, _ = fixture()
            planned = run.groups(layout, rows[:350])
            lookup = {r['spec']['id']: r for r in rows}
            value = result(planned[0], lookup)
            path = directory/'group-0000.json'
            record = {'result': value, 'sha256': run.matrix.digest(value)}
            run.atomic(path, record)
            original = path.read_bytes()
            self.assertEqual(run.read_groups(directory, planned)[0][0], value)
            with self.assertRaises(FileExistsError):
                run.atomic(path, record)
            self.assertEqual(path.read_bytes(), original)
            self.assertEqual(len(list(directory.glob('.pending-*'))), 1)
            for change in ('duplicate', 'nan', 'count', 'checksum', 'truncated'):
                bad = deepcopy(value)
                if change == 'duplicate':
                    bad['rows'].append(bad['rows'][0])
                elif change == 'nan':
                    bad['rows'][0]['value'] = ['nan', '0']
                elif change == 'count':
                    bad['projection_calls'] = 99
                record = {'result': bad, 'sha256': run.matrix.digest(bad)}
                if change == 'checksum':
                    record['sha256'] = 'wrong'
                path.write_text(json.dumps(record) if change != 'truncated' else '{')
                with self.assertRaises(ValueError):
                    run.read_groups(directory, planned)
            bad = deepcopy(value)
            bad['rows'][-1]['value'] = ['100', '0']
            with self.assertRaisesRegex(ValueError, 'decision mismatch'):
                run.validate_result(bad, planned[0])
            ref = bad['scalar_reference']
            bad['comparison'] = run.vector.summarize([{'rows': [bad['rows'][-1]]}], {ref['spec']['id']: ref}, [[ref['spec']]])
            self.assertFalse(run.validate_result(bad, planned[0]))

    def test_synthetic_resume_full_assembly_and_lock(self):
        with mp.workdps(60), tempfile.TemporaryDirectory() as name:
            root = Path(name)
            directory = root/'run'
            layout, rows, prior, _ = fixture()
            baseline = rows[:350]
            planned = run.groups(layout, baseline)
            pinned = {'design': layout, 'groups': planned, 'hashes': {},
                      'baseline_count': len(baseline), 'baseline_sha256': run.matrix.digest(baseline),
                      'task_count': len(rows)}
            previous = root/'prior.json'
            previous.write_text(json.dumps(prior))
            lookup = {r['spec']['id']: r for r in rows}
            class Pool:
                def __enter__(self):
                    return self
                def __exit__(self, *args):
                    return False
                def imap_unordered(self, function, jobs):
                    return iter(result(g, lookup) for g, _ in jobs)
            with patch.object(run.matrix.lag, 'OUTPUT', previous), \
                    patch.object(run, 'get_context', return_value=SimpleNamespace(Pool=lambda count: Pool())):
                first = run.run(directory, pinned, baseline, 1, 30)
                self.assertEqual(first['groups_after'], 1)
                self.assertFalse(first['complete'])
                prefix = (directory/'group-0000.json').read_bytes()
                with (directory/'run.lock').open('a') as lock:
                    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    with self.assertRaises(BlockingIOError):
                        run.run(directory, pinned, baseline, 1, 30)
                bad = dict(pinned, task_count=999)
                with self.assertRaisesRegex(ValueError, 'manifest mismatch'):
                    run.run(directory, bad, baseline, 1, 30)
                baseline_path = directory/'baseline.json'
                original = baseline_path.read_bytes()
                baseline_path.write_text('{}')
                with self.assertRaisesRegex(ValueError, 'Imported baseline'):
                    run.run(directory, pinned, baseline, 1, 30)
                baseline_path.write_bytes(original)
                # Missing summaries do not discard committed groups after a crash.
                for path in (directory/'batches').iterdir():
                    path.unlink()
                second = run.run(directory, pinned, baseline, 1000, 30)
                self.assertTrue(second['complete'])
                self.assertEqual((directory/'group-0000.json').read_bytes(), prefix)
                self.assertTrue(json.loads((directory/'checks.json').read_text())['checks']['pass'])
                with self.assertRaises(FileExistsError):
                    run.run(directory, pinned, baseline, 1, 30)

    def test_frozen_design(self):
        pinned, baseline = run.frozen()
        self.assertEqual(len(baseline), 3500)
        self.assertEqual(len(pinned['groups']), 350)
        self.assertEqual({len(g['specs']) for g in pinned['groups']}, {22})
        all_ids = [r['spec']['id'] for r in baseline] + [s['id'] for g in pinned['groups'] for s in g['specs']]
        self.assertEqual(sorted(all_ids), list(range(11200)))

    def test_changed_source_and_missing_manifest_rejected(self):
        with mp.workdps(60), tempfile.TemporaryDirectory() as name:
            root = Path(name)
            layout, rows, _, _ = fixture()
            baseline = rows[:350]
            source = root/'source.txt'
            source.write_text('original')
            pinned = {'design': layout, 'groups': run.groups(layout, baseline),
                      'hashes': {str(source): hashlib.sha256(source.read_bytes()).hexdigest()},
                      'baseline_count': len(baseline), 'baseline_sha256': run.matrix.digest(baseline),
                      'task_count': len(rows)}
            source.write_text('changed')
            with self.assertRaisesRegex(ValueError, 'Frozen source changed'):
                run.run(root/'changed', pinned, baseline, 1, 30)
            orphaned = root/'orphaned'
            orphaned.mkdir()
            (orphaned/'baseline.json').write_text('{}')
            with self.assertRaisesRegex(ValueError, 'Data without manifest'):
                run.run(orphaned, pinned, baseline, 1, 30)

    def test_saved_production_resume(self):
        if not (run.DIRECTORY/'manifest.json').exists():
            self.skipTest('Production has not started')
        pinned, baseline = run.frozen()
        self.assertEqual(json.loads((run.DIRECTORY/'manifest.json').read_text()), pinned)
        self.assertEqual(json.loads((run.DIRECTORY/'baseline.json').read_text())['rows'], baseline)
        results, digests = run.read_groups(run.DIRECTORY, pinned['groups'])
        batches = [json.loads(p.read_text()) for p in sorted((run.DIRECTORY/'batches').glob('*.json'))]
        self.assertGreaterEqual(len(batches), 1)
        for batch in batches:
            self.assertTrue(batch['pass'])
            self.assertEqual(len(batch['group_digests']), batch['groups_after'])
            for idx, value in batch['group_digests'].items():
                self.assertEqual(value, digests[idx])
            self.assertTrue(set(batch['prefix_digests']).isdisjoint(map(str, batch['new_ids'])))
            self.assertEqual(batch['groups_before'], len(batch['prefix_digests']))
            self.assertEqual(set(batch['group_digests']), set(batch['prefix_digests']) | set(map(str, batch['new_ids'])))
            for idx, value in batch['prefix_digests'].items():
                self.assertEqual(digests[idx], value)
        self.assertEqual(batches[-1]['group_digests'], digests)
        checks = run.matrix.node_checks(run.combined(baseline, results), pinned['design'], json.loads(run.matrix.lag.OUTPUT.read_text()))
        self.assertEqual(checks, batches[-1]['node_checks'])
        self.assertTrue(all(c['pass'] for c in checks))
        output = run.DIRECTORY/'checks.json'
        if output.exists():
            receipt = json.loads(output.read_text())
            self.assertEqual(receipt['group_digests'], digests)
            self.assertEqual(receipt['manifest_sha256'], hashlib.sha256((run.DIRECTORY/'manifest.json').read_bytes()).hexdigest())
            self.assertEqual(receipt['baseline_sha256'], hashlib.sha256((run.DIRECTORY/'baseline.json').read_bytes()).hexdigest())
            self.assertEqual(receipt['checks'], run.matrix.summarize(run.combined(baseline, results), pinned['design'], json.loads(run.matrix.lag.OUTPUT.read_text())))
            self.assertTrue(receipt['scalar_checks_pass'])
            self.assertTrue(receipt['checks']['pass'])


if __name__ == '__main__':
    unittest.main()

"""Complete-only assembly and resumable-record integrity tests."""
from copy import deepcopy
import fcntl
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import mpmath as mp
from scripts import allfield_integrated_matrix as matrix


def fixture():
    layout = [{'case': case, 'angular': a, 't': '1', 'weight': '1'}
              for case in ('coarse', 'fine') for a in (0, 1)]
    rows = [{'spec': s, 'value': [str(mp.mpf(1+s['i']+2*s['j'])/100), '0'], 'seconds': 0.0}
            for s in matrix.tasks(layout)]
    base = next(iter(matrix.node_matrices(rows, layout).values()))
    previous = {'rows': [], 'checks': {'probes': []}}
    encode = lambda value: [str(value.real), str(value.imag)]
    for node in layout:
        for k in range(3):
            previous['rows'].append({'spec': {**node, 'k': k},
                                     'value': encode(matrix.contraction(base, k))})
    for k in range(3):
        previous['checks']['probes'].append({'integrals': {case: encode(4*mp.pi*matrix.contraction(base, k))
                                                          for case in ('coarse', 'fine')}})
    return layout, rows, previous, base


class IntegratedMatrixTest(unittest.TestCase):
    def test_actual_design(self):
        layout = matrix.design()
        todo = matrix.tasks(layout)
        self.assertEqual(len(layout), 64)
        self.assertEqual(len(todo), 11200)
        self.assertEqual([s['id'] for s in todo], list(range(11200)))
        self.assertEqual([sum(n['case'] == case for n in layout) for case in ('coarse', 'fine')], [24, 40])
        self.assertTrue(all(not any(matrix.sparsity.rules(s['i'], s['j'])) for s in todo))

    def test_synthetic_resume_complete_assembly_and_failure_controls(self):
        with mp.workdps(60), tempfile.TemporaryDirectory() as directory:
            layout, rows, previous, base = fixture()
            todo = matrix.tasks(layout)
            path = Path(directory)/'checkpoint.jsonl'
            with path.open('x') as stream:
                for row in rows[:32]:
                    matrix.append(stream, {'row': row, 'sha256': matrix.digest(row)})
            prefix = path.read_bytes()
            resumed = matrix.read_rows(path, todo)
            self.assertEqual(resumed, rows[:32])
            with self.assertRaisesRegex(ValueError, 'Incomplete'):
                matrix.assemble(resumed, layout)
            with path.open('a') as stream:
                for row in rows[32:]:
                    matrix.append(stream, {'row': row, 'sha256': matrix.digest(row)})
            self.assertEqual(path.read_bytes()[:len(prefix)], prefix)
            resumed = matrix.read_rows(path, todo)
            self.assertEqual(resumed, rows)
            actual = matrix.assemble(resumed, layout)
            self.assertEqual(actual, matrix.assemble(rows, layout))
            for case in actual:
                self.assertLess(max(abs(v) for v in actual[case]-4*mp.pi*base), mp.mpf('1e-55'))
            self.assertTrue(matrix.summarize(rows, layout, previous)['pass'])
            bad = deepcopy(rows)
            bad[0]['value'] = ['100', '0']
            self.assertFalse(matrix.summarize(bad, layout, previous)['pass'])
            with self.assertRaisesRegex(ValueError, 'coverage'):
                matrix.assemble(rows+[rows[0]], layout)

    def test_corrupt_records_and_exclusive_lock(self):
        with mp.workdps(60), tempfile.TemporaryDirectory() as directory:
            layout, rows, _, _ = fixture()
            todo = matrix.tasks(layout)
            path = Path(directory)/'checkpoint.jsonl'
            record = {'row': rows[0], 'sha256': matrix.digest(rows[0])}
            valid = json.dumps(record)+'\n'
            for data in (valid.rstrip(), valid+valid):
                path.write_text(data)
                with self.assertRaises(ValueError):
                    matrix.read_rows(path, todo)
            bad = deepcopy(record)
            bad['row']['value'] = ['2', '0']
            path.write_text(json.dumps(bad)+'\n')
            with self.assertRaisesRegex(ValueError, 'checksum'):
                matrix.read_rows(path, todo)
            for value in ('nan', 'inf'):
                bad = deepcopy(record)
                bad['row']['value'] = [value, '0']
                bad['sha256'] = matrix.digest(bad['row'])
                path.write_text(json.dumps(bad)+'\n')
                with self.assertRaisesRegex(ValueError, 'Nonfinite'):
                    matrix.read_rows(path, todo)
            bad = deepcopy(record)
            bad['row']['spec']['i'] = 999
            bad['sha256'] = matrix.digest(bad['row'])
            path.write_text(json.dumps(bad)+'\n')
            with self.assertRaisesRegex(ValueError, 'task mismatch'):
                matrix.read_rows(path, todo)
            lockpath = Path(directory)/'run.lock'
            with lockpath.open('a') as first, lockpath.open('a') as second:
                fcntl.flock(first, fcntl.LOCK_EX | fcntl.LOCK_NB)
                with self.assertRaises(BlockingIOError):
                    fcntl.flock(second, fcntl.LOCK_EX | fcntl.LOCK_NB)

    def test_real_manifest_and_batch_prefixes(self):
        pinned = json.loads(matrix.MANIFEST.read_text())
        self.assertEqual(pinned, matrix.manifest())
        rows = matrix.read_rows(matrix.CHECKPOINT, matrix.tasks(pinned['design']))
        data = matrix.CHECKPOINT.read_bytes()
        batches = [json.loads(line) for line in matrix.BATCHES.read_text().splitlines()]
        self.assertGreaterEqual(len(batches), 2)
        seen = set()
        for batch in batches:
            self.assertEqual(batch['completed_before'], len(seen))
            self.assertEqual(hashlib.sha256(data[:batch['prefix_bytes']]).hexdigest(), batch['prefix_sha256'])
            self.assertTrue(seen.isdisjoint(batch['new_ids']))
            seen.update(batch['new_ids'])
            self.assertEqual(batch['completed_after'], len(seen))
            end = b''.join(data.splitlines(keepends=True)[:len(seen)])
            self.assertEqual(hashlib.sha256(end).hexdigest(), batch['checkpoint_sha256'])
        self.assertEqual(seen, {r['spec']['id'] for r in rows})
        previous = json.loads(matrix.lag.OUTPUT.read_text())
        self.assertEqual(matrix.node_checks(rows, pinned['design'], previous), batches[-1]['node_checks'])
        self.assertTrue(all(c['pass'] for c in batches[-1]['node_checks']))

    def test_reject_manifest_and_source_changes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            pinned = root/'manifest.json'
            pinned.write_text(json.dumps({'version': 999}))
            with patch.multiple(matrix, DIRECTORY=root, MANIFEST=pinned,
                                CHECKPOINT=root/'entries.jsonl', BATCHES=root/'batches.jsonl',
                                OUTPUT=root/'checks.json'), patch.object(matrix, 'manifest', return_value={'version': 1}), \
                    patch('sys.argv', ['integrated-matrix', '--max-tasks', '1']):
                with self.assertRaisesRegex(ValueError, 'manifest mismatch'):
                    matrix.main()
            prior = root/'prior.json'
            source = root/'source.py'
            source.write_text('changed')
            prior.write_text(json.dumps({'checks': {'pass': True}, 'hashes': {'source.py': '0'*64}}))
            with patch.object(matrix, 'ROOT', root), patch.object(matrix.lag, 'OUTPUT', prior):
                with self.assertRaisesRegex(ValueError, 'Frozen source changed'):
                    matrix.sources()


if __name__ == '__main__':
    unittest.main()

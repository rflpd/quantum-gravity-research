"""Fine-only refinement, imported provenance and fail-closed resume tests."""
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
from scripts import allfield_u_matrix as run
from tests.test_allfield_integrated_matrix import fixture


def setup():
    layout, old_rows, _, _ = fixture()
    planned = run.groups(layout)
    lookup = {r['spec']['id']: r for r in old_rows}
    def result(group):
        values = [{k: lookup[s['id']][k] for k in ('spec', 'value')} for s in group['specs']]
        s = group['specs'][0]
        return {'id': group['id'], 'rows': values, 'u_order': 32, 'seconds': 0.0,
                'projection_calls': 3 if s['i'] == s['j'] else 4, 'origin': {'kind': 'computed'}}
    imported = {i: dict(result(planned[i]), origin={'kind': 'pilot', 'path': 'synthetic', 'sha256': str(i)}) for i in (0, len(planned)-1)}
    pinned = {'design': layout, 'groups': planned, 'hashes': {}, 'task_count': sum(len(g['specs']) for g in planned),
              'imports': {str(i): run.matrix.digest(r) for i, r in imported.items()}}
    fine = run.matrix.assemble(old_rows, layout)['fine']
    nodes = run.matrix.node_matrices(old_rows, layout)
    encode = lambda v: [mp.nstr(v.real, 55), mp.nstr(v.imag, 55)]
    references = {(n, k): encode(run.matrix.contraction(value, k)) for n, value in nodes.items() if layout[n]['case'] == 'fine' for k in range(6)}
    integrals = {k: encode(run.matrix.contraction(fine, k)) for k in range(6)}
    return pinned, imported, fine, references, integrals, result


class UMatrixTest(unittest.TestCase):
    def test_complete_only_assembly_and_failure_gates(self):
        with mp.workdps(60):
            pinned, imported, fine, references, integrals, result = setup()
            values = [r for g in pinned['groups'] for r in result(g)['rows']]
            self.assertLess(mp.norm(run.assemble(values, pinned['design'])-fine), mp.mpf('1e-55'))
            self.assertTrue(run.summarize(values, pinned['design'], fine, references, integrals)['pass'])
            for invalid in (values[:-1], values+values[:1]):
                with self.assertRaisesRegex(ValueError, 'coverage'):
                    run.assemble(invalid, pinned['design'])
            bad = deepcopy(values)
            bad[0]['value'] = ['100', '0']
            self.assertFalse(run.summarize(bad, pinned['design'], fine, references, integrals)['pass'])

    def test_import_and_record_corruption(self):
        with mp.workdps(60), tempfile.TemporaryDirectory() as name:
            directory = Path(name)
            pinned, imported, _, _, _, result = setup()
            value = imported[0]
            path = directory/'group-0000.json'
            for mode in ('import', 'checksum', 'nonfinite', 'coverage', 'order', 'truncated'):
                bad = deepcopy(value)
                if mode == 'import':
                    bad['origin']['path'] = 'wrong'
                elif mode == 'nonfinite':
                    bad['rows'][0]['value'] = ['nan', '0']
                elif mode == 'coverage':
                    bad['rows'].append(bad['rows'][0])
                elif mode == 'order':
                    bad['u_order'] = 20
                record = {'result': bad, 'sha256': run.matrix.digest(bad) if mode != 'checksum' else 'bad'}
                path.write_text('{' if mode == 'truncated' else json.dumps(record))
                with self.assertRaises(ValueError):
                    run.read_groups(directory, pinned)

    def test_resume_history_before_scheduling_and_final(self):
        with mp.workdps(60), tempfile.TemporaryDirectory() as name:
            directory = Path(name)
            pinned, imported, fine, references, integrals, result = setup()
            class Pool:
                def __enter__(self):
                    return self
                def __exit__(self, *args):
                    return False
                def imap_unordered(self, function, jobs):
                    return iter(result(g) for g, _ in jobs)
            with patch.object(run, 'get_context', return_value=SimpleNamespace(Pool=lambda count: Pool())) as context:
                first = run.run(directory, pinned, imported, fine, references, integrals, 2, 30)
                self.assertEqual(first['groups_after'], 4)
                self.assertEqual(first['imported_ids'], [0, len(pinned['groups'])-1])
                path = directory/'group-0000.json'
                original = path.read_bytes()
                path.unlink()
                context.reset_mock()
                with self.assertRaisesRegex(ValueError, 'Previously committed group missing'):
                    run.run(directory, pinned, imported, fine, references, integrals, 2, 30)
                context.assert_not_called()
                self.assertFalse(path.exists())
                path.write_bytes(original)
                with (directory/'run.lock').open('a') as lock:
                    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    with self.assertRaises(BlockingIOError):
                        run.run(directory, pinned, imported, fine, references, integrals, 2, 30)
                with self.assertRaisesRegex(ValueError, 'manifest mismatch'):
                    run.run(directory, dict(pinned, extra=1), imported, fine, references, integrals, 2, 30)
                # A complete group written before a crash but not journaled is retained.
                g = pinned['groups'][3]
                value = result(g)
                run.grouped.atomic(directory/'group-0003.json', {'result': value, 'sha256': run.matrix.digest(value)})
                second = run.run(directory, pinned, imported, fine, references, integrals, 1000, 30)
                self.assertTrue(second['complete'])
                self.assertEqual(second['recovered_unjournaled_groups'], ['3'])
                self.assertEqual(path.read_bytes(), original)
                receipt = json.loads((directory/'checks.json').read_text())
                self.assertTrue(receipt['checks']['pass'])
                results, digests = run.read_groups(directory, pinned)
                self.assertEqual(run.history(directory, pinned, digests), [])
                with self.assertRaises(FileExistsError):
                    run.run(directory, pinned, imported, fine, references, integrals, 1, 30)

    def test_changed_source_and_invalid_budget(self):
        with mp.workdps(60), tempfile.TemporaryDirectory() as name:
            directory = Path(name)
            pinned, imported, fine, refs, integrals, _ = setup()
            source = directory/'source.txt'
            source.write_text('original')
            pinned['hashes'] = {str(source): hashlib.sha256(source.read_bytes()).hexdigest()}
            source.write_text('changed')
            with self.assertRaisesRegex(ValueError, 'Frozen source changed'):
                run.run(directory/'data', pinned, imported, fine, refs, integrals, 1, 30)
            for limit in (0, float('inf'), float('nan')):
                with self.assertRaises(ValueError):
                    run.run(directory/'data', pinned, imported, fine, refs, integrals, 1, limit)

    def test_real_design_and_saved_resume(self):
        pinned, imported, fine, refs, integrals = run.frozen()
        self.assertEqual(len(pinned['groups']), 350)
        self.assertEqual(len(imported), 12)
        self.assertEqual(len(refs), 240)
        self.assertEqual(sum(len(g['specs']) for g in pinned['groups']), 7000)
        if not (run.DIRECTORY/'manifest.json').exists():
            return
        self.assertEqual(json.loads((run.DIRECTORY/'manifest.json').read_text()), pinned)
        results, digests = run.read_groups(run.DIRECTORY, pinned)
        self.assertEqual(run.history(run.DIRECTORY, pinned, digests), [])
        batch = json.loads(sorted((run.DIRECTORY/'batches').glob('*.json'))[-1].read_text())
        self.assertEqual(batch['group_digests'], digests)
        self.assertEqual(run.node_checks(run.rows(results), pinned['design'], refs), batch['node_checks'])
        if (run.DIRECTORY/'checks.json').exists():
            receipt = json.loads((run.DIRECTORY/'checks.json').read_text())
            self.assertEqual(receipt['group_digests'], digests)
            self.assertEqual(receipt['manifest_sha256'], hashlib.sha256((run.DIRECTORY/'manifest.json').read_bytes()).hexdigest())
            self.assertEqual(receipt['checks'], run.summarize(run.rows(results), pinned['design'], fine, refs, integrals))
            self.assertTrue(receipt['checks']['pass'])


if __name__ == '__main__':
    unittest.main()

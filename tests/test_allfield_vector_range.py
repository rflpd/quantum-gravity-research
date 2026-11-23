"""Coverage and recorded scalar/vector equivalence for long vectors."""
import hashlib
import json
import unittest

import mpmath as mp

from scripts import allfield_vector_range as run


class VectorRangeTest(unittest.TestCase):
    def test_remaining_coverage(self):
        layout = run.matrix.design()
        reference = {s['id']: s for s in run.matrix.tasks(layout)[:3500]}
        groups = run.groups(layout, reference)
        self.assertEqual([len(g) for g in groups], [22, 22])
        for group in groups:
            self.assertEqual(sum(layout[s['node']]['case'] == 'fine' for s in group), 20)
            self.assertEqual(len({s['id'] for s in group}), 22)
            self.assertTrue(all(s['id'] not in reference for s in group))
        with self.assertRaises(ValueError):
            run.groups(layout, {})

    def test_saved_receipt(self):
        receipt = json.loads(run.OUTPUT.read_text())
        for name, digest in receipt['hashes'].items():
            self.assertEqual(hashlib.sha256((run.ROOT/name).read_bytes()).hexdigest(), digest, name)
        self.assertTrue(receipt['complete'])
        self.assertTrue(receipt['pass'])
        self.assertTrue(receipt['sources_unchanged'])
        self.assertEqual(len(receipt['results']), 2)
        for group, result, refs, saved in zip(receipt['groups'], receipt['results'], receipt['references'], receipt['comparisons']):
            self.assertEqual([r['spec'] for r in result['rows']], group)
            self.assertTrue(all(mp.isfinite(mp.mpc(*r['value'])) for r in result['rows']))
            lookup = {r['spec']['id']: r for r in result['rows']}
            selected = [r['spec'] for r in refs]
            layout = json.loads(run.matrix.MANIFEST.read_text())['design']
            self.assertEqual(selected, [group[0], next(s for s in group if layout[s['node']]['case'] == 'fine'), group[-1]])
            replay = run.vector.summarize([{'rows': [lookup[s['id']] for s in selected]}],
                                         {r['spec']['id']: r for r in refs}, [selected])
            expected_calls = 3 if group[0]['i'] == group[0]['j'] else 4
            replay['projection_count_pass'] = result['projection_calls'] == expected_calls
            self.assertEqual(replay, saved)
            self.assertTrue(replay['pass'])
            self.assertEqual(len(refs), 3)


if __name__ == '__main__':
    unittest.main()

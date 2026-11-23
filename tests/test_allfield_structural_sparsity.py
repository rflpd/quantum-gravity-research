"""Tensor-level symmetry, mask coverage, provenance and failure controls."""
from collections import Counter
from copy import deepcopy
import hashlib
from itertools import product
import json
import unittest

import mpmath as mp
from scripts import allfield_structural_sparsity as sparsity


class StructuralSparsityTest(unittest.TestCase):
    def test_mask_and_quotient_parity(self):
        slots = sparsity.quotient.SURVIVORS
        self.assertEqual(Counter(map(sparsity.role, slots)),
                         {'low': 9, 'medium': 12, 'high': 12})
        self.assertEqual(len(sparsity.allowed_pairs()), 175)
        self.assertEqual(sum(any(sparsity.rules(i, j)) for i in range(33)
                             for j in range(i, 33)), 386)
        profiles = sparsity.coupled.probe(0)
        reflected = sparsity.quotient.coordinates(sparsity.reflect(profiles))
        original = sparsity.quotient.coordinates(profiles)
        self.assertEqual(reflected, [(-1)**sparsity.parity(slot)*value
                                    for slot, value in zip(slots, original)])

    def test_tensor_time_reflection(self):
        six = sparsity.coupled.six
        with mp.workdps(60):
            for family in (0, 1):
                profiles, _ = six.fixture(family)
                args = ('2', '.5', mp.mpf(10000000)/3, '1')
                original = six.euclidean_primitive(*args, profiles)
                reflected = six.euclidean_primitive(*args, sparsity.reflect(profiles))
                for key in ('g', 'g1', 'g2', 'a1', 'a2', 'a3'):
                    for indices in product(range(4), repeat=original[key].ndim):
                        expected = (-1)**indices.count(0)*original[key][indices]
                        self.assertLess(abs(reflected[key][indices]-expected),
                                        mp.mpf('1e-40'), (family, key, indices))

    def test_receipt_coverage_hashes_and_corruption(self):
        receipt = json.loads(sparsity.OUTPUT.read_text())
        for name, digest in receipt['hashes'].items():
            self.assertEqual(hashlib.sha256((sparsity.ROOT/name).read_bytes()).hexdigest(),
                             digest, name)
        self.assertEqual(receipt['allowed_pairs'], [list(p) for p in sparsity.allowed_pairs()])
        self.assertEqual([row['spec'] for row in receipt['rows']], sparsity.tasks())
        self.assertEqual(receipt['witnesses'], sparsity.witnesses())
        payloads = [json.loads(path.read_text()) for path in
                    (sparsity.coupled.OUTPUT, sparsity.angular.OUTPUT,
                     sparsity.coupled.six.OUTPUT)]
        self.assertEqual(sparsity.summarize(receipt['rows'], *payloads), receipt['checks'])
        self.assertTrue(receipt['checks']['pass'])
        bad = deepcopy(payloads)
        i, j = sparsity.witnesses()['high_high']
        row = next(r for r in bad[0]['rows'][:561]
                   if (r['spec']['i'], r['spec']['j']) == (i, j))
        row['value'] = ['0.0001', '0']
        self.assertFalse(sparsity.summarize(receipt['rows'], *bad)['pass'])
        bad_rows = deepcopy(receipt['rows'])
        row = next(r for r in bad_rows if r['spec'].get('name') == 'electric_control')
        row['value'] = ['0', '0']
        with self.assertRaisesRegex(ValueError, 'normalization'):
            sparsity.summarize(bad_rows, *payloads)


if __name__ == '__main__':
    unittest.main()

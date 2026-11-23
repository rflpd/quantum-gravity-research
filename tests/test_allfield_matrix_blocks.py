"""Small-block, unresolved-entry and exact-zero diagnostic controls."""
import hashlib
import json
import unittest

import mpmath as mp
from scripts import allfield_matrix_blocks as blocks


class MatrixBlocksTest(unittest.TestCase):
    def test_small_block_hidden_by_global_norm(self):
        with mp.workdps(60):
            slots = blocks.grouped.matrix.pilot.coupled.quotient.SURVIVORS
            h, p = slots.index(('h0', 0, 0)), slots.index(('p0', 0, 1))
            fine = mp.matrix(33)
            fine[h, h], fine[p, p] = mp.mpf('1e20'), mp.mpf(1)
            coarse = fine.copy()
            coarse[p, p] = 2
            checks = blocks.summarize(coarse, fine)
            self.assertLess(mp.norm(coarse-fine)/mp.norm(fine), mp.mpf('1e-6'))
            self.assertFalse(checks['pass'])
            self.assertFalse(checks['blocks']['electromagnetic']['pass'])
            self.assertTrue(checks['blocks']['metric']['pass'])
            self.assertTrue(checks['blocks']['mixed']['zero_at_both_orders'])

    def test_zero_and_unresolved_handling(self):
        with mp.workdps(60):
            zero = mp.matrix(33)
            self.assertTrue(blocks.summarize(zero, zero)['pass'])
            coarse = zero.copy()
            coarse[0, 0] = 1
            self.assertFalse(blocks.summarize(coarse, zero)['pass'])
            fine = zero.copy()
            fine[0, 0] = 1
            pair = next((i, j) for i, j in blocks.grouped.matrix.sparsity.allowed_pairs()
                        if blocks.sector(i, j) == 'metric' and (i, j) != (0, 0))
            i, j = pair
            fine[i, j] = fine[j, i] = mp.mpf('1e-20')
            coarse = fine.copy()
            coarse[i, j] = coarse[j, i] = mp.mpf('2e-20')
            checks = blocks.summarize(coarse, fine)
            entry = next(e for e in checks['entries'] if (e['i'], e['j']) == pair)
            self.assertFalse(entry['resolved'])
            self.assertIsNone(entry['relative_difference'])
            self.assertGreater(mp.mpf(entry['absolute_difference']), 0)
            self.assertEqual(len(checks['entries']), 175)

    def test_saved_replay(self):
        if not blocks.OUTPUT.exists():
            self.skipTest('No completed block audit yet')
        receipt = json.loads(blocks.OUTPUT.read_text())
        for name, digest in receipt['hashes'].items():
            self.assertEqual(hashlib.sha256((blocks.ROOT/name).read_bytes()).hexdigest(), digest)
        final = json.loads((blocks.grouped.DIRECTORY/'checks.json').read_text())
        with mp.workdps(60):
            matrices = {name: mp.matrix([[mp.mpc(*v) for v in row] for row in encoded])
                        for name, encoded in final['checks']['matrices'].items()}
            self.assertEqual(blocks.summarize(matrices['coarse'], matrices['fine']), receipt['checks'])


if __name__ == '__main__':
    unittest.main()

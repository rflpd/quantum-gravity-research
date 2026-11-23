import itertools
import unittest
import numpy as np
from scripts.eht_reader_quadrangle_gate import cycles, records


class QuadrangleTests(unittest.TestCase):
    def test_complete_graph_all_widths(self):
        edges = list(itertools.combinations('ABCD', 2))
        results = cycles(np.zeros(6), *zip(*edges))
        self.assertEqual([r['four_edge_cycles'] for r in results], [3, 3, 3])

    def test_four_edges_suffice_without_diagonals(self):
        results = cycles(np.zeros(4), list('ABCD'), list('BCDA'))
        self.assertEqual([r['four_edge_cycles'] for r in results], [1, 1, 1])

    def test_missing_edge_and_separate_times(self):
        self.assertEqual(cycles([0,0,0,10], list('ABCD'), list('BCDA'))[0]['four_edge_cycles'], 0)
        self.assertEqual(cycles([0,0,0], list('ABC'), list('BCD'))[0]['four_edge_cycles'], 0)

    def test_baseline_reversal_conjugates_and_swaps_crosshands(self):
        vis = np.array([[1+1j, 2+2j, 3+3j, 4+4j]])
        sigma = np.array([[1., 2., 3., 4.]])
        got = records([0], ['B'], ['A'], vis, sigma)[(0,'A','B')]
        np.testing.assert_array_equal(got[0], [1-1j, 2-2j, 4-4j, 3-3j])
        np.testing.assert_array_equal(got[1], [1., 2., 4., 3.])


if __name__ == '__main__':
    unittest.main()

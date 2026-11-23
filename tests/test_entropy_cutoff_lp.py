from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_cutoff_lp as cutoff


class CutoffLpTests(unittest.TestCase):
    def test_edge_cover_counts(self):
        counts = cutoff.Counter(sum(colors) for _, colors in cutoff.colored_terms())
        self.assertEqual(dict(counts), {2:144, 3:240, 4:60})
        self.assertEqual(len(cutoff.colored_terms()), 444)

    def test_polynomial_by_direct_enumeration(self):
        for epsilon in (0., .1, .5, 1.):
            expected = cutoff.cover_polynomial(epsilon)
            actual = cutoff.colored_wick(lambda tau,e:1., lambda tau,e:epsilon)
            self.assertAlmostEqual(actual, expected, places=10)

    def test_no_single_tail_edge(self):
        for pairing in cutoff.moment.admissible():
            for index in range(4):
                colors = tuple(int(i == index) for i in range(4))
                self.assertFalse(cutoff.edge_cover(pairing, colors))

    def test_invalid_colors_and_pairings(self):
        pairing = tuple(cutoff.moment.admissible()[0])
        for colors in ((1, 0, 0), (2, 0, 0, 0)):
            with self.assertRaises(ValueError):
                cutoff.edge_cover(pairing, colors)
        with self.assertRaises(ValueError):
            cutoff.edge_cover(((0,1),(2,3),(4,5),(6,7)), (1,1,1,1))
        for epsilon in (-.1, 1.1, float('nan')):
            with self.assertRaises(ValueError):
                cutoff.cover_polynomial(epsilon)

    def test_noncommuting_embedding_and_vector(self):
        r = cutoff.matrix_control()
        self.assertLess(r['embedding_error'], 1e-11)
        self.assertLess(r['modular_vector_error'], 1e-11)
        self.assertLess(r['sandwiched_fourth'], r['classical_L4_fourth'])
        self.assertGreater(r['wrong_sign_relative_difference'], .01)

    def test_uniform_strip_bound(self):
        r = cutoff.physical_tail(.5, .7, 20.)
        self.assertTrue(all(t['chernoff_fraction'] <= r['uniform_tail_fraction']+1e-12
                            for t in r['pairwise_tails']))
        with self.assertRaises(ValueError):
            cutoff.physical_tail(.5, .7, -1.)

    def test_replay_drift_rejected(self):
        r = cutoff.domain.canonical(dict(bound=1., passed=True))
        cutoff.domain.compare(r, dict(bound=1.+1e-12, passed=True))
        with self.assertRaises(AssertionError):
            cutoff.domain.compare(r, dict(bound=2., passed=True))

    def test_bad_modular_strip_rejected(self):
        with patch.object(cutoff.moment.moving, 'parameters',
                          return_value=dict(plus=cutoff.math.pi/4, minus=.1)):
            with self.assertRaises(ValueError):
                cutoff.physical_tail(.5, .7, 20.)


if __name__ == '__main__':
    unittest.main()

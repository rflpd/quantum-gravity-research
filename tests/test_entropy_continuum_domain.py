from pathlib import Path
import math
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_continuum_domain as domain


class ContinuumDomainTests(unittest.TestCase):
    def test_block_embedding(self):
        self.assertEqual(domain.algebra_controls(), dict(nesting=0., multiplication=0., adjoint=0., identity=0.))

    def test_invalid_blocks_rejected(self):
        for block, tail, rank in (([1, 2], 1, 3), ([[1]], 1, 0),
                                  ([[float('nan')]], 0, 2), ([[1]], float('inf'), 2),
                                  ([[1]], 0, 2.5)):
            with self.assertRaises(ValueError):
                domain.extend_block(block, tail, rank)

    def test_mgf_matches_chernoff_constants(self):
        for s in (.07, .8, 2.2):
            self.assertAlmostEqual(math.exp(domain.log_mgf(s, s)), (2 * math.cos(s / 2))**domain.D)
            self.assertAlmostEqual(math.exp(domain.log_mgf(s, -(math.pi-s))), (2 * math.sin(s / 2))**domain.D)
            self.assertEqual(domain.log_mgf(s, 0.), 0.)

    def test_mgf_strip_rejected(self):
        for theta in (.4, -2*(math.pi-.2), float('nan')):
            with self.assertRaises(ValueError):
                domain.log_mgf(.2, theta)

    def test_invalid_angle_and_cutoff(self):
        for s, cutoff in ((0, 1), (math.pi, 1), (.1, -1),
                          (float('nan'), 1), (.1, float('inf'))):
            with self.assertRaises(ValueError):
                domain.chernoff_tail(s, cutoff)

    def test_chiral_reflection(self):
        for x in (-10., 0., 3.):
            self.assertAlmostEqual(domain.log_density(.3, x), domain.log_density(math.pi-.3, -x))
        self.assertAlmostEqual(domain.chernoff_tail(.3, 5.), domain.chernoff_tail(math.pi-.3, 5.))

    def test_normalization_and_tail(self):
        self.assertAlmostEqual(domain.tail_probability(.15, 0.)['probability'], 1., places=9)
        tail = domain.tail_probability(.15, 20.)['probability']
        self.assertGreater(tail, 0.)
        self.assertLess(tail, domain.chernoff_tail(.15, 20.))

    def test_real_json_roundtrip(self):
        raw = dict(x=np.float64(.2), array=[np.float64(2.)], passed=True)
        normalized = domain.canonical(raw)
        self.assertIs(type(normalized['x']), float)
        domain.compare(normalized, domain.canonical(raw))
        domain.compare(dict(x=.2), dict(x=.2+1e-12))

    def test_replay_rejects_drift_and_nonfinite(self):
        for old, new in ((dict(x=1.), dict(x=1.01)), (dict(passed=True), dict(passed=False)),
                         (dict(x=1.), dict(x=float('nan'))), (dict(x=1.), dict(x=1))):
            with self.assertRaises(AssertionError):
                domain.compare(old, new)
        with self.assertRaises(ValueError):
            domain.canonical(dict(x=float('nan')))


if __name__ == '__main__':
    unittest.main()

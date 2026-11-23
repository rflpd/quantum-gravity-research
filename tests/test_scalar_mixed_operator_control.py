from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import scalar_mixed_operator_control as mixed


class MixedOperatorTests(unittest.TestCase):
    def test_conventions(self):
        w = mixed.weights(10.)
        self.assertEqual(w[0]*32, 1)
        self.assertAlmostEqual(-w[1], 11/2000)
        self.assertAlmostEqual(-4*w[2], 1/2000)

    def test_invalid_domain(self):
        for u in (0, 9.9, float('nan'), float('inf')):
            with self.assertRaises(ValueError):
                mixed.weights(u)

    def test_bulk_matches_source_functions(self):
        arrays = mixed.prepared(10.)
        _, cubic = mixed.cubic.prepared('d9')
        _, quartic = mixed.quartic.prepared_operator()
        w = mixed.weights(10.)
        for r in (2., 2.01, 3., 7+4j):
            b = .0003
            f = 1-2/r
            baseline = np.array([f, 2/r**2, f*(6/r**2-6/r**3)])
            delta = (w[0]*np.array([fn(r) for fn in cubic])
                     + w[1]*np.array([fn(r) for fn in quartic])
                     + w[2]*np.array([0, 0, f*4608*24/r**10]))
            np.testing.assert_allclose(mixed.evaluate(arrays,r,b), baseline+b*delta,
                                       rtol=1e-12, atol=1e-14)

    def test_gr_limit(self):
        r = 3.
        np.testing.assert_allclose(mixed.evaluate(mixed.prepared(10.),r,0),
                                   [1/3,2/9,(6/9-6/27)/3], rtol=1e-14)


if __name__ == '__main__':
    unittest.main()

from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from gps_processing_response import calculate


class ProcessingResponseTests(unittest.TestCase):
    def test_weighted_ground_analytic_elimination(self):
        result = calculate()
        p = np.array(result['unequal_edge_response_seconds'])
        # Eliminate each satellite analytically; pair weight is harmonic sum.
        a, b = np.array([1., 2., 3.]), np.array([3., 2., 1.])
        q = a*b/(a+b)
        expected = np.sum(q*(p[:3]-p[3:]))/np.sum(q)
        self.assertAlmostEqual(result['unequal_weighted_fitted_clock_response_seconds'][3], expected)

    def test_reference_relabeling_preserves_fitted_links(self):
        result = calculate()
        design = np.array(result['design'])
        x = np.array(result['unequal_fitted_clock_response_seconds'])
        # Full nodes [S1,S2,S3,H,R]; a shared offset cannot change any link.
        full = np.column_stack((design, np.array([-1., -1., -1., 0., 0., 0.])))
        nodes = np.append(x, 0.)
        np.testing.assert_allclose(full @ nodes, full @ (nodes-x[3]), atol=1e-15)


if __name__ == '__main__':
    unittest.main()

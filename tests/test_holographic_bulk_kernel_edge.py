import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_kernel_edge as edge


class KernelEdgeTests(unittest.TestCase):
    def test_poisson_normalization(self):
        for h in (.03, .2, 1., 3.):
            self.assertLess(edge.normalization(h)['relative_error'], 1e-9)

    def test_actual_rt_frame(self):
        for y in (-1., 0., 1.):
            aa, _, _, weight = edge.surface.source_data(y, 64, 128)
            plane = 2*edge.join.prepared.BALL**3*np.sum(weight/aa**3)
            self.assertLess(abs(edge.boundary_value(y)/plane-1), 1e-7)

    def test_actual_completion_nonzero(self):
        row = edge.completion(1.95, .5)
        self.assertGreater(row['poisson_completion'], 1e-8)
        self.assertLess(row['u_edge_per_g'], 0.)
        self.assertGreater(row['wrong_frame_relative_error'], .01)


if __name__ == '__main__':
    unittest.main()

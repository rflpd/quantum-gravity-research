import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_growing_bridge import growing,symbolic
from holographic_bulk_induced_bridge_exact import exact
from holographic_bulk_nonuniform_uv import independent_plane


class GrowingBridgeTests(unittest.TestCase):
    def test_initial_trace_normalization(self):
        self.assertTrue(symbolic())

    def test_graph_identity(self):
        ell,p,wall = .2,1.3,.07
        difference = 1/(4*np.sqrt(np.pi)*ell**3)+exact(ell,p)-growing(ell,p,wall)
        self.assertAlmostEqual(difference,float(sum(independent_plane(ell,p,wall))),places=8)

    def test_growing_is_not_disposable(self):
        self.assertGreater(abs(growing(.1,1.,0.)),.1)


if __name__ == '__main__':
    unittest.main()

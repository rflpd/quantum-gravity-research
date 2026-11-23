import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_vertical_edge as edge


class VerticalEdgeTests(unittest.TestCase):
    def test_residue_identities(self):
        self.assertTrue(all(edge.symbolic_checks().values()))

    def test_constant_probe_exact_endpoint(self):
        value=edge.smeared(.5,0.,.08,24,48)
        self.assertEqual(value['full'],value['target'])
        self.assertAlmostEqual(abs(value['independent']-value['target']),0.,delta=1e-14)

    def test_source_mass(self):
        _,b,w=edge.source_nodes(64,128)
        self.assertTrue(np.all(np.isfinite(w)))
        self.assertTrue(np.all(w>=0))
        self.assertGreater(float(np.sum(w)),0.)
        self.assertLess(float(np.max(abs(abs(b)-1))),1e-14)
        self.assertAlmostEqual(float(np.sum(w)),.011590424745780148,delta=1e-13)

    def test_outside_support_contour(self):
        value=edge.contour(1.,2.4,np.exp(.7j),.1,256)
        self.assertLess(max(abs(z) for z in value),1e-10)


if __name__=='__main__':
    unittest.main()

from pathlib import Path
import sys
import unittest
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import scalar_axial_contact_gate as gate


class ContactTests(unittest.TestCase):
    def test_symbolic_variations(self):
        _,rows = gate.bare_variation()
        self.assertEqual([r['residual'] for r in rows],['0','0'])

    def test_direct_metric_difference(self):
        metric = np.diag([-1/3,3,9,7.])
        p = np.array([.2,.3,.4,.5])
        B = p@np.linalg.inv(metric)@p+.16*.7**2
        for a in (0,1):
            def stress(h):
                g = metric.copy()
                g[a,3]=g[3,a]=h
                return p[a]*p[3]-h*(p@np.linalg.inv(g)@p+.16*.7**2)/2
            derivative = (stress(1e-5)-stress(-1e-5))/2e-5
            self.assertAlmostEqual(derivative,-B/2,places=10)


if __name__=='__main__':
    unittest.main()

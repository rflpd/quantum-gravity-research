import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_modular_panels as panels


class ModularPanelTests(unittest.TestCase):
    def test_level_equation(self):
        self.assertLess(max(r['error'] for r in panels.geometry_errors()),1e-12)

    def test_rule_preserves_whole_circle(self):
        for y in (0.,.8,2.):
            tau,w = panels.rule(y,8)
            self.assertTrue(np.all((tau>0)&(tau<2*np.pi)))
            self.assertAlmostEqual(float(np.sum(w)),2*np.pi,places=13)

    def test_exterior_support(self):
        self.assertEqual(panels.level_roots(2.,0.),[])
        self.assertEqual(panels.weight(1.,2.),0)


if __name__ == '__main__':
    unittest.main()

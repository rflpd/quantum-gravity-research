import sys
from pathlib import Path
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_radial import Mode
from holographic_bulk_cap_dirichlet import coefficients,mode_checks


class CapDirichletTests(unittest.TestCase):
    def test_full_constraints(self):
        for row in mode_checks():
            for name in ('normal','momentum','evolution','boundary'):
                self.assertLess(row[name],1e-10)

    def test_not_finite_wall_dirichlet(self):
        mode = Mode(1.2,(.3,.6),.07,.08)
        c2,c0 = coefficients(mode)
        np.testing.assert_allclose(c0+mode.remainder(0.),0.,atol=1e-14)
        self.assertGreater(np.linalg.norm(.08**2*c2+c0+mode.remainder(.08)),1e-5)


if __name__ == '__main__':
    unittest.main()

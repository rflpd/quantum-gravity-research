from pathlib import Path
import sys
import unittest

import numpy as np
from pybhpt.radial import RadialTeukolsky

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from direct_wave_radial_gate import tortoise


class RadialGateTest(unittest.TestCase):
    def test_tortoise_derivative(self):
        r = np.array([2.2, 3., 10.])
        eps = 1e-5
        derivative = (tortoise(r+eps, .7)-tortoise(r-eps, .7))/(2*eps)
        np.testing.assert_allclose(derivative, (r*r+.49)/(r*r-2*r+.49), rtol=1e-9)

    def test_solution_derivative(self):
        eps = 1e-4
        r = 2.2+eps*np.array([-2., -1., 0., 1., 2.])
        solver = RadialTeukolsky(-2, 2, 2, .7, .5, r)
        solver.solve(method='TEUK')
        for bc in ('In', 'Up'):
            y = solver.radialsolutions(bc)
            derivative = (y[0]-8*y[1]+8*y[3]-y[4])/(12*eps)
            self.assertLess(abs(derivative/solver.radialderivatives(bc)[2]-1), 1e-8)


if __name__ == '__main__':
    unittest.main()

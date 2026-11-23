import sys
from pathlib import Path
import unittest

import numpy as np
from scipy.integrate import quad

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_heat_preparation as subject


class HeatPreparationTests(unittest.TestCase):
    def test_half_line_integral(self):
        b,ell,energy = -.3,.16,1.
        left,right = subject.log_half_legs(b,ell,energy)
        kernel = lambda u:np.exp(-(u-b)**2/(2*ell**2)-energy*abs(u))/(np.sqrt(2*np.pi)*ell)
        self.assertAlmostEqual(np.exp(left)/quad(kernel,-np.inf,0,epsabs=1e-12)[0],1.,places=11)
        self.assertAlmostEqual(np.exp(right)/quad(kernel,0,np.inf,epsabs=1e-12)[0],1.,places=11)

    def test_reflection_and_gap(self):
        b = np.array([-.3,-.5,-1.])
        left,right = subject.log_half_legs(b,.08,1.)
        reflected = subject.log_half_legs(-b,.08,1.)
        np.testing.assert_allclose(left,reflected[1],rtol=1e-14)
        np.testing.assert_allclose(right,reflected[0],rtol=1e-14)
        grid = np.linspace(-1,1,101)
        np.testing.assert_array_equal(subject.cap_filter(grid)*subject.cap_filter(grid,1),0.)
        self.assertEqual(subject.cap_filter(-subject.GAP),1.)
        self.assertEqual(subject.cap_filter(-subject.GAP/2),0.)

    def test_cap_integral(self):
        b,ell,energy = -.5,.16,1.
        kernel = lambda u:float(subject.cap_filter(u))*np.exp(-(u-b)**2/(2*ell**2)+energy*u)/(np.sqrt(2*np.pi)*ell)
        independent = sum(quad(kernel,a,c,epsabs=1e-12)[0] for a,c in ((-np.inf,-subject.GAP),(-subject.GAP,-subject.GAP/2)))
        self.assertAlmostEqual(float(subject.cap_leg(b,ell,energy,96))/independent,1.,places=11)

    def test_orthogonal_tangent(self):
        tangent = subject.projected_tangent(.02,.1)
        self.assertAlmostEqual(np.trace(tangent),0.)
        self.assertLess(tangent[1,1],0.)
        np.testing.assert_array_equal(subject.projected_tangent(0.,.1)[1:,1:],0.)


if __name__ == '__main__':
    unittest.main()

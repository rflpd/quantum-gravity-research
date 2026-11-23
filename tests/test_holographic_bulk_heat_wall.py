import sys
from pathlib import Path
import unittest

import numpy as np
from scipy.integrate import quad
from scipy.special import j0

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_heat_wall as subject


class HeatWallTests(unittest.TestCase):
    def test_fourier_normal_jet(self):
        ell,wall = .08,.04
        for r in (0.,.06,.2):
            _,g = subject.wall_jet(r,0.,wall,ell)
            integral = quad(lambda u:u*(1/(2*wall)-u/ell)*np.exp(-u*u/2)*j0(u*r/ell),0,12,epsabs=1e-10)[0]
            expected = np.sqrt(2*np.pi*wall)*integral/(2*np.pi*ell**2)
            self.assertAlmostEqual(g[0]/expected,1.,places=11)

    def test_parity_and_moments(self):
        plus = subject.stress_components(.1,.07,.04,.08)
        minus = subject.stress_components(-.1,-.07,.04,.08)
        self.assertEqual(plus[0,0],minus[0,0])
        np.testing.assert_allclose(plus[0,1:],-minus[0,1:],rtol=1e-14)
        normal,moment = subject.closed_moments(.04,.08)
        self.assertAlmostEqual(-16*np.pi*.04*normal/(32*np.pi*moment),1.,places=14)

    def test_laplacian(self):
        d,h,_,_ = subject.periodic_data()
        lap,m = subject.laplacian(.03,d,h)
        np.testing.assert_allclose(lap,lap.T,atol=1e-13)
        np.testing.assert_allclose(lap@np.sqrt(m),0.,atol=1e-13)
        self.assertLess(np.max(np.linalg.eigvalsh(lap)),1e-12)

    def test_domain(self):
        for wall,ell in ((0.,.1),(.04,0.),(.04,float('nan'))):
            with self.assertRaises(ValueError):
                subject.wall_jet(.1,.2,wall,ell)


if __name__ == '__main__':
    unittest.main()

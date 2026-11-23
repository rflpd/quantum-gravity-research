import sys
from pathlib import Path
import unittest

import numpy as np
from scipy.integrate import quad

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_source as subject


class CapSourceTests(unittest.TestCase):
    def test_transverse_adaptive(self):
        for ell, a in ((.16, 0.), (.16, .2), (.08, 3.), (.04, 30.)):
            s, y = subject.transverse(a, ell)
            independent_s = quad(lambda u: np.exp(-u*u)*np.sqrt(u*u+(ell*a)**2),
                                 0, np.inf, epsabs=1e-12)[0]/(np.pi*ell**2)
            self.assertAlmostEqual(float(s)/independent_s, 1., places=10)
            if a:
                independent_y = a*a/np.pi*quad(lambda u: np.exp(-u*u)/np.sqrt(u*u+(ell*a)**2),
                                               0, np.inf, epsabs=1e-12)[0]
                self.assertAlmostEqual(float(y)/independent_y, 1., places=10)
            else:
                self.assertEqual(float(y), 0.)

    def test_reflected_profile_power(self):
        ell, distance, n = .16, .3, 2048
        u = (np.arange(n)-n//2)*4/n
        gaussian = np.exp(-u*u/(2*ell**2))/(np.sqrt(2*np.pi)*ell)
        ket = gaussian*subject.cap_filter(u-distance)
        bra = gaussian*subject.cap_filter(u+distance, 1)
        np.testing.assert_allclose(abs(np.fft.rfft(ket)), abs(np.fft.rfft(bra)), atol=1e-12)

    def test_nested_source_positions(self):
        np.testing.assert_array_equal(subject.distances(513)[::2], subject.distances(257))
        self.assertAlmostEqual(subject.distances(513)[0], subject.GAP)
        self.assertAlmostEqual(subject.distances(513)[-1], 1/subject.GAP)


if __name__ == '__main__':
    unittest.main()

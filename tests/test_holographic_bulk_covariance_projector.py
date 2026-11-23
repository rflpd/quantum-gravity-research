import sys
import unittest
from pathlib import Path

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_covariance as covariance


class ProjectorContractionTests(unittest.TestCase):
    def test_primary_projector_factorization(self):
        with mp.workdps(60):
            for x in map(mp.mpf, ('1.01', '1.2', '2', '5', '20')):
                d = x*(x-1)
                s0 = -3*(2*x-1)/(32*mp.pi*d**mp.mpf('2.5'))
                s1 = (8*d+3)/(32*mp.pi*d**mp.mpf('2.5'))
                factorized = (4*x-3)/(16*mp.pi*x**mp.mpf('2.5')*(x-1)**mp.mpf('1.5'))
                self.assertGreater(factorized, 0)
                self.assertLess(abs((s0+s1)/factorized-1), mp.mpf('1e-50'))

    def test_exact_axial_component(self):
        with mp.workdps(60):
            actual = covariance.evaluate(('1', '0', '0'), (0, 0), 60)['residual'][0, 0]
            target = mp.mpf(178125)/(16384*mp.pi)
            self.assertLess(abs(actual/target-1), mp.mpf('1e-50'))

    def test_full_geodesic_contraction(self):
        with mp.workdps(60):
            e = mp.mpf(covariance.SOURCE_DEPTH)
            for point in covariance.inverse.POINTS:
                z, xx, yy = map(mp.mpf, point)
                rr = xx*xx+yy*yy
                ch = (z*z+e*e+rr)/(2*z*e)
                sh = mp.sqrt(ch*ch-1)
                nx = z*z/sh*mp.matrix([(z*z-e*e-rr)/(2*z*z*e), xx/(z*e), yy/(z*e)])
                ny = e*e/sh*mp.matrix([(e*e-z*z-rr)/(2*z*e*e), -xx/(z*e), -yy/(z*e)])
                contracted = mp.mpf(0)
                for c, d in covariance.LEGS:
                    residual = covariance.evaluate(point, (c, d), 60)['residual']
                    contracted += (1 if c == d else 2)*ny[c]*ny[d]*(nx.T*residual*nx)[0]
                x = (1+ch)/2
                target = (4*x-3)/(16*mp.pi*x**mp.mpf('2.5')*(x-1)**mp.mpf('1.5'))
                self.assertLess(abs(contracted/target-1), mp.mpf('1e-45'))


if __name__ == '__main__':
    unittest.main()

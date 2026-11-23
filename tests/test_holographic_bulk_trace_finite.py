import sys
import unittest
from pathlib import Path
import numpy as np
from scipy.integrate import quad

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_trace_finite as trace


class TraceFiniteTests(unittest.TestCase):
    def test_e1_difference(self):
        for x in (.2, 4.9, 5.1, 100.):
            dx = .02
            expected = -dx*quad(lambda t: np.exp(-t)/((x+t)*(x+dx+t)), 0, np.inf,
                                epsabs=1e-13)[0]
            self.assertAlmostEqual(float(trace.e1_difference(x, dx)), expected, delta=1e-12)

    def test_direct_kernel_difference(self):
        cosine, _, weights = trace.angular_source.angles(96)
        for r in (.3, 2., 10.):
            p, beta, wall = 1., 3., .04
            rp = np.sqrt(r*r+p*p/4+r*p*cosine)
            rm = np.sqrt(r*r+p*p/4-r*p*cosine)
            q = rp+rm+beta
            direct = 2*rp*rm/q**2-(1+beta*wall)*np.array([
                trace.uniform.scaled_e1(v*wall) for v in q])+beta/q
            expected = np.dot(weights, direct-trace.uniform.born(r, wall, beta))
            self.assertAlmostEqual(trace.angular_difference(r, p, beta, wall), expected, delta=1e-11)

    def test_log_shift(self):
        for p in (.5, 1., 2.):
            value = 1e12*trace.angular_difference(1e6, p, 3., .04)
            self.assertAlmostEqual(value/(-p*p/16), 1., delta=1e-3)


if __name__ == '__main__':
    unittest.main()

"""Independent finite-cutoff coverage without changing frozen provenance."""

import sys
import unittest
from pathlib import Path

import numpy as np
from scipy.special import exp1

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import holographic_bulk_trace_finite as trace


class TraceCutoffSupplementTests(unittest.TestCase):
    def test_nonzero_cutoff_against_explicit_kernel(self):
        cosine, _, weights = trace.angular_source.angles(96)
        for radius in (.3, 2., 10.):
            for cutoff in (.001, .03, .2):
                for p, beta, wall in ((.5, 3., .04), (2., 1., .08)):
                    with self.subTest(radius=radius, cutoff=cutoff, p=p):
                        rp = np.sqrt(radius**2 + p*p/4 + radius*p*cosine)
                        rm = np.sqrt(radius**2 + p*p/4 - radius*p*cosine)

                        def kernel(product, q):
                            x = q*(wall+cutoff)
                            return np.exp(-q*cutoff)*(
                                2*product*(1+q*cutoff)/q**2
                                -(1+beta*wall)*np.exp(x)*exp1(x)+beta/q)

                        direct = np.dot(weights, kernel(rp*rm, rp+rm+beta)
                                        -kernel(radius**2, 2*radius+beta))
                        stable = trace.angular_difference(
                            radius, p, beta, wall, cutoff=cutoff)
                        self.assertAlmostEqual(stable, direct, delta=2e-12)


if __name__ == '__main__':
    unittest.main()

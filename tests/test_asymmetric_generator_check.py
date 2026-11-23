import unittest
import numpy as np
from scripts.asymmetric_generator_check import check_pair, real_matrix, evolve


class GeneratorTests(unittest.TestCase):
    def test_complex_conversion(self):
        for a,b,c in ((-1+1j, 0j, 1j), (.2-.3j, .7+.4j, .6-.8j)):
            vector = real_matrix(a,b)@np.array([c.real, c.imag])
            self.assertAlmostEqual(abs(vector[0]+1j*vector[1]-(a*c+b*c.conjugate())), 0)

    def test_counterexamples(self):
        for pair in ((.1, 0.), (0., .1), (.1, .1)):
            self.assertTrue(check_pair(*pair)['passed'])

    def test_valid_control_and_basis(self):
        for p,c in ((1.,0j), (0.,0j), (.5,.5+0j), (.9999,.01*np.sqrt(.9999))):
            rho, exact = evolve(p,c,0.,0.)
            np.testing.assert_allclose(rho,exact,atol=1e-12)
            self.assertGreaterEqual(np.linalg.eigvalsh(rho).min(), -1e-14)
        for p in (0.,1.):
            rho,_ = evolve(p,0j,.1,.1)
            np.testing.assert_allclose(rho,np.diag([p,1-p]))

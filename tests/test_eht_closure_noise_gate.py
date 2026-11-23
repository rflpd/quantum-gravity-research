import unittest
import numpy as np
from scripts.eht_closure_noise_gate import trace, product, adjoint


class ClosureTests(unittest.TestCase):
    def setUp(self):
        self.rng = np.random.default_rng(17)
        self.m = self.rng.normal(size=(4,2,2))+1j*self.rng.normal(size=(4,2,2))

    def test_station_jones_invariance(self):
        j = self.rng.normal(size=(4,2,2))+1j*self.rng.normal(size=(4,2,2))
        pairs = [(0,1),(2,1),(2,3),(0,3)]
        corrupted = [j[a]@m@adjoint(j[b]) for m,(a,b) in zip(self.m,pairs)]
        np.testing.assert_allclose(trace(*self.m),trace(*corrupted),rtol=1e-12)
        np.testing.assert_allclose(product(*self.m),product(*corrupted),rtol=1e-12)

    def test_uniform_polarization_product_is_unity(self):
        b = np.array([[1.,.2+.1j],[.2-.1j,.8]])
        factors = np.array([1+2j,3+1j,2-1j,1+.3j])
        np.testing.assert_allclose(product(*(factors[:,None,None]*b)),1,atol=1e-12)

    def test_vectorized_matches_explicit_inverse(self):
        a,b,c,d = self.m
        expected = np.trace(a@np.linalg.inv(b)@c@np.linalg.inv(d))/2
        np.testing.assert_allclose(trace(a,b,c,d),expected,rtol=1e-12)
        np.testing.assert_allclose(trace(*(np.stack([v,v]) for v in self.m)),[expected,expected])


if __name__ == '__main__':
    unittest.main()

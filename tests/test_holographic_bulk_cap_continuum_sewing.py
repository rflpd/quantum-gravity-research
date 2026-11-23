import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_continuum_sewing as sewing


class ContinuumSewingFactors(unittest.TestCase):
    def test_odd_extension_and_cross_covariance(self):
        rng=np.random.default_rng(123)
        h=rng.normal(size=(7,5))+1j*rng.normal(size=(7,5))
        weights=np.arange(1,6)/15
        total,conditional,joined=sewing.covariances(h,weights)
        odd=h-h.conj()
        explicit=(odd*weights)@odd.conj().T
        np.testing.assert_allclose(conditional,explicit.real,atol=1e-13)
        np.testing.assert_allclose(total,conditional+joined,atol=1e-13)

    def test_real_and_imaginary_controls(self):
        real=np.array([[1.,2.],[3.,4.]])
        weights=np.array([.3,.7])
        total,conditional,joined=sewing.covariances(real,weights)
        np.testing.assert_array_equal(conditional,np.zeros((2,2)))
        np.testing.assert_allclose(joined,total)
        total,conditional,joined=sewing.covariances(1j*real,weights)
        np.testing.assert_allclose(conditional,2*total)
        np.testing.assert_allclose(joined,-total)

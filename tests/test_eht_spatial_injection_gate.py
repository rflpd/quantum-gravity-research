import unittest
import numpy as np
from scripts.eht_spatial_injection_gate import sky, sample, matrices, simulated_features


class InjectionTests(unittest.TestCase):
    def test_zero_spacing_flux_and_physical_polarization(self):
        m = sky(.4,.3)
        z = np.zeros(1)
        i = sample(m,z,z,'I')
        q = sample(m,z,z,'Q')
        u = sample(m,z,z,'U')
        np.testing.assert_allclose(i,.6)
        self.assertLessEqual(float(np.hypot(q.real,u.real)[0]),.2*.6+1e-12)
        self.assertTrue(all(p['pol_frac']==.2 and p['F0']>0 for p in m.params))

    def test_hermitian_reversal(self):
        m = sky(.4,.3)
        u,v = np.array([1e9,3e9]),np.array([2e9,1e9])
        np.testing.assert_allclose(matrices(m,-u,-v),matrices(m,u,v).conj().swapaxes(-1,-2))

    def test_duplicate_cycles_share_noise(self):
        means = [np.tile(np.eye(2,dtype=complex),(4,1,1))]
        sigma = [np.full((4,2,2),.1)]
        spec = ([0,1,2,3],[False]*4)
        f = simulated_features(means,sigma,[[spec,spec]],np.random.default_rng(12),16)
        np.testing.assert_array_equal(f[:,0],f[:,1])
        np.testing.assert_array_equal(f[:,2],f[:,3])


if __name__=='__main__':
    unittest.main()

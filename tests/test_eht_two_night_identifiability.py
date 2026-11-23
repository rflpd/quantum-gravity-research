import unittest
import numpy as np
from scripts.eht_two_night_identifiability import residualize
from scripts.eht_spatial_injection_gate import sky, matrices


class TwoNightTests(unittest.TestCase):
    def test_cached_visibility_slices_match_individual_evaluations(self):
        u=np.array([1e9,2e9,3e9,4e9])
        v=np.array([-2e9,1e9,-1e9,3e9])
        model=sky(.4,.001)
        all_rows=matrices(model,u,v)
        np.testing.assert_array_equal(all_rows[[1,3]],matrices(model,u[[1,3]],v[[1,3]]))

    def test_added_nuisance_cannot_increase_information(self):
        rng=np.random.default_rng(18)
        signal=rng.normal(size=(80,2))
        nuisance=rng.normal(size=(80,8))
        a=residualize(signal,nuisance[:,:4])
        b=residualize(signal,nuisance)
        self.assertGreaterEqual(np.linalg.eigvalsh(a.T@a-b.T@b).min(),-1e-10)

    def test_null_phase_rotation_preserves_information_eigenvalues(self):
        rng=np.random.default_rng(21)
        signal=rng.normal(size=(80,2))
        nuisance=rng.normal(size=(80,8))
        q=np.array([[np.cos(.7),-np.sin(.7)],[np.sin(.7),np.cos(.7)]])
        a=residualize(signal,nuisance)
        b=residualize(signal@q,nuisance)
        np.testing.assert_allclose(np.linalg.eigvalsh(a.T@a),np.linalg.eigvalsh(b.T@b))


if __name__=='__main__':
    unittest.main()

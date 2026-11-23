import unittest
import numpy as np
from scripts.gme_channel_baseline import unitary_choi,choi_action,partial_transpose,partial_transpose_loop,matrix_unit


class ChannelBaselineTests(unittest.TestCase):
    def test_general_complex_unitary_indexing(self):
        rng = np.random.default_rng(10501)
        u,_ = np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))
        j = unitary_choi(u)
        for a in range(4):
            for b in range(4):
                e = matrix_unit(a,b)
                np.testing.assert_allclose(choi_action(j,e),u@e@u.conj().T,atol=1e-14)
        np.testing.assert_allclose(np.trace(j.reshape(4,4,4,4),axis1=0,axis2=2),np.eye(4),atol=1e-14)

    def test_bell_and_product_ppt(self):
        for psi,minimum in ((np.array([1,0,0,1])/np.sqrt(2),-.5),(np.array([1,0,0,0]),0.)):
            rho = np.outer(psi,psi.conj())
            np.testing.assert_allclose(partial_transpose(rho),partial_transpose_loop(rho))
            np.testing.assert_allclose(partial_transpose(partial_transpose(rho)),rho)
            self.assertAlmostEqual(np.linalg.eigvalsh(partial_transpose(rho)).min(),minimum)

    def test_dephasing_is_not_exact_coherence_channel(self):
        j = sum(unitary_choi(matrix_unit(i,i)) for i in range(4))
        np.testing.assert_allclose(choi_action(j,matrix_unit(0,1)),0)
        for i in range(4):
            np.testing.assert_allclose(choi_action(j,matrix_unit(i,i)),matrix_unit(i,i))

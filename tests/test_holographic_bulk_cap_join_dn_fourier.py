import sys
from pathlib import Path
import unittest
import numpy as np
from scipy.integrate import quad

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_join_dn_fourier as fourier


class FourierChecks(unittest.TestCase):
    def test_matrix_matches_original(self):
        dn=fourier.dn
        old=dn.T,dn.Z,dn.radial
        try:
            dn.T,dn.Z,dn.radial=8.,10.,fourier.decay
            prepared=fourier.prepare_form(12,128)
            for k in (0.,.7,12.):
                np.testing.assert_allclose(fourier.form_at(k,prepared),
                                           dn.form_matrix(k,12,128),rtol=1e-13,atol=1e-16)
        finally:
            dn.T,dn.Z,dn.radial=old

    def test_gaussian_fourier_measure(self):
        k,w=fourier.dn.quadrature(0.,64.,192)
        result=fourier.integrate_even(np.ones_like(k),k,w)
        self.assertAlmostEqual(result,-np.sqrt(np.pi)/fourier.dn.ELL,places=10)

    def test_tail_normalization(self):
        ell=fourier.dn.ELL
        cstar=np.sqrt(np.pi)/2*(np.exp(-2)+.75)
        for cutoff in (1.,10.,30.):
            integral=quad(lambda k:np.exp(-ell**2*k*k),cutoff,np.inf,epsabs=1e-13)[0]
            independent=261*cstar/(np.sqrt(np.pi)*ell)*integral
            self.assertAlmostEqual(fourier.fourier_tail(cutoff)/independent,1.,places=8)

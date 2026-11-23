import unittest
import numpy as np
from scripts.gme_channel_robustness import error_bound,combined_error,evaluate


class RobustnessTests(unittest.TestCase):
    def test_bound_small_error_and_invalid(self):
        for e in (0.,.001,.1,.5):
            self.assertAlmostEqual(error_bound(e),3*e/np.sqrt(2))
        for e in (-1,np.nan,2.1):
            with self.assertRaises(ValueError):
                error_bound(e)

    def test_dephased_and_ideal(self):
        u = np.diag([1.,1.,1.,-1.])
        ideal = np.outer(np.diag(u),np.diag(u).conj())
        self.assertTrue(evaluate(ideal,u)['certifies'])
        result = evaluate(np.eye(4),u)
        self.assertFalse(result['certifies'])
        self.assertAlmostEqual(result['ppt_min'],.25)

    def test_amplitude_phase_combination(self):
        a,b=.02,.1
        for mu in (1-a,1.):
            for phase in (-b,0,b):
                self.assertLessEqual(abs(mu*np.exp(1j*phase)-1),combined_error(a,b))

    def test_complex_gram_controls(self):
        rng=np.random.default_rng(10511)
        for scale in (.001,.05,.3):
            vectors=np.ones((4,4),dtype=complex)+scale*(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))
            vectors/=np.linalg.norm(vectors,axis=1)[:,None]
            u=np.diag(np.exp(1j*np.array([0.,.2,.5,1.])))
            phase=np.outer(np.diag(u),np.diag(u).conj())
            self.assertTrue(evaluate(phase*(vectors@vectors.conj().T),u)['passed'])

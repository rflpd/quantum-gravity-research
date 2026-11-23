from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import quantum_cubic_remainder as cubic
import audit_cubic_remainder_replay as replay


class CubicRemainderTests(unittest.TestCase):
    def test_replay_allows_roundoff(self):
        self.assertTrue(replay.differences(1.,1.+1e-14,'/D')[0]['passed'])

    def test_replay_rejects_physical_drift(self):
        self.assertFalse(replay.differences(1.,1.+1e-6,'/D')[0]['passed'])
        self.assertFalse(replay.differences(True,False,'/check')[0]['passed'])

    def test_replay_rejects_missing_structure(self):
        self.assertFalse(replay.differences({'D':1.},{})[0]['passed'])
        self.assertFalse(replay.differences([1.,2.],[1.])[0]['passed'])

    def test_commuting_cubic(self):
        p,d = np.array([.3,.7]),np.array([.02,-.02])
        row = cubic.cubic_integrals(np.diag(p),np.diag(d))
        self.assertAlmostEqual(row['M3'],np.sum(abs(d)**3/(2*p*p)),places=12)

    def test_homogeneity(self):
        sigma = np.diag([.3,.7])
        delta = np.array([[.02,.01j],[-.01j,-.02]])
        a = cubic.cubic_integrals(sigma,delta)['M3']
        b = cubic.cubic_integrals(sigma,delta/2)['M3']
        self.assertAlmostEqual(a/b,8.,places=10)

    def test_unitary_invariance(self):
        sigma = np.diag([.3,.7])
        delta = np.array([[.02,.01j],[-.01j,-.02]])
        unitary = np.array([[1,1j],[1j,1]])/np.sqrt(2)
        a = cubic.cubic_integrals(sigma,delta)['M3']
        b = cubic.cubic_integrals(unitary@sigma@unitary.conj().T,unitary@delta@unitary.conj().T)['M3']
        self.assertAlmostEqual(a/b,1.,places=10)

    def test_j_endpoints_and_invalid(self):
        self.assertAlmostEqual(cubic.j_factor(0),1/3)
        self.assertEqual(cubic.j_factor(1),1.)
        for a in (-.1,1.1):
            with self.assertRaises(ValueError):
                cubic.j_factor(a)

    def test_hierarchical_reference(self):
        sigma = np.diag([1e-30,1-1e-30])
        delta = np.array([[0,1e-16],[1e-16,0]])
        self.assertTrue(np.isfinite(cubic.hessian(sigma,delta)))

    def test_noncommuting_derivative(self):
        row = cubic.control_case(3,.5)
        self.assertLess(row['derivative_relative_error'],2e-6)
        self.assertLess(row['remainder'],row['bound'])


if __name__=='__main__':
    unittest.main()

"""Supplement to frozen Ward report: finite joint field/kernel transport."""
import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_join_ward as ward


class JointPullbackTests(unittest.TestCase):
    def test_finite_joint_invariance(self):
        z, wz = ward.grid(.2, .8, 48)
        x, wx = ward.grid(-.6, .6, 64)
        Z, X = np.meshgrid(z, x, indexing='ij')
        measure = np.outer(wz, wx)
        v, dv = ward.vector(Z, X)

        def psi(xx):
            return (((Z-.7)**2+xx*xx+.8**2)**-.5-
                    ((Z+.7)**2+xx*xx+.8**2)**-.5)/(4*np.pi)

        for sx, sy in ((.1, -.3), (-.7, -.9)):
            original = np.sum(measure*ward.adjoint(Z, X, sx, sy)*psi(X))
            for epsilon in (-.02, .01, .02):
                jacobian = 1+epsilon*dv
                self.assertTrue(np.all(jacobian>0))
                moved = X+epsilon*v
                transformed = np.sum(measure*jacobian*ward.adjoint(Z, moved, sx, sy)*psi(moved))
                self.assertLess(abs(transformed-original)/abs(original), 1e-12)

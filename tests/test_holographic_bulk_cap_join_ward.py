import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_cap_join_ward as ward


class JoinWardTests(unittest.TestCase):
    def test_vector_jacobian(self):
        z, x = np.array([.3, .5, .7]), np.array([-.4, .1, .3])
        _, derivative = ward.vector(z, x)
        step = 1e-6
        measured = (ward.vector(z, x+step)[0]-ward.vector(z, x-step)[0])/(2*step)
        np.testing.assert_allclose(measured, derivative, atol=1e-9)

    def test_compact_integration_by_parts(self):
        z, x = ward.grid(.2, .8, 32)[0], ward.grid(-.6, .6, 48)[0]
        wz, wx = ward.grid(.2, .8, 32)[1], ward.grid(-.6, .6, 48)[1]
        Z, X = np.meshgrid(z, x, indexing='ij')
        v, dv = ward.vector(Z, X)
        sx, sy = .1, -.4
        B = ward.adjoint(Z, X, sx, sy)
        Bx = -5*(X-sx)*B/(Z*Z+(X-sx)**2+sy*sy)
        psi = np.exp(-Z*Z-X*X)
        derivative = -2*X*psi
        measure = np.outer(wz, wx)
        residual = np.sum(measure*((dv*B+v*Bx)*psi+B*v*derivative))
        self.assertLess(abs(residual), 1e-12)

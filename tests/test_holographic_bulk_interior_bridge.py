import sys
import unittest
from pathlib import Path

import sympy as s
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_interior_bridge as bridge


class InteriorBridgeTests(unittest.TestCase):
    def test_normal_gauge_components(self):
        z,x,c = s.symbols('z x C',positive=True)
        f,a,b = [s.Function(name)(z,x) for name in ('F','A','B')]
        eta_z,eta_x = c*z*a/2,c*s.diff(b,x)/4
        normal = c*f+2*s.diff(eta_z,z)-2*eta_z/z
        mixed = s.diff(eta_x,z)+s.diff(eta_z,x)
        self.assertEqual(s.simplify(normal.subs(s.diff(a,z),-f/z)),0)
        self.assertEqual(s.simplify(mixed.subs(s.diff(b,x,z),-2*z*s.diff(a,x))),0)

    def test_radial_derivative(self):
        z,x,c = s.symbols('z x C',positive=True)
        f,a,b = [s.Function(name)(z,x) for name in ('F','A','B')]
        q = c*(f-a)+c*s.diff(b,x,2)/2
        actual = s.diff(q,z).subs({s.diff(a,z):-f/z,s.diff(b,x,2,z):-2*z*s.diff(a,x,2)})
        expected = c*(s.diff(f,z)+f/z)-c*z*s.diff(a,x,2)
        self.assertEqual(s.simplify(actual-expected),0)

    def test_boundary_integrals(self):
        t,rho = s.symbols('t rho',positive=True)
        self.assertEqual(s.simplify(s.integrate(t*t/(t*t+rho*rho)**3,(t,0,s.oo))-s.pi/(16*rho**3)),0)
        self.assertEqual(s.simplify(s.integrate(t**4/(t*t+rho*rho)**3,(t,0,s.oo))-3*s.pi/(16*rho)),0)

    def test_boundary_tensor_is_not_zero(self):
        target = bridge.boundary_metric(.2,0.)
        self.assertGreater(np.linalg.norm(target),1e-5)
        self.assertLess(np.trace(target),0.)


if __name__ == '__main__':
    unittest.main()

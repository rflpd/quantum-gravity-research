"""Fixed-minimal-mass action variation before regulator removal."""

import unittest
import sympy as s


class ScalarRadialActionTests(unittest.TestCase):
    def setUp(self):
        self.z, self.x, self.y, self.e = s.symbols('z x y e', positive=True)
        z, x, y = self.z, self.x, self.y
        self.psi = s.Function('psi')(z, x, y)
        self.v = s.Matrix([[s.Function('a')(z), s.Function('b')(z)],
                           [s.Function('b')(z), s.Function('c')(z)]])

    def test_scalar_action_variation(self):
        z, e, p, v = self.z, self.e, self.psi, self.v
        grad = s.Matrix([s.diff(p, self.x), s.diff(p, self.y)])
        m = s.eye(2)+e*v
        root = s.sqrt(m.det())
        reduced = root*(s.diff(p, z)**2+(grad.T*m.inv()*grad)[0])/2-s.diff(root, z)*p*p/(4*z)
        expected = (s.trace(v)*(s.diff(p, z)**2+(grad.T*grad)[0])/4
                    -(grad.T*v*grad)[0]/2-s.diff(s.trace(v), z)*p*p/(8*z))
        self.assertEqual(s.simplify(s.diff(reduced, e).subs(e, 0)-expected), 0)

    def test_integration_by_parts_matches_minimal_stress(self):
        z, p, v = self.z, self.psi, self.v
        grad = s.Matrix([s.diff(p, self.x), s.diff(p, self.y)])
        trace = s.trace(v)
        variation = (trace*(s.diff(p, z)**2+(grad.T*grad)[0])/4
                     -(grad.T*v*grad)[0]/2-s.diff(trace, z)*p*p/(8*z))
        phi = s.sqrt(z)*p
        norm = z*z*(s.diff(phi, z)**2+s.diff(phi, self.x)**2+s.diff(phi, self.y)**2)
        stress = z*grad*grad.T-s.eye(2)*(norm-s.Rational(3, 4)*phi*phi)/(2*z*z)
        canonical = -s.trace(stress*v)/(2*z)
        endpoint = -trace*p*p/(8*z)
        self.assertEqual(s.simplify(variation-canonical-s.diff(endpoint, z)), 0)


if __name__ == '__main__':
    unittest.main()

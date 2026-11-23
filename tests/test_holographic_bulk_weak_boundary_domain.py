"""Exact radial Green identity; not a full gravitational-action test."""

import unittest
import sympy as s


class WeakBoundaryDomainTests(unittest.TestCase):
    def setUp(self):
        self.z = s.symbols('z', positive=True)
        self.q = s.Matrix([[s.Function('a')(self.z), s.Function('b')(self.z)],
                           [s.Function('b')(self.z), s.Function('c')(self.z)]])
        self.v = s.Matrix([[s.Function('d')(self.z), s.Function('e')(self.z)],
                           [s.Function('e')(self.z), s.Function('f')(self.z)]])

    @staticmethod
    def contract(a, b):
        return s.trace(a.T*b)

    def c(self, a, b):
        return s.trace(a)*s.trace(b)-self.contract(a, b)

    def operator(self, q):
        evolution = q.diff(self.z, 2)-q.diff(self.z)/self.z
        return (s.eye(2)*s.trace(evolution)-evolution)/2

    def test_green_identity(self):
        q, v, z = self.q, self.v, self.z
        boundary = (self.c(v, q.diff(z))-self.c(q, v.diff(z)))/(2*z)
        bulk = (self.contract(v, self.operator(q))
                -self.contract(q, self.operator(v)))/z
        self.assertEqual(s.simplify(bulk-s.diff(boundary, z)), 0)

    def test_weak_bilinear(self):
        q, v, z = self.q, self.v, self.z
        boundary = self.c(v, q.diff(z))/(2*z)
        weak = -self.c(v.diff(z), q.diff(z))/(2*z)
        self.assertEqual(s.simplify(self.contract(v, self.operator(q))/z
                                   -weak-s.diff(boundary, z)), 0)

    def test_dirichlet_value_not_normal_jet(self):
        a, b, c, d, e, f = s.symbols('a b c d e f')
        wall = s.symbols('wall', positive=True)
        qwall = s.Matrix([[a, b], [b, c]])
        vprime = s.Matrix([[d, e], [e, f]])
        concomitant = -self.c(qwall, vprime)/(2*wall)
        self.assertEqual(s.simplify(concomitant-(-a*f+2*b*e-c*d)/(2*wall)), 0)
        self.assertEqual(concomitant.subs({a: 0, b: 0, c: 0}), 0)
        self.assertEqual(s.solve([s.diff(concomitant, x) for x in (d, e, f)],
                                 (a, b, c)), {a: 0, b: 0, c: 0})


if __name__ == '__main__':
    unittest.main()

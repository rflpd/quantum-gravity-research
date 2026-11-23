import unittest

import sympy as s


class CapZeroTests(unittest.TestCase):
    def test_zero_mode_freedom(self):
        z,w,a,b = s.symbols('z w a b',positive=True)
        D = s.Matrix([[a,b],[b,-a]])
        q = (z*z-w*w)*D/(2*w)
        self.assertEqual(q.subs(z,w),s.zeros(2))
        self.assertEqual(q.diff(z).subs(z,w),D)
        self.assertEqual(q.diff(z,2)-q.diff(z)/z,s.zeros(2))
        self.assertEqual(s.trace(q),0)

    def test_directional_basis_shear(self):
        a,b,theta = s.symbols('a b theta',real=True)
        L = s.Matrix([s.cos(theta),s.sin(theta)])
        T = s.Matrix([-s.sin(theta),s.cos(theta)])
        self.assertEqual(s.simplify((L.T*s.diag(a,b)*T)[0]-(b-a)*s.sin(theta)*s.cos(theta)),0)


if __name__ == '__main__':
    unittest.main()

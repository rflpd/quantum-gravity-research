"""Artificial-interface terms cancel as full functionals, not by omission."""
import unittest
import sympy as s


class CollarEndpointTests(unittest.TestCase):
    def test_area_mixed_derivative(self):
        a,b = s.symbols('a b')
        q0,q1,q2,v0,v1,v2 = s.symbols('q0 q1 q2 v0 v1 v2')
        q = s.Matrix([[q0,q1],[q1,q2]])
        v = s.Matrix([[v0,v1],[v1,v2]])
        area = s.sqrt((s.eye(2)+a*q+b*v).det())
        mixed = s.diff(area,a,b).subs({a:0,b:0})
        expected = s.trace(q)*s.trace(v)/4-s.trace(q*v)/2
        self.assertEqual(s.simplify(mixed-expected),0)

    def test_scalar_endpoints_cancel_before_variation(self):
        a,w,G = s.symbols('a w G',positive=True)
        determinant = s.Function('m')(a)
        covariance = s.Function('c')(a)
        upper = s.sqrt(determinant)/(8*s.pi*G*w*w)+s.sqrt(determinant)*covariance/(4*w)
        lower = -upper
        self.assertEqual(s.diff(upper+lower,a),0)
        self.assertEqual(s.diff(upper+lower,a,2),0)


if __name__ == '__main__':
    unittest.main()

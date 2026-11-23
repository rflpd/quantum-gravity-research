import unittest
import sympy as s


class CapLogTests(unittest.TestCase):
    def test_gaussian_pair_normalization(self):
        ell = s.symbols('ell',positive=True)
        x = s.symbols('x',real=True)
        one_axis = s.integrate(s.exp(-2*x*x/ell**2),(x,-s.oo,s.oo))
        both_caps = 2*one_axis**2/(2*s.pi*ell**2)**4
        self.assertEqual(s.simplify(both_caps-1/(16*s.pi**3*ell**6)),0)

    def test_partial_log_sign_and_factor(self):
        G,A,z = s.symbols('G A z',positive=True)
        C = 16*s.pi**2*G/s.sqrt(2)
        q1 = C*A*s.eye(2)
        q = z*q1
        force = -q1/z
        def pair(a,b):
            return s.trace(a)*s.trace(b)-s.trace(a*b)
        density = -(pair(s.diff(q,z),s.diff(q,z))+2*pair(q,force))/(64*s.pi*G*z)
        self.assertEqual(s.simplify(z*density-4*s.pi**3*G*A*A),0)


if __name__ == '__main__':
    unittest.main()

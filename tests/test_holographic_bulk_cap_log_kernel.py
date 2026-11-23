"""Leading minimal-stress residue versus normalizable open-join data."""
import unittest
import sympy as s


class CapLogKernelTests(unittest.TestCase):
    def test_gravitational_indicial_roots(self):
        z = s.symbols('z',positive=True)
        r = s.symbols('r',real=True)
        power = z**r
        indicial = s.simplify((s.diff(power,z,2)-s.diff(power,z)/z)*z**(2-r))
        self.assertEqual(s.factor(indicial),r*(r-2))
        self.assertEqual(indicial.subs(r,1),-1)
        particular = z*z*s.log(z)/2
        self.assertEqual(s.simplify(s.diff(particular,z,2)-s.diff(particular,z)/z),1)

    def test_normalizable_response_does_not_change_residue(self):
        z = s.symbols('z',positive=True)
        a,b,ax,ay,bx,by = s.symbols('a b ax ay bx by',real=True)
        phi = s.sqrt(z)*a+z**s.Rational(3,2)*b
        grad = s.Matrix([s.diff(phi,z),s.sqrt(z)*ax+z**s.Rational(3,2)*bx,
                         s.sqrt(z)*ay+z**s.Rational(3,2)*by])
        g = s.eye(3)/z**2
        trace = z*z*grad.dot(grad)-s.Rational(3,4)*phi**2
        stress = grad*grad.T-g*trace/2
        leading = stress.applyfunc(lambda v:s.limit(z*v,z,0,dir='+'))
        self.assertEqual(leading,s.diag(a*a/2,a*a/4,a*a/4))

    def test_conditional_mean_cross_term_has_no_residue(self):
        z,t = s.symbols('z t',positive=True)
        a,b = s.symbols('a b',real=True)
        phi = z**s.Rational(3,2)*b+t*s.sqrt(z)*a
        radial = s.diff(phi,z)**2/2+s.Rational(3,8)*phi**2/z**2
        linear = s.diff(radial,t).subs(t,0)
        self.assertEqual(s.limit(z*linear,z,0,dir='+'),0)


if __name__ == '__main__':
    unittest.main()

"""Full cutoff Lie tensor and infrared tangential-vector diagnostic."""
import unittest
import sympy as s


class CapInfraredTests(unittest.TestCase):
    def test_full_fourier_lie_tensor(self):
        z,p = s.symbols('z p',positive=True)
        sig,eL,eT = s.symbols('sig eL eT')
        f = s.Function('f')(z)
        F = s.Function('F')(p*z)
        xi = s.Matrix([f*z*sig,f*(eL*F-z*z*s.I*p*sig/2),f*eT*F])
        g = s.eye(3)/z**2
        def derivative(v,a):
            return s.diff(v,z) if a==0 else (s.I*p*v if a==1 else 0)
        lie = s.zeros(3)
        for a in range(3):
            for b in range(3):
                lie[a,b] = s.simplify(z*z*(xi[0]*s.diff(g[a,b],z)+
                    sum(g[c,b]*derivative(xi[c],a)+g[a,c]*derivative(xi[c],b) for c in range(3))))
        expected = s.Matrix([
            [2*z*s.diff(f,z)*sig,s.diff(f,z)*(eL*F-z*z*s.I*p*sig/2)+f*eL*s.diff(F,z),
             s.diff(f,z)*eT*F+f*eT*s.diff(F,z)],
            [0,f*(-2*sig+2*s.I*p*eL*F+z*z*p*p*sig),f*s.I*p*eT*F],
            [0,0,-2*f*sig]])
        for a in range(3):
            for b in range(a,3):
                self.assertEqual(s.simplify(lie[a,b]-expected[a,b]),0)

    def test_anisotropic_inverse_momentum(self):
        a,b,t = s.symbols('a b t',real=True)
        e = s.Matrix([s.cos(t),s.sin(t)])
        transverse = s.Matrix([-s.sin(t),s.cos(t)])
        c0 = s.diag(a,b)
        ll,tt,lt = (e.dot(c0*e),transverse.dot(c0*transverse),e.dot(c0*transverse))
        norm = s.trigsimp((ll-tt)**2/4+lt**2)
        self.assertEqual(s.simplify(s.expand_trig(norm)-(a-b)**2/4),0)


if __name__ == '__main__':
    unittest.main()

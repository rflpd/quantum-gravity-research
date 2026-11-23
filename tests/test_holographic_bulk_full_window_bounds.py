import unittest

import sympy as sp


class FullWindowBoundTests(unittest.TestCase):
    def test_mixed_source_identity(self):
        t,u,z=sp.symbols('t u z',positive=True)
        f=sp.Function('F')(t,u)
        box_f=-4*(sp.diff(f,u)+u*sp.diff(f,u,2))
        q=-sp.pi*z**3*sp.diff(f,u,2).subs(u,z*z)
        mixed=sp.diff(q,t,z)+sp.diff(q,t)/z
        representation=(sp.pi*z*z/2*sp.diff(box_f,t,u)).subs(u,z*z)
        self.assertEqual(sp.simplify(mixed-representation),0)

    def test_integrable_majorants(self):
        x,z=sp.symbols('x z',positive=True)
        self.assertEqual(sp.integrate(1/(z*z+x*x),(x,-sp.oo,sp.oo)),sp.pi/z)
        self.assertEqual(sp.integrate(1/(z*z+x*x)**sp.Rational(3,2),(x,-sp.oo,sp.oo)),2/z**2)

    def test_massless_scalar_cancels(self):
        d0,d3,d4,gc3=sp.symbols('D0 D3 D4 gC3')
        longitudinal=(d0-d4)/2
        scalar=-(d0-d3+gc3)/2
        self.assertEqual(sp.expand(longitudinal+scalar-(d3-gc3-d4)/2),0)


if __name__=='__main__':
    unittest.main()

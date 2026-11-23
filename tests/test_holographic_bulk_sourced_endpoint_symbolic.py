"""Exact UV moments behind the sourced Green endpoint, not a fitted limit."""
import unittest

import sympy as sp


class SourcedEndpointSymbolicTests(unittest.TestCase):
    def test_angular_moments(self):
        theta=sp.symbols('theta',real=True)
        moment=sp.integrate(sp.cos(2*theta)*sp.sin(theta)**2,(theta,0,2*sp.pi))/(2*sp.pi)
        self.assertEqual(moment,-sp.Rational(1,4))
        self.assertEqual(sp.Rational(1,4)+moment/8,sp.Rational(7,32))
        self.assertEqual(moment/4,-sp.Rational(1,16))

    def test_uv_radial_moment(self):
        u,e,p=sp.symbols('u e p',positive=True)
        result=e/(2*sp.pi)*sp.integrate(sp.exp(-2*e*u)*(
            7*p*p/sp.Integer(32)-e*u*p*p/16),(u,0,sp.oo))
        self.assertEqual(sp.simplify(result-3*p*p/(64*sp.pi)),0)


if __name__=='__main__':
    unittest.main()

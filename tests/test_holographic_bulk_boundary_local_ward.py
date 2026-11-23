import unittest

import sympy as sp


class LocalBoundaryWardTests(unittest.TestCase):
    def test_complete_classical_measure_terms(self):
        x,a=sp.symbols('x a')
        phi,pi,j=[sp.Function(name)(x) for name in ('phi','pi','J')]
        flux=(pi-phi/2)*sp.diff(phi,x)
        measure=phi**2/4-phi*pi+a*j*pi**2
        expected=(-phi+2*a*j*pi)*sp.diff(pi,x)+a*pi**2*sp.diff(j,x)
        self.assertEqual(sp.expand(flux+sp.diff(measure,x)-expected),0)

    def test_scalar_counterterm_cannot_be_omitted(self):
        x,a=sp.symbols('x a')
        pi,j=[sp.Function(name)(x) for name in ('pi','J')]
        phi=2*a*j*pi
        flux=(pi-phi/2)*sp.diff(phi,x)
        incomplete=-phi*pi+a*j*pi**2
        leftover=sp.expand(flux+sp.diff(incomplete,x)-a*pi**2*sp.diff(j,x))
        self.assertEqual(sp.simplify(leftover+phi*sp.diff(phi,x)/2),0)
        self.assertNotEqual(leftover,0)


if __name__=='__main__':
    unittest.main()

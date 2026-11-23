"""Independent geometric checks, not a proof of distributional bounds."""

import unittest

import sympy as s


class RindlerGraphTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rho, cls.tau, cls.xi = s.symbols('rho tau xi', real=True, positive=True)
        r, t, x = cls.rho, cls.tau, cls.xi
        cls.chart = s.Matrix([s.exp(x)*r, s.exp(x)*s.sqrt(1-r*r)*s.sinh(t),
                              s.exp(x)*s.sqrt(1-r*r)*s.cosh(t)])
        cls.jacobian = cls.chart.jacobian([r, t, x])
        cls.point = {r: s.Rational(1, 3), t: s.log(2), x: s.log(3)}
        cls.j = cls.jacobian.subs(cls.point).applyfunc(s.simplify)
        cls.y = cls.chart.subs(cls.point).applyfunc(s.simplify)

    def test_metric_and_volume(self):
        rho = self.point[self.rho]
        z = self.y[0]
        g = s.diag(1, -1, 1)/z**2
        expected = s.diag(1/(rho**2*(1-rho**2)), -(1-rho**2)/rho**2, 1/rho**2)
        self.assertEqual((self.j.T*g*self.j-expected).applyfunc(s.simplify), s.zeros(3))
        self.assertEqual(s.simplify(self.j.det()/z**3), rho**-3)

    def test_directed_normal_density(self):
        z, t, x = s.symbols('z t x', real=True)
        inverse = z/s.sqrt(z*z+x*x-t*t)
        gradient = s.Matrix([s.diff(inverse, a) for a in (z, t, x)])
        substitutions = dict(zip((z, t, x), self.y))
        lhs = gradient.subs(substitutions).applyfunc(s.simplify)/self.point[self.rho]**3
        epsilon = self.point[self.rho]
        h = epsilon*s.sqrt(x*x-t*t)/s.sqrt(1-epsilon**2)
        normal = s.Matrix([1, -s.diff(h, t), -s.diff(h, x)]).subs(substitutions)
        omega = s.exp(self.point[self.xi])
        rhs = (1-epsilon**2)*omega**2/self.y[0]**3*normal
        self.assertEqual((lhs-rhs).applyfunc(s.simplify), s.zeros(3, 1))

    def test_full_tilted_tensor_flux(self):
        tensor = s.Matrix([[2, 3, -1], [3, -2, 4], [-1, 4, 5]])
        gradient = s.Matrix([s.Rational(1, 2), -2, 3])
        rho = self.point[self.rho]
        transformed = self.j.T*tensor*self.j
        dg = self.j.T*gradient
        rindler = rho*((1-rho**2)**2*transformed[0, 0]*dg[0]
                       -transformed[0, 1]*dg[1]
                       +(1-rho**2)*transformed[0, 2]*dg[2])
        z, t, x = self.y
        ht, hx = -rho*t/(s.sqrt(1-rho**2)*s.sqrt(x*x-t*t)), rho*x/(s.sqrt(1-rho**2)*s.sqrt(x*x-t*t))
        eta = s.diag(1, -1, 1)
        current = eta*tensor*eta*gradient
        poincare = z*(current[0]-ht*current[1]-hx*current[2])
        jacobian = (1-rho**2)*s.exp(2*self.point[self.xi])
        self.assertEqual(s.simplify(rindler-jacobian*poincare), 0)
        wrong = z*current[0]*jacobian
        self.assertNotEqual(s.simplify(rindler-wrong), 0)

    def test_scalar_subleading_coefficient(self):
        rho, tau, xi = self.rho, self.tau, self.xi
        a, b = s.Function('A')(tau, xi), s.Function('B')(tau, xi)
        q = a/rho+rho*b
        wave = ((rho**2-rho**4)*s.diff(q, rho, 2)+(-rho-rho**3)*s.diff(q, rho)
                -rho**2/(1-rho**2)*s.diff(q, tau, 2)+rho**2*s.diff(q, xi, 2)-3*q)
        coefficient = s.limit(wave/rho, rho, 0)
        expected = -a-s.diff(a, tau, 2)+s.diff(a, xi, 2)-4*b
        self.assertEqual(s.simplify(coefficient-expected), 0)


if __name__ == '__main__':
    unittest.main()

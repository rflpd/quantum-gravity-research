"""Uniform lapse pullback and same-cap covariance, not gravity selection."""
import unittest
import sympy as s


class UniformLapseCovarianceTests(unittest.TestCase):
    def test_exact_bulk_is_ads(self):
        z,x,y = coords = s.symbols('z x y',positive=True)
        N = s.Function('N')(y)
        g = s.diag(1,1,N*N)/z**2
        inv = g.inv()
        gamma = [[[s.simplify(sum(inv[a,l]*(s.diff(g[l,c],coords[b])+
                    s.diff(g[l,b],coords[c])-s.diff(g[b,c],coords[l]))/2
                    for l in range(3))) for c in range(3)] for b in range(3)] for a in range(3)]
        for a in range(3):
            for b in range(3):
                ricci = sum(s.diff(gamma[k][a][b],coords[k])-s.diff(gamma[k][a][k],coords[b])+
                    sum(gamma[k][a][b]*gamma[l][k][l]-gamma[l][a][k]*gamma[k][b][l]
                        for l in range(3)) for k in range(3))
                self.assertEqual(s.simplify(ricci+2*g[a,b]),0)

    def test_same_cap_covariance_and_cross_cap_control(self):
        x,y1,y2,c,e = s.symbols('x y1 y2 c e',real=True)
        covariance = (x*x+(y1-y2)**2)**(-s.Rational(3,2))
        same = covariance.subs({y1:y1+e*c,y2:y2+e*c},simultaneous=True)
        self.assertEqual(s.simplify(same-covariance),0)
        cross = covariance.subs({y1:y1+e*c,y2:y2-e*c},simultaneous=True)
        self.assertNotEqual(s.simplify(s.diff(cross,e).subs(e,0)),0)


if __name__ == '__main__':
    unittest.main()

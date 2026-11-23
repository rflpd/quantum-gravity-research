import unittest
import sympy as sp


class TransverseGeometryTests(unittest.TestCase):
    def test_pure_ads_pullback(self):
        z, x, y, p = sp.symbols('z x y p', positive=True)
        coords = (z, x, y)
        g = sp.eye(3)/z**2
        sigma = sp.cos(p*x)
        v = (-z*sigma, -sp.sin(p*x)/p+z*z*sp.diff(sigma, x)/2, 0)
        h = sp.Matrix(3, 3, lambda a, b: sp.simplify(sum(
            v[c]*sp.diff(g[a, b], coords[c])
            +g[c, b]*sp.diff(v[c], coords[a])
            +g[a, c]*sp.diff(v[c], coords[b]) for c in range(3))))
        expected = sp.diag(0, sp.diff(sigma, x, 2), 2*sigma/z**2)
        self.assertEqual(sp.simplify(h-expected), sp.zeros(3))

    def test_graph_plus_tangential_map(self):
        zeta, x, p = sp.symbols('zeta x p', positive=True)
        sigma = sp.cos(p*x)
        tangential = -sp.sin(p*x)/p+zeta**2*sp.diff(sigma, x)/2
        induced_xx = 2*sigma+2*sp.diff(tangential, x)
        self.assertEqual(sp.simplify(induced_xx-zeta**2*sp.diff(sigma, x, 2)), 0)


if __name__ == '__main__':
    unittest.main()

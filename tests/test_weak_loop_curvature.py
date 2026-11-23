"""Exact weak-loop curvature coefficient and varying-coefficient checks."""
from fractions import Fraction as F
from itertools import product
import random
import unittest
from scripts import weak_loop_curvature as loop


class WeakCurvatureTest(unittest.TestCase):
    def fixtures(self, seed):
        rng = random.Random(seed)
        n = range(4)
        def tensor(rank):
            return {i: F(rng.randrange(-3, 4)) for i in product(n, repeat=rank)}
        fields = []
        for _ in range(3):
            f = tensor(2)
            fields.append({i: (f[i]-f[i[::-1]])/2 for i in f})
        h, dh, ddh = tensor(2), tensor(3), tensor(4)
        h = {i: (h[i]+h[i[::-1]])/2 for i in h}
        dh = {i: (dh[i]+dh[i[0], i[2], i[1]])/2 for i in dh}
        ddh = {i: (ddh[i]+ddh[i[1], i[0], i[2], i[3]]
                    +ddh[i[0], i[1], i[3], i[2]]+ddh[i[1], i[0], i[3], i[2]])/4 for i in ddh}
        return fields, h, dh, ddh

    def test_coefficient_and_riemann_symmetries(self):
        for seed in (31, 79):
            for g in ((1, 1, 1, 1), (-1, 1, 1, 1)):
                fields, _, _, hh = self.fixtures(seed)
                f, n = fields[0], range(4)
                z = loop.curvature_coefficient(f, g)
                r = {(a, b, c, d): (hh[a, d, c, b]-hh[a, c, b, d]
                     -hh[b, d, c, a]+hh[b, c, a, d])/2 for a, b, c, d in z}
                ric = {(b, d): sum(g[a]*r[a, b, a, d] for a in n) for b, d in product(n, repeat=2)}
                scalar = sum(g[b]*ric[b, b] for b in n)
                f2 = sum(g[a]*g[b]*f[a, b]**2 for a, b in f)
                ricff = sum(g[a]*g[b]*g[k]*ric[a, b]*f[a, k]*f[b, k]
                            for a, b, k in product(n, repeat=3))
                rff = sum(g[a]*g[b]*g[c]*g[d]*r[a, b, c, d]*f[a, b]*f[c, d]
                          for a, b, c, d in r)
                self.assertEqual(sum(z[i]*r[i] for i in z),
                                 loop.ALPHA*scalar*f2+loop.BETA*ricff+loop.GAMMA*rff)
                derivative = loop.curvature_field_derivative(f, r, g)
                v = fields[1]
                def action(eps):
                    changed = {i: f[i]+eps*v[i] for i in f}
                    # Direct invariant contraction, not the coefficient helper.
                    return (loop.ALPHA*scalar*sum(g[a]*g[b]*changed[a, b]**2 for a, b in f)
                            + loop.BETA*sum(g[a]*g[b]*g[k]*ric[a, b]*changed[a, k]*changed[b, k]
                                            for a, b, k in product(n, repeat=3))
                            + loop.GAMMA*sum(g[a]*g[b]*g[c]*g[d]*r[a, b, c, d]
                                             *changed[a, b]*changed[c, d] for a, b, c, d in r))
                self.assertEqual(sum(derivative[i]*v[i] for i in f), (action(1)-action(-1))/2)
                for a, b, c, d in z:
                    self.assertEqual(z[a, b, c, d], -z[b, a, c, d])
                    self.assertEqual(z[a, b, c, d], z[c, d, a, b])
                    self.assertEqual(z[a, b, c, d]+z[b, c, a, d]+z[c, a, b, d], 0)

    def test_variable_coefficient_integration_by_parts(self):
        for seed in (31, 79):
            fields, h, dh, hh = self.fixtures(seed)
            f, v, w = fields
            n, k = range(4), (1, -2, 3, 2)
            for g in ((1, 1, 1, 1), (-1, 1, 1, 1)):
                # Z is quartic in x for F(x)=f+x*v+x^2*w/2. Stencils exact.
                zs = {x: loop.curvature_coefficient({i: f[i]+x*v[i]+F(x*x, 2)*w[i] for i in f}, g)
                      for x in (-2, -1, 0, 1, 2)}
                z = zs[0]
                z1 = {i: (8*(zs[1][i]-zs[-1][i])-(zs[2][i]-zs[-2][i]))/12 for i in z}
                z2 = {i: (-zs[2][i]+16*zs[1][i]-30*z[i]+16*zs[-1][i]-zs[-2][i])/12 for i in z}
                dz = {(e,)+i: k[e]*z1[i] for e in n for i in z}
                direct = sum(z[a, b, c, d]*(hh[a, d, c, b]-hh[a, c, b, d]
                             -hh[b, d, c, a]+hh[b, c, a, d])/2 for a, b, c, d in z)
                divergence = 2*sum(k[m]*z1[m, b, c, d]*dh[d, b, c]
                                  + z[m, b, c, d]*hh[m, d, b, c]
                                  - k[m]*k[d]*z2[m, b, c, d]*h[b, c]
                                  - k[d]*z1[m, b, c, d]*dh[m, b, c]
                                  for m, b, c, d in z)
                bulk = 2*sum(k[m]*k[d]*z2[m, b, c, d]*h[b, c] for m, b, c, d in z)
                self.assertEqual(direct, divergence+bulk)
                theta = loop.potential(z, dz, h, dh)
                omitted = [2*sum(z[m, b, c, d]*dh[d, b, c] for b, c, d in product(n, repeat=3)) for m in n]
                self.assertNotEqual(theta, omitted)

    def test_einstein_hilbert_normalization(self):
        _, h, dh, _ = self.fixtures(31)
        n, g = range(4), (-1, 1, 1, 1)
        delta = lambda a, b: g[a] if a == b else 0
        z = {(a, b, c, d): F(delta(a, c)*delta(b, d)-delta(a, d)*delta(b, c), 2)
             for a, b, c, d in product(n, repeat=4)}
        dz = {(e,)+i: 0 for e in n for i in z}
        expected = [g[m]*sum(g[b]*(dh[b, m, b]-dh[m, b, b]) for b in n) for m in n]
        self.assertEqual(loop.potential(z, dz, h, dh), expected)


if __name__ == '__main__':
    unittest.main()

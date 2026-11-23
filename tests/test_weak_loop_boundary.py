"""Action-specific boundary checks with exact rational local tensors."""
from fractions import Fraction as F
from itertools import product
import random
import unittest
from scripts import weak_loop_boundary as loop


class WeakLoopBoundaryTest(unittest.TestCase):
    def tensors(self, seed):
        rng = random.Random(seed)
        def make(rank):
            return {i: F(rng.randrange(-4, 5)) for i in product(range(4), repeat=rank)}
        f, t, h, dh = make(2), make(3), make(2), make(3)
        f = {i: (f[i]-f[i[::-1]])/2 for i in f}
        t = {i: (t[i]-t[i[0], i[2], i[1]])/2 for i in t}
        h = {i: (h[i]+h[i[::-1]])/2 for i in h}
        dh = {i: (dh[i]+dh[i[0], i[2], i[1]])/2 for i in dh}
        return f, t, h, dh

    def test_metric_boundary_density_variation(self):
        for seed in (23, 61):
            for g in ((1, 1, 1, 1), (-1, 1, 1, 1)):
                f, t, h, dh = self.tensors(seed)
                original = loop.connection_potential(f, t, h, dh, g)
                reduced = loop.connection_potential(f, t, h, dh, g, True)
                n = range(4)
                trace = sum(g[i]*h[i, i] for i in n)
                def gamma(e, c, a):
                    return g[e]*(dh[c, e, a]+dh[a, e, c]-dh[e, c, a])/2
                def delta_t(c, a, b):
                    return -sum(gamma(e, c, a)*f[e, b]+gamma(e, c, b)*f[a, e] for e in n)
                for m in n:
                    current = loop.B*g[m]*sum(g[a]*g[b]*f[a, b]*t[m, a, b]
                                              for a, b in product(n, repeat=2))
                    # Direct variation of sqrt(|g|) B F^{ab} g^{mc} T_cab.
                    delta = loop.B*sum(
                        -g[m]*g[c]*h[m, c]*g[a]*g[b]*f[a, b]*t[c, a, b]
                        for c, a, b in product(n, repeat=3))
                    delta -= 2*loop.B*g[m]*sum(g[a]*g[e]*g[b]*h[a, e]*f[e, b]*t[m, a, b]
                                                          for a, e, b in product(n, repeat=3))
                    delta += loop.B*g[m]*sum(g[a]*g[b]*f[a, b]*delta_t(m, a, b)
                                             for a, b in product(n, repeat=2))
                    with self.subTest(seed=seed, signature=g, component=m):
                        self.assertEqual(original[m]-reduced[m], delta+trace*current/2)
                    if seed == 23 and g[0] == -1 and m == 0:
                        self.assertNotEqual(original[m]-reduced[m], delta)

    def test_operator_coefficients_by_direct_variation(self):
        f, t, _, _ = self.tensors(23)
        vf, vt, _, _ = self.tensors(61)
        n, g = range(4), (-1, 1, 1, 1)
        # Independent U and delta U, antisymmetric in electromagnetic slots.
        u = {(c, d, a, b): (c+2*d+1)*f[a, b] for c, d, a, b in product(n, repeat=4)}
        vu = {(c, d, a, b): (2*c-d+1)*vf[a, b] for c, d, a, b in product(n, repeat=4)}
        for reduced in (False, True):
            a, b = (loop.A-loop.B, 0) if reduced else (loop.A, loop.B)
            def density(eps):
                return (a*sum(g[c]*g[i]*g[j]*(t[c, i, j]+eps*vt[c, i, j])**2
                              for c, i, j in product(n, repeat=3))
                        + b*sum(g[c]*g[i]*g[j]*(f[i, j]+eps*vf[i, j])
                                *(u[c, c, i, j]+eps*vu[c, c, i, j])
                                for c, i, j in product(n, repeat=3)))
            p, q = loop.coefficients(f, t, g, reduced)
            predicted = sum(p[i]*vt[i] for i in p)+sum(q[i]*vu[i] for i in q)
            predicted += b*sum(g[c]*g[i]*g[j]*u[c, c, i, j]*vf[i, j]
                               for c, i, j in product(n, repeat=3))
            self.assertEqual((density(F(1))-density(F(-1)))/2, predicted)


if __name__ == '__main__':
    unittest.main()

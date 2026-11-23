"""Exact local tensor-jet checks, not an action-specific black-hole solver."""
from fractions import Fraction as F
from itertools import product
import random
import unittest


def check(seed, omit_q_boundary=False):
    rng = random.Random(seed)
    n = range(4)
    sign = [-1, 1, 1, 1]

    def tensor(rank):
        return {i: F(rng.randrange(-3, 4)) for i in product(n, repeat=rank)}

    def antisym(t):
        return {i: (t[i] - t[i[:-2] + (i[-1], i[-2])])/2 for i in t}

    f, df = antisym(tensor(2)), antisym(tensor(3))
    p, dp = antisym(tensor(3)), antisym(tensor(4))
    q, dq, ddq = antisym(tensor(4)), antisym(tensor(5)), antisym(tensor(6))
    # Commuting derivative jets at a flat point; tensor slots remain ordered.
    ddq = {i: (ddq[i] + ddq[(i[1], i[0]) + i[2:]])/2 for i in ddq}
    h, dh, ddh = tensor(2), tensor(3), tensor(4)
    h = {i: (h[i] + h[i[::-1]])/2 for i in h}
    dh = {i: (dh[i] + dh[(i[0], i[2], i[1])])/2 for i in dh}
    ddh = {i: (ddh[i] + ddh[(i[1], i[0], i[2], i[3])]
               + ddh[(i[0], i[1], i[3], i[2])]
               + ddh[(i[1], i[0], i[3], i[2])])/4 for i in ddh}

    def gam(e, i, j):
        return sign[e]*(dh[i, e, j] + dh[j, e, i] - dh[e, i, j])/2

    def dgam(k, e, i, j):
        return sign[e]*(ddh[k, i, e, j] + ddh[k, j, e, i] - ddh[k, e, i, j])/2

    def c(i, a, b):
        return -sum(gam(e, i, a)*f[e, b] + gam(e, i, b)*f[a, e] for e in n)

    def dc(k, i, a, b):
        return -sum(dgam(k, e, i, a)*f[e, b] + gam(e, i, a)*df[k, e, b]
                    + dgam(k, e, i, b)*f[a, e] + gam(e, i, b)*df[k, a, e] for e in n)

    direct = sum(p[i, a, b]*c(i, a, b) for i, a, b in product(n, repeat=3))
    for i, j, a, b in product(n, repeat=4):
        du = dc(i, j, a, b) - sum(
            gam(e, i, j)*df[e, a, b] + gam(e, i, a)*df[j, e, b]
            + gam(e, i, b)*df[j, a, e] for e in n)
        direct += q[i, j, a, b]*du

    def s(i, a, b):
        return p[i, a, b] - sum(dq[d, d, i, a, b] for d in n)

    def ds(k, i, a, b):
        return dp[k, i, a, b] - sum(ddq[k, d, d, i, a, b] for d in n)

    # Only dF is needed: choose independent second F derivatives zero.
    def raw(e, i, j):
        return (-2*sum(s(i, j, b)*f[e, b] for b in n)
                - sum(q[i, j, a, b]*df[e, a, b] for a, b in product(n, repeat=2))
                - 2*sum(q[i, d, j, b]*df[d, e, b] for d, b in product(n, repeat=2)))

    def draw(k, e, i, j):
        return (-2*sum(ds(k, i, j, b)*f[e, b] + s(i, j, b)*df[k, e, b] for b in n)
                - sum(dq[k, i, j, a, b]*df[e, a, b] for a, b in product(n, repeat=2))
                - 2*sum(dq[k, i, d, j, b]*df[d, e, b] for d, b in product(n, repeat=2)))

    w = {(e, i, j): sign[e]*(raw(e, i, j) + raw(e, j, i))/2
         for e, i, j in product(n, repeat=3)}
    dw = {(k, e, i, j): sign[e]*(draw(k, e, i, j) + draw(k, e, j, i))/2
          for k, e, i, j in product(n, repeat=4)}
    boundary = F(0)
    if not omit_q_boundary:
        boundary += sum(dq[m, m, d, a, b]*c(d, a, b) + q[m, d, a, b]*dc(m, d, a, b)
                        for m, d, a, b in product(n, repeat=4))
    boundary += sum(dw[m, k, m, j]*h[k, j] + w[k, m, j]*dh[m, k, j]
                    - (dw[m, m, k, j]*h[k, j] + w[m, k, j]*dh[m, k, j])/2
                    for m, k, j in product(n, repeat=3))
    bulk = sum((-(dw[i, k, i, j] + dw[i, j, i, k])/2 + dw[i, i, k, j]/2)*h[k, j]
               for i, k, j in product(n, repeat=3))
    return direct - bulk - boundary


class MetricConnectionTest(unittest.TestCase):
    def test_exact_four_dimensional_identity(self):
        for seed in (17, 41, 93):
            with self.subTest(seed=seed):
                self.assertEqual(check(seed), 0)

    def test_omitted_q_boundary_detected(self):
        self.assertNotEqual(check(17, omit_q_boundary=True), 0)


if __name__ == '__main__':
    unittest.main()

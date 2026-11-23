"""Weak spinor-loop derivative sector, with common loop prefactor removed.

SI coefficients follow arXiv:0812.4849v1 section 5. These routines do not
evaluate curvature variation, the all-field kernel, or a physical flux.
"""
from fractions import Fraction
from itertools import product


A = -Fraction(1, 180)
B = Fraction(1, 36)


def coefficients(field, gradient, signature, reduced=False):
    """Return P^{cab}, Q^{cdab} in a diagonal orthonormal frame.

    gradient[c,a,b]=nabla_c F_ab. Reduced means F box F integrated by parts.
    """
    n = range(len(signature))
    a, b = (A-B, 0) if reduced else (A, B)
    p = {(c, i, j): 2*a*signature[c]*signature[i]*signature[j]*gradient[c, i, j]
         for c, i, j in product(n, repeat=3)}
    q = {(c, d, i, j): b*(signature[c] if c == d else 0)
         *signature[i]*signature[j]*field[i, j] for c, d, i, j in product(n, repeat=4)}
    return p, q


def connection_potential(field, gradient, h, dh, signature, reduced=False):
    """Connection-only metric potential, excluding explicit R variation."""
    n = range(len(signature))
    p, q = coefficients(field, gradient, signature, reduced)
    b = 0 if reduced else B
    s = {(c, i, j): p[c, i, j]-b*signature[c]*signature[i]*signature[j]*gradient[c, i, j]
         for c, i, j in product(n, repeat=3)}

    def gamma(e, c, i):
        return signature[e]*(dh[c, e, i]+dh[i, e, c]-dh[e, c, i])/2

    def connection(c, i, j):
        return -sum(gamma(e, c, i)*field[e, j]+gamma(e, c, j)*field[i, e] for e in n)

    def raw(e, i, j):
        return (-2*sum(s[i, j, k]*field[e, k] for k in n)
                - sum(q[i, j, a, k]*gradient[e, a, k] for a, k in product(n, repeat=2))
                - 2*sum(q[i, d, j, k]*gradient[d, e, k] for d, k in product(n, repeat=2)))

    w = {(e, i, j): signature[e]*(raw(e, i, j)+raw(e, j, i))/2
         for e, i, j in product(n, repeat=3)}
    return [sum(q[m, d, i, j]*connection(d, i, j) for d, i, j in product(n, repeat=3))
            + sum((w[k, m, j]-w[m, k, j]/2)*h[k, j] for k, j in product(n, repeat=2))
            for m in n]

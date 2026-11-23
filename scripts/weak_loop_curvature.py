"""Curvature derivative of the normalized weak spinor-loop SI bracket."""
from fractions import Fraction as F
from itertools import product


ALPHA, BETA, GAMMA = -F(1, 72), F(1, 180), F(1, 36)


def curvature_coefficient(field, signature):
    """Z^{abcd}=dC/dR_abcd, projected onto algebraic Riemann symmetry.

    R_abcd = g_ce [nabla_a,nabla_b]^e_d; Ric_bd = g^ac R_abcd.
    Ordered-index contraction Z*delta R, no loop prefactor included.
    """
    n = range(len(signature))
    g = lambda a, b: signature[a] if a == b else 0
    raised = {(a, b): signature[a]*signature[b]*field[a, b] for a, b in product(n, repeat=2)}
    f2 = sum(field[i]*raised[i] for i in field)
    m = {(a, b): sum(signature[k]*raised[a, k]*raised[b, k] for k in n)
         for a, b in product(n, repeat=2)}
    z = {}
    for a, b, c, d in product(n, repeat=4):
        fourform = (raised[a, b]*raised[c, d]+raised[a, c]*raised[d, b]
                    + raised[a, d]*raised[b, c])/3
        z[a, b, c, d] = (ALPHA*f2*(g(a, c)*g(b, d)-g(a, d)*g(b, c))/2
                         + BETA*(g(a, c)*m[b, d]-g(b, c)*m[a, d]
                                 -g(a, d)*m[b, c]+g(b, d)*m[a, c])/4
                         + GAMMA*(raised[a, b]*raised[c, d]-fourform))
    return z


def potential(z, dz, h, dh, dimension=4):
    """Theta_R^mu; dz[d,a,b,c,e]=nabla_d Z^{abce}."""
    n = range(dimension)
    return [2*sum(z[m, b, c, d]*dh[d, b, c]-dz[d, m, b, c, d]*h[b, c]
                  for b, c, d in product(n, repeat=3)) for m in n]


def curvature_field_derivative(field, riemann, signature):
    """dC_curvature/dF_ab at fixed metric and lower-index curvature."""
    n = range(len(signature))
    ric = {(b, d): sum(signature[a]*riemann[a, b, a, d] for a in n)
           for b, d in product(n, repeat=2)}
    scalar = sum(signature[b]*ric[b, b] for b in n)
    raised = {(a, b): signature[a]*signature[b]*field[a, b] for a, b in field}
    return {(a, b): 2*ALPHA*scalar*raised[a, b]
            + BETA*sum(signature[a]*ric[a, c]*raised[c, b]
                       -signature[b]*ric[b, c]*raised[c, a] for c in n)
            + 2*GAMMA*signature[a]*signature[b]*sum(
                riemann[a, b, c, d]*raised[c, d] for c, d in product(n, repeat=2))
            for a, b in field}

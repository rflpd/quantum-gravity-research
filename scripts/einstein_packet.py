"""E60. Integer quadrature of rational vacuum images at every |J| >= 23."""
from functools import lru_cache
from math import isqrt
from flint import arb as R, ctx
from einstein_midpoint import sums


@lru_cache(maxsize=96)
def rule(n, prec):
    """Legendre nodes and weights mapped to the unit interval."""
    return [((x+1)/2, w/2) for x, w in
            (R.legendre_p_root(n, k, weight=True) for k in range(n))]


@lru_cache(maxsize=256)
def arithmetic(q, j, prec):
    return sums(q, j)


def block(j, m):
    """One spin orientation. Return (t−j, copies) in the current precision."""
    if type(j) is not int or j < 23 or type(m) is not int or m < 0:
        raise ValueError('spin or block')
    n = 32+isqrt(j)+m*m
    Q = isqrt(isqrt(j+m*m))
    a, b = 2*R.pi()*R(10.5).sqrt(), 2*R.pi()*R(6.5).sqrt()
    for t, w in rule(n, ctx.prec):
        s = t+m
        x = (j+s*s).sqrt()
        total = 0
        for q in range(1, Q+1):
            u, v, z = arithmetic(q, j%q, ctx.prec)
            L, K = (a*x/q).cosh(), (b*x/q).cosh()
            F, G = (a*s/q).cosh(), (b*s/q).cosh()
            total += (u*(L*F+K*G)-v*K*F-z*L*G)/q
        c = total*4*w/x
        value = (c+R(1)/2).floor().unique_fmpz()
        if value is None or not (value > 0 and abs(c-R(value)) < R(1)/2):
            raise ArithmeticError(('count unresolved', j, m))
        yield 2*s*s, int(value)


def levels(j, stop):
    with ctx.workdps(210+8*isqrt(j)):
        return [item for m in range(stop) for item in block(j, m)]


def spin_end(l):
    if l > R('0.199'):
        return 341
    if l > R('0.159'):
        return 491
    return 750


def energy_tail(B, m=9):
    """Majorize the block sum after removing 64 (j+1) exp(alpha sqrt(j))."""
    a = 2*R.pi()*R(10.5).sqrt()
    if not B >= R('0.88') or m < 9:
        raise ValueError('tail')
    ratio = R(2)*(2*a-2*R.pi()*B*(2*m+1)).exp()
    if not ratio < 1:
        raise ArithmeticError('tail ratio')
    return (m+1)**2*(2*a*(m+1)-2*R.pi()*B*m*m).exp()/(1-ratio)


def tail(l, r, J):
    """Both orientations. Omitted j >= J or m >= 9."""
    l, r = min(l.lower(), r.lower()), max(l.lower(), r.lower())
    if not (l+r >= R('0.88') and l > R('0.01') and J >= 300):
        raise ValueError('tail parameters')
    p = 2*R.pi()
    a = p*R(10.5).sqrt()
    # Tangent to alpha sqrt(j) leaving 0.01 in the temperature.
    large_m = (p*R(21)/8/(l-R('0.01'))).exp()/(1-(-p/100).exp())**2
    large_m *= energy_tail(l+r)
    root = R(J).sqrt()
    q = (a/(2*root)-p*l).exp()
    if not q < 1:
        raise ArithmeticError('spin slope')
    large_j = (J+1)*(a*root-p*l*J).exp()/(1-q)**2
    large_j *= sum((m+1)**2*(a*(m+1)+a*(m+1)**2/(2*root)
                               -p*(l+r)*m*m).exp() for m in range(9))
    return 128*(large_m+large_j)

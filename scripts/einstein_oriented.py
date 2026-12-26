"""E56. Certify both signs of unit spin independently of spectral reflection."""
import json
from math import comb, factorial
from flint import arb as R, arb_poly as P, ctx
from einstein_common import T, divide, interpolate, roots
from einstein_mixed import GAP, SHIFT, ROOT, decimal, high, low
from einstein_rotation import cover


def extra(limit):
    """Odd m requires even n, including zero."""
    x = -4*R.pi()
    return [(m, P([comb(n+2*m, n-i)*x**i/factorial(i) for i in range(n+1)]))
            for m in range(1, limit+1, 2) for n in range(0, limit+1-m, 2)]


def triangular(nodes, m, count):
    polynomials = interpolate(nodes, m, count)
    rows = []
    for i, f in enumerate(polynomials):
        for x, b in rows:
            f -= b*(x**m*f(x))
        x = R(2+i) if i else GAP
        norm = x**m*f(x)
        if not norm.is_finite() or norm.contains(0):
            raise ArithmeticError('singular triangular solve')
        rows.append((x, f*(1/norm)))
    return [(m, f) for x, f in rows]


def groups(even):
    with ctx.workdps(1200):
        mid = even[:24]+sum((triangular(roots(100)[3:], m, 9-m//2)
                             for m in (1, 3, 5)), [])
    with ctx.workdps(2120):
        top = even[24:]+sum((triangular(roots(200), m, 2-m//2)
                             for m in (1, 3)), [])
    return low(13)+extra(13), mid, top


def harmonics(t, j, degree):
    """t^m T_m(j/t), with the even-row orientation absorbed in the blocks."""
    a, b = P([1]), j
    out = []
    for _ in range(degree+1):
        out.append(a)
        a, b = b, 2*j*b-t*t*a
    return out


def fixed(B, j):
    return sum(f*h for f, h in zip(B, harmonics(T, j, len(B)-1), strict=True))


def tail(B, nodes):
    shifted = [(divide(f, nodes)*T**m)(T+16) for m, f in enumerate(B)]
    h = harmonics(1, T, len(B)-1)
    pieces = 0
    for k in range(max(f.degree() for f in shifted)+1):
        pieces += cover(sum(f[k]*v for f, v in zip(shifted, h, strict=True)), R(-1), R(1))
    return pieces


def assemble(parts, coefficients):
    if tuple(map(len, parts)) != (56, 48, 6) or len(coefficients) != 110:
        raise ValueError('expected 56+48+6 terms')
    full = [P([]) for _ in range(14)]
    it = iter(coefficients)
    counts = []
    for rows, nodes in zip(parts, ([], roots(100)[3:], roots(200)), strict=True):
        B = [P([]) for _ in range(1+max(m for m, _ in rows))]
        for m, f in rows:
            B[m] += f*next(it)*(-1 if m%4 == 2 else 1)
        for m, v in enumerate(B):
            full[m] += v
        counts.append(tail(B, nodes))
    return full, counts


def verify(B):
    p = 2*R.pi()
    q = (-p).exp()
    V = sum((-q)**(l+r)*fixed(B, l-r)(R(l+r)-SHIFT)
            for l in (0, 1) for r in (0, 1))
    if not V > 0:
        raise ArithmeticError('vacuum')
    compact = 0
    for j in range(-15, 16):
        f = fixed(B, j)
        compact += cover(f, R(3) if j == 1 else max(GAP, R(abs(j))), R(16))
        if j == 1:
            cover(f.derivative()-p*f, GAP, R(3))
            loss = -f(GAP)
    if not loss > 0:
        raise ArithmeticError('loss')
    return V, loss, (8*p).exp()*V/loss, compact


def check(even):
    coefs = [decimal(s) for s in json.loads((ROOT/'oriented.json').read_text())]
    B, counts = assemble(groups(even), coefs)
    with ctx.workdps(360):
        V, loss, copies, compact = verify(B)
    print('vacuum, loss, count', *(x.str(25) for x in (V, loss, copies)), flush=True)
    print('tail and compact', counts, compact, flush=True)
    if not 560981058062066096 < copies < 560981058062066097:
        raise ArithmeticError('unexpected bound')
    return copies


if __name__ == '__main__':
    ctx.dps = 740
    check(high())

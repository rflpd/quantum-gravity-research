"""E55. Unit spin in the first band, with independent tail checks by group."""
import json
from math import comb, factorial
from flint import arb as R, arb_poly as P, ctx
from einstein_common import T, interpolate, divide, roots
from einstein_rotation import ROOT, cover
from einstein_spinning import GAP, SHIFT, basis
from modular_integer_verify import decimal


def low(limit):
    """Odd Laguerre rows with even angular labels in ascending m, then n."""
    x = -4*R.pi()
    return [(m, P([comb(n+2*m, n-i)*x**i/factorial(i) for i in range(n+1)]))
            for m in range(0, limit, 2) for n in range(1, limit+1-m, 2)]


def high():
    """Rebuild the 24 E54 rows and three P=200 E53 rows once per replay."""
    with ctx.workdps(1200):
        rows = [(m, f) for m, f, _, _ in basis(3)]
    with ctx.workdps(2120):
        nodes = roots(200)
        G, K = interpolate(nodes, 0)
        G = G*(1/G(GAP))
        F = K-G*(K(R(3))/G(R(3)))
        F = F*(1/F(GAP))
        H, = interpolate(nodes, 2)
        H = H*(1/(GAP*GAP*H(GAP)))
        if not all(x.is_finite() for f in (G, F, H) for x in f.coeffs()):
            raise ArithmeticError('normalization')
    return rows+[(0, G), (0, F), (2, H)]


def harmonics(t, j, degree):
    """Value and t derivative of t^(2k) T_k(1−2j²/t²) for fixed j."""
    y = t*t-2*j*j
    a, b, da, db = R(1), y, R(0), 2*t
    values = []
    for _ in range(degree+1):
        values.append((a, da))
        a, b, da, db = b, 2*y*b-t**4*a, db, 2*y*db-t**4*da+4*t*b-4*t**3*a
    return values


def column(rows, t, j):
    h = harmonics(t, j, max(m for m, f in rows)//2)
    return [f(t)*h[m//2][0] for m, f in rows]


def vacuum(rows):
    q = (-2*R.pi()).exp()
    return [x-2*q*y+q*q*z for x, y, z in zip(column(rows, -SHIFT, 0),
            column(rows, 1-SHIFT, 1), column(rows, 2-SHIFT, 0), strict=True)]


def blocks(rows, coefficients):
    B = [P([]) for _ in range(1+max(m for m, _ in rows)//2)]
    for (m, f), w in zip(rows, coefficients, strict=True):
        B[m//2] += w*f
    return B


def fixed(B, j):
    h = harmonics(T, j, len(B)-1)
    return sum(f*v for f, (v, _) in zip(B, h, strict=True))


def tail(B, nodes):
    """Remove only this group's common zeros. Certify every angular coefficient."""
    shifted = [(divide(f, nodes)*T**(2*i))(T+16) for i, f in enumerate(B)]
    a, b = P([1]), T
    cheb = []
    for _ in shifted:
        cheb.append(a)
        a, b = b, 2*T*b-a
    pieces = 0
    for k in range(1+max(f.degree() for f in shifted)):
        angular = sum(h*f[k] for h, f in zip(cheb, shifted, strict=True))
        pieces += cover(angular, R(-1), R(1))
    return pieces


def verify(rows, coefficients):
    if len(rows) != 48 or len(coefficients) != 48:
        raise ValueError('expected 21+24+3 rows')
    V = sum(x*y for x, y in zip(vacuum(rows), coefficients, strict=True))
    if not V > 0:
        raise ArithmeticError('vacuum')
    pieces = []
    for i, k, nodes in ((0, 21, []), (21, 45, roots(100)[3:]), (45, 48, roots(200))):
        pieces.append(tail(blocks(rows[i:k], coefficients[i:k]), nodes))
    # On the compact part use the sum of the full, undivided polynomials.
    B = blocks(rows, coefficients)
    p = 2*R.pi()
    compact = 0
    for j in range(16):
        f = fixed(B, j)
        compact += cover(f, R(3) if j == 1 else max(GAP, R(j)), R(16))
        if j == 1:
            cover(f.derivative()-p*f, GAP, R(3))
            loss = -f(GAP)
    if not loss > 0:
        raise ArithmeticError('unit-spin loss')
    return V, loss, (8*p).exp()*V/loss, pieces, compact


def check(rows):
    values = [decimal(s) for s in json.loads((ROOT/'mixed.json').read_text())]
    V, loss, count, pieces, compact = verify(low(11)+rows, values)
    print('vacuum, loss, count', *(x.str(26) for x in (V, loss, count)), flush=True)
    print('tail and compact', pieces, compact, flush=True)
    if not 4227299750366337070 < count < 4227299750366337071:
        raise ArithmeticError('bound')
    return count


if __name__ == '__main__':
    ctx.dps = 700
    check(high())

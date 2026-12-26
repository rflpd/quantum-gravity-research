"""E57. Optimistic integer inequalities on a polynomial number of energy bins."""
from collections import Counter
from fractions import Fraction
import json
from math import comb, factorial
from pathlib import Path

from flint import arb as R, arb_poly as Poly, ctx

ROOT = Path(__file__).resolve().parents[1]/'data/derived/einstein'
GAP = Fraction(11, 4)
SHIFT = Fraction(21, 4)
X = Poly([0, 1])


def real(x):
    return R(x.numerator)/x.denominator


def sizes(N):
    """Total count cap and denominator for directed rounding."""
    if type(N) is not int or N < 3:
        raise ValueError('order')
    return 1 << (16*(N+6)), 1 << (32*N)


def bounds(N, i, j):
    sizes(N)
    if (type(i) is not int or type(j) is not int or
            not int(N*GAP) <= i < N*N or abs(j)*N > i):
        raise ValueError('cell')
    return max(GAP, Fraction(i, N)), Fraction(i+1, N)


def cells(N):
    sizes(N)
    for i in range(int(N*GAP), N*N):
        for j in range(-(i//N), i//N+1):
            yield i, j


def rows(N):
    """(d, m, sign). Sign zero selects the pure thermal row."""
    sizes(N)
    for d in range(1, N+1, 2):
        yield d, 0, 0
        for m in range(d-1):
            yield d, m, 1
            yield d, m, -1


def radial(m, n):
    x = -4*R.pi()
    return Poly([comb(n+2*m, n-k)*x**k/factorial(k) for k in range(n+1)])


def modes(N):
    # Cache only inside a single working precision.
    out = []
    for d in range(1, N+1, 2):
        f = radial(0, d)
        out.append((0, f, None))
        for m in range(d-1):
            g = radial(m, d-2-m)
            rho = abs(g(N)/f(N))*N**m
            if not rho > 0:
                raise ArithmeticError('endpoint comparison')
            out.append((m, f*rho, g))
    return out


def polynomials(N, basis, j):
    """Combine each signed test before bounding it on the cell."""
    a, b = Poly([1]), Poly([j])
    h = []
    for _ in range(N):
        h.append(a)
        a, b = b, 2*j*b-X*X*a
    for m, f, g in basis:
        if g is None:
            yield f
        else:
            u = h[m]*g
            yield f+u
            yield f-u


def majorant(f, left, width, p, weight, end_weight):
    """Endpoint linear interpolation plus a second derivative remainder."""
    z = f(X+left)
    a = z.derivative()-p*z
    curvature = a.derivative()-p*a
    u, v = weight*z[0], end_weight*z(width)
    peak = (u+v+abs(u-v))/2
    error = sum(abs(c)*width**k for k, c in enumerate(curvature.coeffs()))
    return peak + weight*width**2*error/8


def values(N, basis, cell):
    p = 2*R.pi()
    if cell is None:
        out = [R(0) for _ in rows(N)]
        for l in (0, 1):
            for r in (0, 1):
                t = R(l+r)-real(SHIFT)
                weight = (-1)**(l+r)*(-p*(l+r)).exp()
                for k, f in enumerate(polynomials(N, basis, l-r)):
                    out[k] += weight*f(t)
        return out
    i, j = cell
    a, b = bounds(N, i, j)
    w = (-p*real(a+SHIFT)).exp()
    v = (-p*real(b+SHIFT)).exp()
    return [majorant(f, real(a), real(b-a), p, w, v)
            for f in polynomials(N, basis, j)]


def column(N, cell=None):
    """An integer column, or the constant term when cell is None."""
    _, den = sizes(N)
    bits = 48*N+128
    while True:
        with ctx.workprec(bits):
            try:
                data = values(N, modes(N), cell)
            except ArithmeticError:
                bits *= 2
                continue
            out = []
            for x in data:
                v = x*den
                z = v.upper().ceil().unique_fmpz() if v.is_finite() else None
                if z is None or not v > R(z)-2:
                    break
                out.append(int(z))
            else:
                return out
        bits *= 2


def totals(N, counts):
    cap, _ = sizes(N)
    if any(type(c) is not int or c < 0 for c in counts.values()) or sum(counts.values()) > cap:
        raise ValueError('counts')
    total = column(N)
    for cell, count in counts.items():
        if cell is None:
            raise ValueError('vacuum')
        for k, z in enumerate(column(N, cell)):
            total[k] += z*count
    return dict(zip(rows(N), total, strict=True))


def control(N, which):
    sizes(N)
    if which not in (88, 90):
        raise ValueError('control')
    out = Counter()
    for x, j, c in json.loads((ROOT/f'oriented-{which}.json').read_text()):
        t = Fraction(x)
        if t < max(GAP, abs(j)) or c <= 0 or (j and c%2):
            raise ValueError('input')
        if t >= N:
            continue
        i = int(N*t)
        if j:
            out[i, j] += c//2
            out[i, -j] += c//2
        else:
            out[i, j] += c
    return out

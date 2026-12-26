"""E61–62. Finite controls for endpoint phases, distributed switches and rounding."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt
from flint import acb as C, arb as R, ctx, fmpz_mat
from einstein_packet import arithmetic, rule


def endpoint(q, k):
    """The coefficient after eliminating the inverse-residue phase."""
    if q < 2:
        raise ValueError('denominator')
    total = C(0)
    for h in range(1, q):
        if gcd(h, q) == 1:
            z = C(0, -2*R.pi()*h/q).exp()
            total += z**k/(1-z)
    return total


@lru_cache(maxsize=64)
def distribution(q):
    """Exact coefficients of (1+...+x^(q-1))^(q²) by moving sums."""
    if q < 1:
        raise ValueError('denominator')
    a = [1]
    for _ in range(q*q):
        b, s = [], 0
        for i in range(len(a)+q-1):
            s += (a[i] if i < len(a) else 0)-(a[i-q] if i >= q else 0)
            b.append(s)
        a = b
    return tuple(a)


def switch(q, j, m):
    d = j+m*m-q**4
    if d < 0:
        return Fraction(0)
    if d >= q*q*(q-1):
        return Fraction(1)
    return Fraction(sum(distribution(q)[:d+1]), q**(q*q))


def boxes(h, n, k, first):
    """Aligned dyadic rectangles intersected with every residue class mod 1..k."""
    cells = defaultdict(list)
    for i in range(h):
        for y in range(n):
            for u in range(h.bit_length()):
                for v in range(n.bit_length()):
                    for d in range(1, k+1):
                        cells[u, i >> u, v, y >> v, d, (first+i) % d].append(i*n+y)
    return set(map(tuple, cells.values()))


def balance(values, cells, degree):
    """Round exact rationals. Preserve every set with > degree floating entries."""
    base = [v.numerator//v.denominator for v in values]
    x = [Fraction(v)-b for v, b in zip(values, base, strict=True)]
    active = {i for i, t in enumerate(x) if t}
    sets = [set(c) & active for c in sorted(cells) if len(c) > degree]
    while active:
        sets = [s for s in sets if len(s) > degree]
        if not sets:
            break
        ids = sorted(active)[:len(sets)+1]
        mat = fmpz_mat([[int(i in s) for i in ids] for s in sets])
        null, count = mat.nullspace()
        if not count:
            raise ArithmeticError('no null vector')
        moves = [(i, int(null[t, 0])) for t, i in enumerate(ids) if null[t, 0]]
        step = min(((1 if d > 0 else 0)-x[i])/d for i, d in moves)
        for i, d in moves:
            x[i] += step*d
            if x[i] == 0 or x[i] == 1:
                active.remove(i)
                for s in sets:
                    s.discard(i)
    out = [b+int(t >= Fraction(1, 2)) for b, t in zip(base, x, strict=True)]
    err = [Fraction(a)-v for a, v in zip(out, values, strict=True)]
    if max(abs(x) for x in err) >= 1 or any(abs(sum(err[i] for i in c)) > degree for c in cells):
        raise ArithmeticError('discrepancy')
    return out


def samples(j, m, n):
    """Unrounded copies in one block in increasing node order."""
    a, b = 2*R.pi()*R(10.5).sqrt(), 2*R.pi()*R(6.5).sqrt()
    for t, w in reversed(rule(n, ctx.prec)):
        s = m+t
        x = (j+s*s).sqrt()
        total = R(0)
        for q in range(1, 1+isqrt(isqrt(j+m*m))):
            d = switch(q, j, m)
            u, v, z = arithmetic(q, j%q, ctx.prec)
            L, K = (a*x/q).cosh(), (b*x/q).cosh()
            F, G = (a*s/q).cosh(), (b*s/q).cosh()
            total += (u*(L*F+K*G)-v*K*F-z*L*G)*d.numerator/(q*d.denominator)
        yield 2*s*s, total*4*w/x


def example(k=4, m=0, factor=1):
    """A finite dyadic block, with rational approximations checked by balls."""
    if k < 4 or m < 0 or factor not in (1, 8):
        raise ValueError('index')
    first, end = max(23, 2**k), 2**(k+1)
    h, n = end-first, 32+factor*isqrt(end)+m*m
    with ctx.workprec(700+end+m*m+40*(isqrt(end)+m)):
        pts = [p for j in range(first, end) for p in samples(j, m, n)]
        scale = 2**(end+m*m+2)
        data = [Fraction(int((y*scale).mid().floor().unique_fmpz()), scale) for _, y in pts]
        if not all(y > 4 and abs(y*scale-t.numerator*(scale//t.denominator)) < 2
                   for (_, y), t in zip(pts, data, strict=True)):
            raise ArithmeticError('increase precision')
        cells = boxes(h, n, k, first)
        degree = h.bit_length()*n.bit_length()*k
        counts = balance(data, cells, degree)
        slack = max(abs(sum(counts[i]-data[i] for i in c)) for c in cells)
        print('block', k, m, 'nodes', len(data), 'boxes', len(cells),
              'max discrepancy', float(slack), 'bound', degree)
        return [(first+i//n, d, counts[i]) for i, (d, _) in enumerate(pts)]


if __name__ == '__main__':
    ctx.dps = 60
    for q in (3, 7, 16, 35):
        print(q, *(endpoint(q, k).real.str(6) for k in (-1, 0, 1, 2)))
    example()
    example(6, 0)

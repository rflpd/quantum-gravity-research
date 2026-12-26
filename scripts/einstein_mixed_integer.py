"""E55. Verify fixed first levels, finite paths, and a degree-25 exclusion."""
from collections import Counter
from fractions import Fraction
import json
from math import factorial

from flint import arb as R, arb_mat as M, ctx
from einstein_common import T, sign
from einstein_mixed import (GAP, SHIFT, ROOT, decimal, high, low, harmonics,
                            column, vacuum, check)
from einstein_path import parent, score, sizes


def packet(n):
    return json.loads((ROOT/f'mixed-{n}.json').read_text())


def domain(src, n, size=105):
    if n not in (88, 89, 90) or len(src) != size+2:
        raise ValueError('support')
    points = []
    for i, (x, j, copies) in enumerate(src):
        if (type(j) is not int or j < 0 or type(copies) is not int or copies <= 0
                or (j and copies%2)):
            raise ValueError('spin or count')
        if i < 2 and not (j == i and Fraction(x) == Fraction(n, 32)):
            raise ValueError('first level')
        t = decimal(x)
        if i >= 2 and not t-R('1e-220') > max(3, j):
            raise ValueError('exterior')
        points.append((t, j, copies))
    return points


def inclusion(rows, points):
    """Freeze the first two groups and all counts. Vary one exterior energy per row."""
    p = 2*R.pi()
    steps = []
    residual = M([[v] for v in vacuum(rows)])
    deriv = [f.derivative()-p*f for m, f in rows]
    radius = R('1e-220')
    for i, (t, j, n) in enumerate(points):
        residual += M([[x] for x in column(rows, t, j)])*(n*(-p*(t+SHIFT)).exp())
        if i < 2:
            continue
        box = t+R(0, radius)
        weight = n*(-p*(box+SHIFT)).exp()
        h = harmonics(box, j, max(m for m, _ in rows)//2)
        steps.append([weight*(d(box)*h[m//2][0]+f(box)*h[m//2][1])
                      for (m, f), d in zip(rows, deriv, strict=True)])
    correction = M(steps).transpose().solve(-residual).entries()
    if not all(abs(x) < radius for x in correction):
        raise ArithmeticError('interval Newton')
    return max(map(abs, correction))


def replay(src, last=25):
    """Use decimal centers as proposals. Check every integer constraint directly."""
    prev = None
    scores = []
    for n in range(1, last+1):
        cut, grid, _, _ = sizes(n)
        atoms = Counter()
        for x, j, copies in src:
            t = Fraction(x)
            if t > cut:
                continue
            i = -(-t*grid//1)
            if j:
                atoms[i, j] += copies//2
                atoms[i, -j] += copies//2
            else:
                atoms[i, 0] += copies
        if prev is not None and parent(atoms, n-1) != prev:
            raise ArithmeticError('projection')
        scores.append(score(atoms, n))
        prev = atoms
    if not max(scores[:-1]) <= 1 < scores[-1]:
        raise ArithmeticError('hierarchy')
    return max(scores[:-1]), scores[-2], scores[-1]


def challenge(points, degree=25, cutoff='22', scale='0.5', tolerance='0.0008'):
    """Thermal mode d and angular mode d−1, with an independent exterior proof."""
    if type(degree) is not int or degree < 3 or degree%2 == 0:
        raise ValueError('odd crossing degree')
    p, cut = 2*R.pi(), decimal(cutoff)-SHIFT
    alpha, relative = decimal(scale), decimal(tolerance)
    m = degree-1
    f = low(degree)[degree//2][1]
    h = 2*m+1-2*p*T
    if not (0 <= relative < 1 and alpha > 0 and h(cut) < 0):
        raise ArithmeticError('angular sign or tolerance')
    sign(-f+h*T**m*alpha, cut)

    def witness(j):
        return alpha*h*harmonics(T, j, m//2)[-1][0]-f

    v = sum((-1)**(u+w)*(-p*(u+w)).exp()*witness(u-w)(R(u+w)-SHIFT)
            for u in (0, 1) for w in (0, 1))
    delta = relative+R('1e-220')
    err = R(0)
    for t, j, n in points:
        if t-delta >= cut:
            continue
        if not t+delta < cut:
            raise ArithmeticError('cut straddled')
        weight = n*(-p*(t+SHIFT)).exp()
        a = witness(j)(T+t)
        v += weight*a[0]
        slope = a.derivative()-p*a
        cap = sum(abs(c)*delta**k for k, c in enumerate(slope.coeffs()))
        err += weight*(relative*abs(a[0])+(1+relative)*delta*(p*delta).exp()*cap)
    # E51 change of basis bound. The sign convention has no effect on the norm.
    norm = 2**degree + 2*alpha*4**m*factorial(degree)/(4*R.pi())**m
    allowed = norm*R(5)/2**(degree+2)
    if not v-err > allowed:
        raise ArithmeticError('continuation')
    return v, err, allowed


def check_all(high_rows):
    rows = low(23)+high_rows
    for n in (88, 89, 90):
        src = packet(n)
        points = domain(src, n)
        size = inclusion(rows, points)
        v, err, allowed = challenge(points)
        scores = replay(src)
        print(n, 'Newton', size.str(6), 'hierarchy', *map(float, scores),
              'obstruction', *(x.str(12) for x in (v, err, v-err, allowed)), flush=True)


if __name__ == '__main__':
    ctx.dps = 700
    rows = high()
    check(rows)
    check_all(rows)

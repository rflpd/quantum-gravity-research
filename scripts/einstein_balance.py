"""E56. Free low spectra, signed-spin mass limits and two failed continuations."""
import json
from math import comb, factorial
from flint import arb as R, arb_poly as P, arb_mat as M, ctx
from einstein_mixed import SHIFT, GAP, T, ROOT, high, low, decimal
from einstein_mixed_integer import domain, inclusion, replay, challenge
from einstein_rank import low_samples


def ratio(degree, m, n, cut):
    """Uniform bound on the tail contribution for t >= cut."""
    if any(type(k) is not int or k < 0 for k in (degree, m, n)):
        raise ValueError('indices')
    if not (degree%2 and (m+n)%2 and m+n <= degree):
        raise ValueError('odd degrees required')
    x = 4*R.pi()*cut
    if not x >= 4*degree:
        raise ValueError('cut below root bound')

    def lag(alpha, order):
        return sum(comb(order+alpha, order-i)*(-x)**i/factorial(i)
                   for i in range(order+1))

    result = abs(lag(0, degree))/(cut**m*abs(lag(2*m, n)))
    if not result > 0:
        raise ArithmeticError('ratio unresolved')
    return result


def v(x, b):
    p = 2*R.pi()
    q = (-p*b).exp()
    return (p*SHIFT*(b-1)).exp()*(1-2*q*(p*x).cos()+q*q)


def thermal(b):
    """Upper bound on the primary trace after multiplication by exp(−2πa)."""
    p = 2*R.pi()
    if not 0 < b < 1:
        raise ValueError('temperature')
    r = (-p*(1/b-b)*GAP).exp()/b
    if not r < 1:
        raise ArithmeticError('unbounded')
    return (v(0, 1/b)/b-v(0, b))/(1-r)


def parity(points, b):
    """Absolute parity constraint and actual S residual for the two finite controls."""
    x, p = R(1)/2, 2*R.pi()
    d = x*x+b*b
    y = b/d
    center = v(-x/d, y)/d.sqrt()-v(x, b)
    budget = thermal(y)/d.sqrt()
    odd_max = (thermal(b)-center+budget)/2
    odd = R(0)
    residual = -center
    for i, (t, j, n) in enumerate(points):
        u = t if i < 2 else t+R(0, R('1e-220'))
        direct = n*(-p*(SHIFT+b*u)).exp()
        dual = n*(-p*(SHIFT+y*u)).exp()*(p*j*x/d).cos()/d.sqrt()
        residual += (-1)**j*direct-dual
        if j%2 and u+SHIFT < 20:
            odd += direct
    return residual, odd, odd_max


def window(moments, center, halfwidth):
    """Positive square in Y=exp(−2πt/40). Choose coefficients, then bound directly."""
    p = 2*R.pi()
    size = 12
    t = center-SHIFT
    x = (-p*t/40).exp()
    matrix = [[moments[i+j] for j in range(size)] for i in range(size)]
    # The regularized midpoint matrix is only a way to propose a polynomial.
    radii = [[v.rad().upper() for v in row] for row in matrix]
    weights = [1/radii[i][i].sqrt() for i in range(size)]
    mid = M([[v.mid() for v in row] for row in matrix])
    for i in range(size):
        mid[i, i] += sum(r*wi for r, wi in zip(radii[i], weights))/weights[i]
    c = [v.mid() for v in mid.solve(M([[x**i] for i in range(size)])).entries()]
    energy = sum(u*w*moments[i+j] for i, u in enumerate(c) for j, w in enumerate(c))
    # Translate first to avoid dependency losses near x.
    poly = P(c)(T+x)
    limit = R(0)
    for i in range(16):
        u = R((2*i-15)/16, 1/16)*halfwidth
        value = poly(x*((-p*u/40).exp()-1))
        if value.contains(0):
            raise ArithmeticError('unresolved weight')
        limit = max(limit, (energy*(p*(t+u)*14/40).exp()/(value*value)).upper())
    return limit


def probes(points):
    cut = R('22.5')-SHIFT
    factor = ratio(27, 26, 1, cut)
    if not factor > R('0.09'):
        raise ArithmeticError('tail factor')
    a, err, tol = challenge(points, 27, '22.5', '0.09', '0.0007')
    if not a-err > R('8e21') > tol:
        raise ArithmeticError('obstruction')
    res, _, _ = parity(points, R(3)/4)
    _, odd, allowed = parity(points, R(11)/16)
    if not (res < -6900 and odd > R('1.23')*allowed):
        raise ArithmeticError('parity bound')
    center, width = R('19.125'), R('0.02')
    bound = window(low_samples()[3], center, width)
    copies = sum(n//2 for t, j, n in points if j == 3
                 and abs(t+SHIFT-center)+R('1e-220') < width)
    if not (0 < bound < R('2.914e45') and bound < R('0.88')*copies):
        raise ArithmeticError('spin-three cap')
    return factor, a-err, tol, res, odd, allowed, bound, R(copies)


def check(rows):
    rows = low(25)+rows
    for n in (88, 90):
        src = json.loads((ROOT/f'oriented-{n}.json').read_text())
        pts = domain(src, n, len(rows))
        size = inclusion(rows, pts)
        print(n, 'Newton', size.str(8), 'path', *map(float, replay(src, 27)), flush=True)
        print('factor, margin, tolerance, S, odd, cap, spin 3 cap, actual',
              *(x.str(12) for x in probes(pts)), flush=True)


if __name__ == '__main__':
    ctx.dps = 700
    check(high())

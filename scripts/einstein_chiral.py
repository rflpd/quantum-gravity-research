"""E57. Exact real-weight fits with seven additional off-center S tests."""
import json
from flint import arb as R, arb_mat as M, ctx

from einstein_mixed import ROOT, SHIFT, column, high, low, vacuum
from einstein_chiral_cap import budget


def grid():
    for i in range(88, 160*32+1):
        step = 1 if i <= 320 else 4 if i <= 512 else 8 if i <= 864 else 16 if i <= 1536 else 32
        if i%step:
            continue
        k = i//32
        spins = range(k+1) if k <= 13 else sorted({0, 1, 2, 3, 4, 6, k//3, k//2, 3*k//4, k-1, k})
        for j in spins:
            yield i, j


def samples():
    a, b, x = R(11)/16, R(3)/4, R(1)/2
    return [(R(7)/20, R(17)/10, 0), (R(7)/40, R(9)/4, 0),
            (R(10)/17, R(10)/17, 0), (R(4)/9, R(4)/9, 0),
            (a, a, x), (a, a, 0), (b, b, x)]


def term(t, j, l, r, x):
    """Per unit N exp(−2πΔ), with equal weights at the two spin signs."""
    if x != 0 and l is not r and not (l-r).is_zero():
        raise ValueError('use real temperatures or a physical angular point')
    p = R.pi()
    return (p*(2-l-r)*t).exp()*(p*(l-r)*j).cosh()*(2*p*x*j).cos()


def equation(t, j, sample):
    l, r, x = sample
    d = l*r+x*x
    u, v = r/d, l/d
    if x != 0:
        # Physical angular inputs have one shared inverse temperature.
        if not (l-r).is_zero():
            raise ValueError('unequal inverse temperatures with angle')
        v = u
    return term(t, j, l, r, x)-term(t, j, u, v, -x/d)/d.sqrt()


def constant(sample):
    q = (-2*R.pi()).exp()
    return sum((-q)**(i+k)*equation(R(i+k)-SHIFT, abs(i-k), sample)
               for i in (0, 1) for k in (0, 1))


def solve(rows, nodes):
    extra = samples()
    if len(nodes) != len(rows)+len(extra) or len(set(map(tuple, nodes))) != len(nodes):
        raise ValueError('support size')
    pts = []
    for i, j in nodes:
        if type(i) is not int or type(j) is not int or j < 0 or i < max(88, 32*j):
            raise ValueError('support')
        pts.append((R(i)/32, j))
    matrix = M([column(rows, t, j)+[equation(t, j, s) for s in extra]
                for t, j in pts]).transpose()
    rhs = M([[-v] for v in vacuum(rows)+[constant(s) for s in extra]])
    w = matrix.solve(rhs).entries()
    if not all(c > 0 for c in w):
        raise ArithmeticError('nonpositive or undecided')
    return [(t, j, c) for (t, j), c in zip(pts, w, strict=True)]


def challenge(points):
    l, r, x = s = R(1)/4, R(2), 0
    direct = sum(c*term(t, j, l, r, x) for t, j, c in points)
    delta = constant(s)+sum(c*equation(t, j, s) for t, j, c in points)
    ceiling = budget(l, r)*(-2*R.pi()*SHIFT).exp()
    last = sum(c*term(t, j, l, r, x) for t, j, c in points if j == 42 and t == 43)
    return direct/ceiling, delta/ceiling, last/ceiling


def check():
    nodes = json.loads((ROOT/'chiral-nodes.json').read_text())
    rows = low(25)+high()
    for key in ('0', '88', '90'):
        points = solve(rows, nodes[key])
        print(key, 'positive', len(points), min(c for t, j, c in points).str(8),
              'first', [(float(t+SHIFT), j) for t, j, _ in points if t < 3], flush=True)
        direct, residual, last = challenge(points)
        print('direct, residual, spin 42', *(v.str(12) for v in (direct, residual, last)), flush=True)
        if not (3698 < direct < 3699 and 3697 < residual < 3698):
            raise ArithmeticError('held-out test')


if __name__ == '__main__':
    ctx.dps = 700
    check()

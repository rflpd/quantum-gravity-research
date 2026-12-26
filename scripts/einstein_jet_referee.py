"""Independent E51 interval replay. Run from the repository root."""
import json
from decimal import Decimal
from math import comb, factorial
from flint import arb as A, arb_poly as B, ctx
if not __debug__:
    raise RuntimeError('Enable assertions')
ctx.prec = 448
root = 'data/derived/einstein/'

def data(name):
    with open(root + name + '.json') as stream:
        return json.load(stream)
x = B([0, 1])
pi = A.pi()
shift = A(21) / 4
T = [B([1]), 2 * x - 1]
for i in range(2, 12):
    T.append(2 * T[1] * T[-1] - T[-2])

def build(c):
    it = iter(c['coefficients'])
    assert len(c['coefficients']) == 78
    radial = []
    for m in range(0, 23, 2):
        r = B([])
        for n in range(1, 24 - m, 2):
            lag = B([(-4 * pi) ** i * comb(n + 2 * m, n - i) / factorial(i) for i in range(n + 1)])
            r += lag * A(next(it))
        radial.append(r)
    fixed = []
    for j in range(26):
        fixed.append(sum((r * B([T[h][k] * j ** (2 * k) if not l % 2 else A(0) for l in range(2 * h + 1) for k in [h - l // 2]]) for h, r in enumerate(radial))))
    shifted = [r.left_shift(2 * h)(x + 25) for h, r in enumerate(radial)]
    tail = [sum((T[h] * r[i] for h, r in enumerate(shifted))) for i in range(24)]
    return (fixed, tail)

def certify(p, a, b, depth=0):
    mid = (a + b) / 2
    q = p(x + mid)
    v = q(A(0, (b - a) / 2))
    if v > 0:
        return (1, v.lower(), depth)
    if depth >= 70 or q[0] < 0:
        raise ArithmeticError((a, b, mid, q[0]))
    l = certify(p, a, mid, depth + 1)
    r = certify(p, mid, b, depth + 1)
    return (l[0] + r[0], min(l[1], r[1]), max(l[2], r[2]))

def check(c):
    print('case', c['spin'], c['cut'], c['radius'])
    fixed, tail = build(c)
    for label, domains in [('tail', [(p, A(0), A(1)) for p in tail]), ('finite', [(fixed[j], max(A(j), c['cut'] - shift), A(25)) for j in range(26)])]:
        res = [certify(*d) for d in domains]
        print(label, sum((v[0] for v in res)), min((v[1] for v in res)).str(12), max((v[2] for v in res)))
    o = data('orbit-%s' % c['spin'])
    groups = [g for g in [o['fixed']] + o['points'] if Decimal(g[0]) < c['cut']]
    groups.extend(((j + k, j, 1 if j == 0 else 2) for k in range(10, 14) for j in range(c['cut'] - k)))
    radius = A(c['radius'])
    dr = radius + A(o['radius'])

    def f(d, j):
        return (-2 * pi * d).exp() * fixed[abs(j)](d - shift)
    vac = sum(((-1) ** (a + b) * f(A(a + b), a - b) for a in range(2) for b in range(2)))
    nom = total = vac
    uncertain = 0
    for d, j, w in groups:
        d = A(d)
        assert w > 0
        center = f(d, j)
        nom += w * center
        p = fixed[j]
        q = (p.derivative() - 2 * pi * p)(x + d - shift)
        err = A(0, dr)
        slope = q(err)
        if slope > 0 or slope < 0:
            v = f(d - dr, j).union(f(d + dr, j))
        else:
            uncertain += 1
            v = center + err * slope * (-2 * pi * (d + err)).exp()
        total += w * (1 + A(0, radius)) * v
    assert total > 0
    print('groups', len(groups), 'stationary?', uncertain, 'vac', vac.str(12), 'nominal', nom.str(12), 'range', total.lower().str(12), total.upper().str(12))

def recurrence(c, fixed, tail):
    it = iter(c['coefficients'])
    radial = []
    for m in range(0, 23, 2):
        prev = B([])
        curr = B([1])
        r = B([])
        for n in range(1, 24 - m):
            prev, curr = (curr, ((2 * n - 1 + 2 * m - 4 * pi * x) * curr - (n - 1 + 2 * m) * prev) * (A(1) / n))
            if n % 2:
                r += curr * A(next(it))
        radial.append(r)

    def homogeneous(j):
        old = B([1])
        v = j
        answer = radial[0]
        for m in range(2, 23):
            old, v = (v, 2 * j * v - x * x * old)
            if m % 2 == 0:
                answer += v * radial[m // 2]
        return answer
    for j, p in enumerate(fixed):
        diff = p - homogeneous(B([j]))
        assert all((u.contains(0) and abs(u) < A('1e-65') for u in diff.coeffs()))
    for k in range(12):
        z = A(k) / 11
        diff = homogeneous(z * x)(x + 25) - B([p(z * z) for p in tail])
        assert all((u.contains(0) and abs(u) < A('1e-65') for u in diff.coeffs()))
    print('recurrences agree; tail constant floor', certify(tail[0], A(0), A(1))[1].str(12))
    o = data('orbit-%s' % c['spin'])
    R = A(c['radius'])
    H = R + A(o['radius'])
    total = fixed[0](-shift) - 2 * (-2 * pi).exp() * fixed[1](1 - shift) + (-4 * pi).exp() * fixed[0](2 - shift)
    groups = [g for g in o['points'] + [o['fixed']] if Decimal(g[0]) < c['cut']]
    for j in range(-c['cut'], c['cut'] + 1):
        for k in (10, 11, 12, 13):
            if k + abs(j) < c['cut']:
                groups.append([k + abs(j), abs(j), 1])
    for d, j, w in groups:
        d = A(d)
        assert d + H < c['cut']
        p = fixed[j](x + d - shift)
        n = 64
        vals = []
        for i in range(n):
            a = H * (2 * i + 1 - n) / n + A(0, H / n)
            vals.append((p(a) * (-2 * pi * (d + a)).exp()).lower())
        low = min(vals)
        total += w * low * (1 - R if low > 0 else 1 + R)
    print('direct lower bound', total.lower().str(12))
    assert total > 0
for c in data('jet'):
    check(c)
    recurrence(c, *build(c))

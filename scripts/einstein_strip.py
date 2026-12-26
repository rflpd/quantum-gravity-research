"""E58. Shared chiral budgets, a necessary strip and a finite integer control."""
from fractions import Fraction
import json
from flint import arb as R, arb_mat as M, ctx
from einstein_chiral import constant, equation, samples, term
from einstein_chiral_cap import budget
from einstein_tail import vacuum as vac
from einstein_mixed import ROOT, SHIFT, GAP, column, decimal, harmonics, high, low, vacuum


def strip(last=47):
    if last not in (44, 47):
        raise ValueError("lower spin limit")
    l, r, p = R(7)/40, R(9)/4, R.pi()
    main = vac(1/l, 1/r)/(l*r).sqrt()-vac(l, r)
    costs = [budget(l, R(5)/2)*(p/4).exp(),
             budget(l, R(5)/4)*(-p*7/2).exp(),
             budget(R(6)/25, r)*(p*(R(6)/25-l)*(2*last+R(7)/2)).exp(),
             budget(R(7)/50, r)*(-p*(l-R(7)/50)*261).exp()]
    margin = main-sum(costs)
    count = margin*(p*(l*(2*last+3)+r)).exp()
    floor, target = ('4.04e41', '6.87e67') if last == 47 else ('9.96e41', '6.25e66')
    if not (margin > R(floor) and count > R(target)):
        raise ArithmeticError('strip')
    return margin, count


def pairs():
    return [(R(i)/200, R(j)/4)
            for i in (25, 28, 31, 34, 35, 36, 38, 40, 44, 48, 50, 52, 56, 60, 65, 70, 75, 80, 90, 100)
            for j in (4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16) if i*j <= 800]


def derivative(t, j, s):
    """Differentiate a crossing row including the exponential in its weight."""
    l, r, x = s
    d = l*r+x*x
    u, v = r/d, l/d
    if x != 0:
        if not (l-r).is_zero():
            raise ValueError('angle')
        v = u
    return R.pi()*((u+v)*term(t, j, u, v, -x/d)/d.sqrt()-(l+r)*term(t, j, l, r, x))


def real_fit(rows, nodes):
    extra = samples()
    active = [(R(7)/40, R(5)/2, 0), (R(2)/5, R(3)/2, 0)]
    pts = [(R(i)/32, j) for i, j in nodes]
    if len(pts) != 127 or not all(t >= max(GAP, j) and type(j) is int and j >= 0 for t, j in pts):
        raise ValueError('real support')
    cols = [column(rows, t, j)+[equation(t, j, x) for x in extra]
            +[term(t, j, *x) for x in active] for t, j in pts]
    norm = (-2*R.pi()*SHIFT).exp()
    rhs = M([[-v] for v in vacuum(rows)+[constant(x) for x in extra]]
            +[[R('0.99999')*budget(l, r)*norm] for l, r, _ in active])
    w = M(cols).transpose().solve(rhs).entries()
    return [(t, j, c) for (t, j), c in zip(pts, w, strict=True)]


def integers(data):
    if len(data) != 128:
        raise ValueError('support size')
    out = []
    for i, (x, j, c) in enumerate(data):
        if type(c) is not int or c <= 0 or type(j) is not int or j < 0 or (j and c%2):
            raise ValueError('population')
        if i < 2 and (j != i or Fraction(x) != Fraction(11, 4)):
            raise ValueError('first dimension')
        t = decimal(x)
        if i >= 2 and not t-R('1e-220') > max(3, j):
            raise ValueError('gap')
        out.append((t, j, c))
    return out


def inclusion(rows, points):
    p, extra, radius = 2*R.pi(), samples(), R('1e-220')
    deriv = [f.derivative()-p*f for m, f in rows]
    v = M([[u] for u in vacuum(rows)+[constant(x) for x in extra]])
    jac, boxes = [], []
    for i, (t, j, n) in enumerate(points):
        rhs = column(rows, t, j)+[equation(t, j, x) for x in extra]
        v += M([[u] for u in rhs])*(n*(-p*(t+SHIFT)).exp())
        y = t if i < 3 else t+R(0, radius)
        weight = n*(-p*(y+SHIFT)).exp()
        boxes.append((y, j, weight))
        if i < 3:
            continue
        h = harmonics(y, j, 12)
        jac.append([weight*(d(y)*h[m//2][0]+f(y)*h[m//2][1])
                    for (m, f), d in zip(rows, deriv, strict=True)]
                   +[weight*derivative(y, j, x) for x in extra])
    moves = M(jac).transpose().solve(-v).entries()
    if not all(abs(x) < radius for x in moves):
        raise ArithmeticError('interval Newton')
    return max(map(abs, moves)), boxes


def probe(pts):
    norm = (-2*R.pi()*SHIFT).exp()

    def trace(l, r):
        return sum(w*term(t, j, l, r, 0) for t, j, w in pts)/(norm*budget(l, r))

    slack = [1-trace(l, r) for l, r in pairs()]
    if len(slack) != 205 or not all(x > R('3e-12') for x in slack):
        raise ArithmeticError('shared budget')
    l, r = R(21)/100, R(19)/10
    s = l, r, 0
    residual = constant(s)+sum(w*equation(t, j, s) for t, j, w in pts)
    held = trace(l, r)
    diff = residual/(norm*budget(l, r))
    if not (R('0.0323') < held < R('0.0324') and diff < R('-0.9676')):
        raise ArithmeticError('held out')
    return min(slack), held, diff


def check(rows):
    nodes = json.loads((ROOT/'strip-nodes.json').read_text())
    print('strip', *(z.str(10) for z in strip()), flush=True)
    bad = real_fit(rows, nodes['failed'])
    negative = sum(c < 0 for _, _, c in bad)
    if not negative:
        raise ArithmeticError('missed false positive')
    print('negative', negative, flush=True)
    good = real_fit(rows, nodes['positive'])
    if not all(c > 0 for _, _, c in good):
        raise ArithmeticError('real fit')
    with ctx.workdps(110):
        print('real', *(v.str(10) for v in probe(good)), flush=True)
    pts = integers(json.loads((ROOT/'strip-88.json').read_text()))
    size, boxes = inclusion(rows, pts)
    print('inclusion', size.str(8), flush=True)
    with ctx.workdps(110):
        print('integer', *(v.str(10) for v in probe(boxes)), flush=True)


if __name__ == '__main__':
    ctx.dps = 700
    check(low(25)+high())

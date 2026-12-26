"""Reconstruct the E58 integer proposal from the selected finite support."""
import json
from flint import arb as R, arb_mat as M, ctx
from einstein_chiral import samples, constant, equation, term
from einstein_chiral_cap import budget
from einstein_mixed import ROOT, SHIFT, column, harmonics, high, low, vacuum
from einstein_strip import derivative


def split(rows, nodes):
    extra = samples()
    active = [(R(7)/40, R(5)/2, 0), (R(2)/5, R(3)/2, 0)]
    pts = [(R(i)/32+(R('1e-7') if i >= 96 else 0), j) for i, j in nodes]

    def col(t, j):
        return (column(rows, t, j)+[equation(t, j, x) for x in extra]
                +[term(t, j, *x) for x in active])

    B = M([col(t, j) for t, j in pts]).transpose()
    norm = (-2*R.pi()*SHIFT).exp()
    rhs = M([[-v] for v in vacuum(rows)+[constant(x) for x in extra]]
            +[[R('0.99999')*budget(l, r)*norm] for l, r, _ in active])
    w = B.solve(rhs).entries()
    t, j = R('8.5'), 4
    v = B.solve(M([[x] for x in col(t, j)])).entries()
    e = min((x/(4*abs(y))).lower() for x, y in zip(w, v, strict=True) if not y.contains(0))
    out = [(t, j, e)]+[(a, b, x-e*y) for (a, b), x, y in zip(pts, w, v, strict=True)]
    if not all(x > 0 for _, _, x in out):
        raise ArithmeticError('split weight')
    return out


def generate(rows):
    nodes = json.loads((ROOT/'strip-nodes.json').read_text())['positive']
    pts = split(rows, nodes)
    p, extra = 2*R.pi(), samples()
    deriv = [f.derivative()-p*f for m, f in rows]
    nums = []
    for t, j, c in pts:
        unit = 2 if j else 1
        nums.append(unit*int((c*((t+SHIFT)*p).exp()/unit+R(1)/2).floor().unique_fmpz()))
    moves = [R(0)]*len(pts)
    free = [0]+list(range(3, 127))
    for _ in range(9):
        residual = M([[u] for u in vacuum(rows)+[constant(x) for x in extra]])
        jac = []
        for i, (t, j, _) in enumerate(pts):
            y = t+moves[i]
            w = nums[i]*(-p*(y+SHIFT)).exp()
            residual += M([[u] for u in column(rows, y, j)+[equation(y, j, x) for x in extra]])*w
            if i not in free:
                continue
            h = harmonics(y, j, 12)
            jac.append([w*(d(y)*h[m//2][0]+f(y)*h[m//2][1])
                        for (m, f), d in zip(rows, deriv, strict=True)]
                       +[w*derivative(y, j, x) for x in extra])
        correction = M(jac).transpose().solve(-residual).entries()
        amount = max(map(abs, correction))
        if amount < R('1e-270'):
            break
        if not amount < R('1e-7'):
            raise ArithmeticError('Newton step')
        for i, u in zip(free, correction, strict=True):
            moves[i] = (moves[i]+u).mid()
    else:
        raise ArithmeticError('iteration limit')
    return [[(pts[i][0]+moves[i]).mid().str(310, radius=False), pts[i][1], nums[i]]
            for i in [1, 2, 127]+free]


if __name__ == '__main__':
    ctx.dps = 700
    print(json.dumps(generate(low(25)+high())))

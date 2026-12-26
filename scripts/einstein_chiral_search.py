"""E57 numerical proposals. Only einstein_chiral.py certifies these finite fits."""
import json
import numpy as np
from scipy.optimize import linprog
from flint import arb as R, ctx
from einstein_mixed import SHIFT, high, low, vacuum, harmonics
from modular_spin_pilot import whiten


def grid():
    for i in range(88, 160*32+1):
        step = 1 if i <= 320 else 4 if i <= 512 else 8 if i <= 864 else 16 if i <= 1536 else 32
        if i%step:
            continue
        k = i//32
        spins = range(k+1) if k <= 13 else sorted({0, 1, 2, 3, 4, 6, k//3, k//2, 3*k//4, k-1, k})
        for j in spins:
            yield i, j


def table(rows):
    p = 2*R.pi()
    A = [[x.mid() for x in vacuum(rows)]]
    points = list(grid())
    for i, j in points:
        t = R(i)/32
        if j == 0:
            d = t.sqrt()-SHIFT.sqrt()
            weight = (-p*d*d).exp()
            vals = [weight*f(t) for m, f in rows]
        h = harmonics(t, j, 12)
        A.append([(v*h[m//2][0]).mid() for v, (m, _) in zip(vals, rows, strict=True)])
    return np.array(points), whiten(A)[0]


def extend(points, X):
    p, a = 2*np.pi, 5.25
    t, j = points[:, 0]/32, points[:, 1]
    # The first whitened coordinate is a scalar multiple of L_1.
    raw = 1+2*p*a-2*np.exp(-p)*(1+2*p*(a-1))+np.exp(-2*p)*(1+2*p*(a-2))
    logw = np.log(X[1:, 0]*raw/X[0, 0]/(1-2*p*t))+p*(a+t)

    def val(l, r, x):
        q = np.exp(-p*l)
        V = np.exp(p*a*(l+r)/2)*(1-2*q*np.cos(p*x)+q*q if x else (1-q)*(1-np.exp(-p*r)))
        u, w = logw-p*t*(l+r)/2, p*j*(r-l)/2
        return np.r_[V, (np.exp(u+w)+np.exp(u-w))/2*np.cos(p*j*x)]

    def add(l, r, x):
        d = l*r+x*x
        y = val(l, r, x)-val(r/d, l/d, -x/d)/np.sqrt(d)
        return y/max(abs(y[0]), np.exp(p*a/l)/l if x else 0)

    tests = [(.35, 1.7, 0), (.175, 2.25, 0), (10/17, 10/17, 0), (4/9, 4/9, 0),
             (11/16, 11/16, .5), (11/16, 11/16, 0), (.75, .75, .5)]
    return np.column_stack([X]+[add(*s) for s in tests])


def search(points, B, mode):
    i, j = points.T
    keep = np.where((i >= 96) | (mode == 0) | ((i == mode) & (j <= 1)))[0]
    A = B[keep+1]
    D = A/np.linalg.norm(A, axis=1)[:, None]
    result = linprog(np.ones(len(A)), A_eq=D.T, b_eq=-B[0], method='highs-ipm',
                     options={'primal_feasibility_tolerance': 1e-9, 'dual_feasibility_tolerance': 1e-9})
    if not result.success:
        raise ArithmeticError(result.message)
    return points[keep[result.x > 1e-12]].tolist()


def run(rows):
    with ctx.workdps(320):
        points, X = table(rows)
    B = extend(points, X)
    return {str(mode): search(points, B, mode) for mode in (0, 88, 90)}


if __name__ == '__main__':
    ctx.dps = 450
    print(json.dumps(run(low(25)+high())))

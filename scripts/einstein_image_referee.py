"""Standalone Arb check of the 167 projected equations on shared-15."""
from pathlib import Path
from time import perf_counter
import json
from flint import arb, arb_mat, ctx

DATA = Path(__file__).resolve().parents[1] / "data/derived/einstein/shared-15.json"
VAC = [(0, 0), (12, 1), (24, 0)]
ORDER = 896


def odd(x, a, end):
    prev, cur = arb(0), arb(1)
    for k in range(end):
        prev, cur = cur, ((2*k + 1 + a - x)*cur - (k+a)*prev)/(k+1)
        if k % 2 == 0:
            yield cur


def base(i, j, p):
    d = arb(i)/12
    t = d - arb(21)/4
    x = 2*p*t
    b = arb(3)/4
    y = arb(3).sqrt()/2
    z = 2*p*y
    u = z*t
    g = (-1)**j * ((1-y)*p*t).exp()
    values = list(odd(x, 0, 159))
    values.extend((2*j*j-t*t)*v for v in odd(x, 4, 77))
    values.extend([((1-b)*p*t).exp() - ((1-1/b)*p*t).exp()/b,
                   g*(1-u), g*(u*u-2*u-1+(z*j)**2)])
    w = (-p*d).exp()
    return [w*v for v in values]


def error(b, p, n):
    # Ellipse for x in [-1/2,1/2]. Both b +/- ix have real part >= gap.
    # Split the J cosine into exponentials. The resulting exponents are
    # -p/2 times (t+J)/(b+ix) + (t-J)/(b-ix), or with J negated.
    # Thus their moduli are <=1 for t>=J, <=exp(p*5.25/gap) for VAC.
    # 1/sqrt(s) is analytic there with modulus <=1/gap.
    rho = arb(15)/8
    h = (rho-1/rho)/4
    gap = b-h
    assert gap > 0
    # Chebyshev coefficients <= 2 M rho^(-k). Positive quadrature
    # and integration each have norm 1 and agree through degree 2n-1.
    tail = 4*(2*p*h).exp()/gap * rho**(-2*n)/(1-1/rho)
    return arb(0, tail), arb(0, tail*(p*21/(4*gap)).exp())


def projected(points, nodes, b, p):
    err, verr = error(b, p, 2*len(nodes))
    sums = [[arb(0) for _ in points] for _ in range(3)]
    chunks = [divmod(i-63, 32) for i, j in points]
    jmax = max(j for i, j in points)
    for x, weight in nodes:
        s = x*x + b*b
        w = weight/s.sqrt()
        c = (p*x).cos()
        c2 = 2*c*c-1
        # Cache cos(j theta) and powers for exp(-pbt/s).
        a = (p*x/s).cos()
        cs = [arb(1), a]
        twice = 2*a
        for _ in range(2, jmax+1):
            cs.append(twice*cs[-1]-cs[-2])
        q = (-p*b/(12*s)).exp()
        low = [arb(1)]
        for _ in range(31):
            low.append(low[-1]*q)
        step = low[-1]*q
        high = {0: w}
        for r in range(1, max(chunks)[0]+1):
            high[r] = high[r-1]*step
        high[-1] = w/step
        high[-2] = high[-1]/step
        for l, ((_, j), (r, f)) in enumerate(zip(points, chunks)):
            term = high[r]*low[f]*cs[j]
            sums[0][l] += term
            sums[1][l] += term*c
            sums[2][l] += term*c2
    for l, (i, j) in enumerate(points):
        for m in range(3):
            direct = (-p*b*(i-63)/12).exp()/(2 if j else 1) if j == m else 0
            sums[m][l] = direct - sums[m][l] + (verr if l < 3 else err)
    return sums


def verify(A, rhs, levels, scale):
    n = len(levels)
    identity = arb_mat(n, n)
    for i in range(n):
        identity[i, i] = 1
    R = A.mid().solve(identity, algorithm="approx").mid()
    x = (R*rhs.mid()).mid()
    # Enclose the exact solution in an infinity-norm ball via Neumann series.
    defect = identity - R*A
    norm = max(sum(abs(v) for v in row).upper() for row in defect.tolist())
    print("defect norm <=", norm.str(10))
    if not norm < 1:
        raise ArithmeticError("unverified inverse")
    residual = R*(rhs-A*x)
    radius = max(v.abs_upper() for v in residual.entries())/(1-norm)
    print("scaled error <=", radius.str(10))
    sol = [(v+arb(0, radius))*s for v, s in zip(x.entries(), scale)]
    pos = [l for l, v in enumerate(sol) if v > 0]
    neg = [l for l, v in enumerate(sol) if v < 0]
    print("positive", len(pos), "negative", len(neg), "unresolved", n-len(pos)-len(neg))
    for l in neg:
        print("negative", levels[l], sol[l].str(18))
    if len(pos) == n:
        print("YES, minimum N lower bound", min(v.lower() for v in sol).str(18))
    elif neg:
        print("NO, unique solution has negative entries")
    else:
        raise ArithmeticError("sign undetermined")


def main():
    ctx.dps = 350
    p = 2*arb.pi()
    levels = json.loads(DATA.read_text())["points"]
    assert len(levels) == len(set(map(tuple, levels))) == 167
    assert all(i-63 >= 12*j >= 0 for i, j in levels)
    points = VAC + levels
    scale = [(2*p*(arb(21)*(i-63)/48).sqrt()).exp().mid() for i, j in levels]
    rows = list(zip(*(base(i, j, p) for i, j in points)))
    assert len(rows) == 122 and ORDER % 2 == 0
    # Even integrands. The factor two cancels the half-length Jacobian.
    nodes = [(x/2, w) for x, w in
             (arb.legendre_p_root(ORDER, k, weight=True) for k in range(ORDER//2))]
    for k in [*range(17, 31), 32]:
        rows.extend(projected(points, nodes, arb(k)/40, p))
    print("matrix assembled", round(perf_counter()-start, 3))
    A = arb_mat([[v*s for v, s in zip(row[3:], scale)] for row in rows])
    rhs = arb_mat([[-row[0]+2*row[1]-row[2]] for row in rows])
    verify(A, rhs, levels, scale)


if __name__ == "__main__":
    start = perf_counter()
    try:
        main()
    finally:
        print("solver seconds", round(perf_counter()-start, 3))

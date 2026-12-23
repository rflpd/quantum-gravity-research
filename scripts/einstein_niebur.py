"""Even Niebur coefficients by modular collocation. Use --enclose for certified parameters."""
import argparse
import json
from pathlib import Path

from flint import arb as R, arb_mat as Mat, ctx


def scalar(n):
    if not n:
        return R(2)
    return R.pi()**n * 4**n * R(n).fac() / (n * R(2*n).fac() * R(2*n+1).zeta())


def source(x, y, n):
    # Average of the m=1,-1 seeds. The nonzero cosine coefficient is B(+k)+B(-k).
    return y.sqrt() * ((2*x).cos_pi() * (2*R.pi()*y).bessel_i(n) + scalar(n) / y**n)


def collocate(size, count, highest, height, sample_factor=2, enclose=False):
    if enclose and (size != 94 or count>40 or highest>6 or sample_factor!=2 or
                    height!="0.5" or ctx.dps!=230):
        raise ValueError("estimates calibrated only to registered settings")
    y = R(height)
    m = sample_factor * size
    xs = [(R(i)+R(1)/2)/(2*m) for i in range(m)]
    images = [(-x/(x*x+y*y), y/(x*x+y*y)) for x in xs]
    dct = Mat(size, m, [(2*k*x).cos_pi()*2/m for k in range(1, size+1) for x in xs])
    arg = [2*R.pi()*k*h for _, h in images+[(0,y)] for k in range(1,size+1)]
    cosines = [(2*k*x).cos_pi()*h.sqrt() for x,h in images for k in range(1,size+1)]
    # Trapezoidal K integrals. For a fixed height use powers of
    # exp(-2πh cosh t) to obtain every harmonic in the same pass.
    prev, cur = [], []
    step = R(2) / ctx.dps
    cosh = [(i*step).cosh() for i in range(1, (736 if enclose else 3*ctx.dps)+1)]
    for _, h in images+[(0,y)]:
        a = [R(0)]*size
        b = [R(0)]*size
        for c, wt in [(R(1), step/2)] + [(c, step) for c in cosh]:
            q = (-2*R.pi()*h*c).exp()
            v = q*wt
            for i in range(size):
                a[i] += v
                b[i] += v*c
                v *= q
        if enclose:
            # Analytic trapezoid and tail bounds for K0,K1 (see E28).
            a = [v+R(0,"1e-355") for v in a]
            b = [v+R(0,"1e-355") for v in b]
        prev.extend(a)
        cur.extend(b)
    ident = Mat(size,size)
    for i in range(size):
        ident[i,i] = 1
    table = []
    for n in range(count):
        base = [y.sqrt()*v for v in prev[-size:]]
        response = Mat(m, size, [cs*v/base[i%size] for i,(cs,v) in enumerate(zip(cosines,prev))])
        diff = Mat(m, 1, [source(t,h,n)-source(x,y,n) for x,(t,h) in zip(xs,images)])
        rhs = dct*diff
        if enclose:
            rhs += Mat(size,1,[R(0,"1e-170")]*size)
        solution = (ident-dct*response).solve(rhs)
        row = [solution[k,0]/base[k] for k in range(highest)]
        if not all(v.is_finite() for v in row):
            raise ArithmeticError("collocation failed")
        table.append(row)
        if n+1 < count:
            prev, cur = cur, [a+2*(n+1)*b/t for a,b,t in zip(prev,cur,arg)]
    return table


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--enclose",action="store_true")
    ap.add_argument("output", type=Path)
    ap.add_argument("--size", type=int, default=36)
    ap.add_argument("--count", type=int, default=18)
    ap.add_argument("--highest", type=int, default=6)
    ap.add_argument("--dps", type=int, default=85)
    ap.add_argument("--height", default="0.5")
    ap.add_argument("--factor", type=int, default=2)
    args = ap.parse_args()
    ctx.dps = args.dps
    table = collocate(args.size,args.count,args.highest,args.height,args.factor,args.enclose)
    for n,row in enumerate(table):
        print(n, *(str(v.str(10)) for v in row[:2]))
    with args.output.open("x") as f:
        json.dump(dict(size=args.size, height=args.height, factor=args.factor, dps=ctx.dps,
                       enclose=args.enclose, values=[[v.str() if args.enclose else v.mid().str(radius=False) for v in row] for row in table]), f)

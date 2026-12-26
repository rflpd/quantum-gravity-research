"""E60. Polynomial rows of the infinite high-spin part of the candidate."""
from math import isqrt
from multiprocessing import Pool
from flint import arb as R, arb_poly as Poly, ctx
from einstein_packet import block
from einstein_mixed import SHIFT, column

LIMIT = 300


def setup(raw):
    global rows
    ctx.dps = 215
    rows = [(m, Poly([R(v) for v in f])) for m, f in raw]


def portion(first):
    p = 2*R.pi()
    total = [R(0) for _ in rows]
    for j in range(first, min(first+3, LIMIT)):
        for m in range(isqrt((LIMIT-j)//2)+1):
            with ctx.workdps(270+8*isqrt(j)):
                data = list(block(j, m))
            for d, c in data:
                t = j+d
                if t >= LIMIT:
                    continue
                w = 2*c*(-p*(SHIFT+t)).exp()
                total = [x+w*y for x, y in zip(total, column(rows, t, j), strict=True)]
    return [v.str(185) for v in total]


def bound(m, f):
    # Sum N exp(-pi*t/2) < exp(300). Use |T_k| <= 1 on physical support.
    if f.degree()+m > 399 or LIMIT < 300:
        raise ValueError('envelope')
    return (R(300)-2*R.pi()*(SHIFT+R(3)*LIMIT/4)).exp()*sum(
        abs(c)*R(LIMIT)**(i+m) for i, c in enumerate(f.coeffs()))


def moments(polys, workers=10):
    raw = [(m, [c.str(220) for c in f.coeffs()]) for m, f in polys]
    result = [R(0, bound(m, f).upper()) for m, f in polys]
    with Pool(workers, initializer=setup, initargs=(raw,)) as pool:
        for row in pool.imap(portion, range(23, LIMIT, 3)):
            result = [x+R(y) for x, y in zip(result, row, strict=True)]
    return result

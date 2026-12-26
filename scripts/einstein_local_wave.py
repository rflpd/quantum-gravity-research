"""E77. Compact rapidity tests of the full transformed cusp spectrum."""
from flint import arb as R, ctx
from einstein_window import term

START = 131072


def tail():
    n, k = R(START), R(1001)
    width = 10*n.sqrt()
    logbound = (12*R(10).log()+3*n.log()+2*(40*n).sqrt()
                -4*(width-k-k*(width/k).log()))
    # n times the derivative of the majorant's logarithm.
    slope = 3+(40*n).sqrt()-2*(width-k)
    if not slope < -2:
        raise ArithmeticError('tail slope')
    return (1+n)*logbound.exp()


def continuous(v):
    p = 2*R.pi()
    a, b = p*(R(21)/2).sqrt(), p*(R(13)/2).sqrt()
    h = R(2).log()
    centre, err = R(0), R(0)
    for j, u in ((1, h+v), (1, abs(h-v)), (2, v)):
        centre += (1 if j == 1 else -1)*term(j, u, False, a, b)
        err += term(j, u, True, a, b)
    return centre+R(0, err.upper())


def band(i, j, steps=1):
    """Enclose the density in v on [i,j]/10000 by adjacent cells."""
    if i < 0 or j > 9500 or i >= j or (j-i) % steps:
        raise ValueError('rapidity strip')
    it = (continuous(R(2*k+steps, steps)/20000) for k in range(i, j, steps))
    cover = next(it)
    for segment in it:
        cover = cover.union(segment)
    return cover


def checks():
    h = R(2).log()
    if not ((R('.95')+h).cosh() < R(11)/4 and 2*R('.8').cosh() < R(11)/4):
        raise ArithmeticError('gap')
    p = 2*(-R('.012')**2/(2*(R(2)*10000/(9*1000**3)))).exp()
    error = tail()
    results = []
    for k in (0, 6000, 7500):
        inner = band(max(0, k-120), k+120)
        outer = band(max(0, k-2000), k+2000, 10)
        if not inner > 0:
            raise ArithmeticError('core')
        lo = inner.lower()*(1-p)-abs(outer).upper()*p-error
        hi = inner.upper()+abs(outer).upper()*p+error
        # At 0.75, unknown positive spin-two terms can only increase the sum.
        results.append((lo.lower(), hi.upper() if k <= 6000 else None))
    return results


if __name__ == '__main__':
    ctx.dps = 65
    print("absolute tail", tail().str(9))
    results = checks()
    for k, (a, b) in zip((0, '.6', '.75'), results, strict=True):
        print(k, a.str(10), b.str(10) if b is not None else "lower only")
    print("absolute negative required", ((results[2][0]-results[0][1])/2).str(9))

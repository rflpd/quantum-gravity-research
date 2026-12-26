"""E66–67. Enclose per-spin Fourier coefficients on two height grids."""
from math import isqrt
from multiprocessing import Pool
from flint import arb as R, ctx
from einstein_delay import rule, arithmetic, switch

STOP = 440
BLOCKS = 20


def heights(offset):
    if offset not in (0, 1):
        raise ValueError('offset')
    return [R(230+offset+8*i)/1000 for i in range(13)]


def tail():
    """Per sign, at every y >= .23, including rounding and optional changes."""
    p, y = 2*R.pi(), R(23)/100
    a, k = p*R(10.5).sqrt(), BLOCKS
    r = R(2)*(2*a-2*p*y*(2*k+1)).exp()
    far = (k+1)**2*(2*a*(k+1)-2*p*y*k*k).exp()/(1-r)
    far *= (p*R(21)/8/(y-R('0.01'))).exp()/(1-(-p/100).exp())**2
    j = STOP
    root = R(j).sqrt()
    q = (a/(2*root)-p*y).exp()
    if not (0 < q < 1 and 0 < r < 1):
        raise ArithmeticError('tail ratios')
    high = (j+1)*(a*root-p*y*j).exp()/(1-q)**2
    high *= sum((m+1)**2*(a*(m+1)+a*(m+1)**2/(2*root)-2*p*y*m*m).exp()
                for m in range(k))
    return 64*(far+high)


def images(j, m, n, extra):
    a, b = 2*R.pi()*R(10.5).sqrt(), 2*R.pi()*R(6.5).sqrt()
    end = isqrt(isqrt(j+m*m))
    bound = max(end, 8) if extra else end
    terms = [(q, R(f.numerator)/f.denominator, arithmetic(q, j % q, ctx.prec))
             for q in range(1, bound+1) for f in [switch(q, j, m)]]
    for u, w in rule(n, ctx.prec):
        s = m+u
        x = (j+s*s).sqrt()
        main, corrections = R(0), []
        for q, f, (h, v, z) in terms:
            L, K = (a*x/q).cosh(), (b*x/q).cosh()
            F, G = (a*s/q).cosh(), (b*s/q).cosh()
            val = (h*(L*F+K*G)-v*K*F-z*L*G)*(4*w)/(q*x)
            main += f*val
            if extra and 3 <= q <= 8:
                corrections.append((1-f)*val)
        yield j+2*s*s, [main, R(2)]+corrections


def spin(j):
    ctx.dps = 120
    p = 2*R.pi()
    a = p*R(10.5).sqrt()
    n = 32+8*isqrt(1 << j.bit_length())
    # Components are unrounded, absolute rounding bound, missing q=3..8.
    out = [[R(0)]*26 for _ in range(8)]
    omitted = R(0)
    for m in range(BLOCKS):
        hot = -p*R(23)/100*(j+2*m*m)
        growth = a*((R(j)+(m+1)**2).sqrt()+m+1)
        bound = 64*(j+1)*(m+1)**2*(growth+hot).exp()
        if bound < R('1e-48'):
            omitted += bound
            continue
        correction = 96*(growth/3+hot).exp()
        extra = not correction < R('1e-48')
        if not extra:
            omitted += correction
        for t, coeffs in images(j, m, n+m*m, extra):
            step = (-p*t/1000).exp()
            step8 = step**8
            wt = step**230
            for i in range(0, 26, 2):
                alt = wt*step
                for row, c in zip(out, coeffs):
                    row[i] += wt*c
                    row[i+1] += alt*c
                wt *= step8
    out[0] = [x+R(0, omitted.upper()) for x in out[0]]
    return [[x.str(112) for x in row] for row in out]


def generate(workers=10):
    with Pool(workers) as pool:
        return list(pool.imap(spin, range(23, STOP), chunksize=2))

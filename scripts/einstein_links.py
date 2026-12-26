"""E66–67. Exact cancellation of arbitrary low-spin traces across modular images."""
from math import gcd, isqrt
from einstein_packet import rule
from flint import arb as R, arb_mat as M, ctx
from einstein_links_sum import BLOCKS, STOP, generate, heights, tail


def edges(ys):
    for i, y in enumerate(ys):
        for k, w in enumerate(ys[:i]):
            for c in range(1, 4):
                r = (1/(y*w)-c*c).sqrt()
                if not r > 0:
                    raise ValueError('height pair')
                for d in range(c):
                    if gcd(c, d) == 1:
                        a = pow(d, -1, c)
                        yield i, k, (r*y-d)/c, (a-r*w)/c


def cosines(x, count):
    angle = 2*R.pi()*x
    u = 2*angle.cos()
    h = [R(1), u/2]
    while len(h) < count:
        j = len(h)
        # Restart periodically to limit interval expansion in the recurrence.
        h.append((angle*j).cos() if j % 32 < 2 else u*h[-1]-h[-2])
    return h


def row(pair, size):
    i, k, x, z = pair
    r = [R(0)]*(23*size)
    r[i*23:(i+1)*23] = cosines(x, 23)
    r[k*23:(k+1)*23] = [-w for w in cosines(z, 23)]
    return r[1:]


# Discovery used a floating linear program. These integer directions are
# checked independently from the defining edge equations.
SEPARATORS = [
    {1: -38278637*10**14, 3: -37264578*10**21, 10: 21161761*10**27,
     11: -12193068*10**19, 12: 39665025*10**6},
    {1: -11270466*10**14, 3: -55324230*10**21, 10: 36217041*10**27,
     11: -11488073*10**19, 12: 45203250*10**6}]


def weights(ys, mix):
    pairs = list(edges(ys))
    n = 23*len(ys)-1
    chosen = pairs[:n]+[pairs[n+i] for i in mix]
    basis = M([row(e, len(ys)) for e in chosen[:n]])
    fixed = list(mix.values())
    rhs = M([fixed])*M([row(e, len(ys)) for e in chosen[n:]])
    x = basis.transpose().solve(-rhs.transpose()).entries()+list(map(R, fixed))
    if not all(v.is_finite() for v in x):
        raise ArithmeticError('weights')
    return list(zip(chosen, x, strict=True))


def response(ys, links, count=STOP):
    # Contract each common spin coefficient before widening its interval.
    out = [[R(0)]*count for _ in ys]
    for (i, k, x, z), w in links:
        out[i] = [a+w*b for a, b in zip(out[i], cosines(x, count), strict=True)]
        out[k] = [a-w*b for a, b in zip(out[k], cosines(z, count), strict=True)]
    if not all(v.contains(0) and v.rad() < R('1e-55') for r in out for v in r[:23]):
        raise ArithmeticError('low response')
    return out


def rounded(ys, H):
    """An error of two per node per sign, shared across all temperatures."""
    if not all((1000*(b-a)).contains(8) for a, b in zip(ys, ys[1:])):
        raise ValueError("uniform height step")
    start = int((1000*ys[0]).unique_fmpz())
    with ctx.workdps(72):
        p = 2*R.pi()
        total = R(0)
        for j in range(23, STOP):
            a = [4*y.sqrt()*row[j] for y, row in zip(ys, H, strict=True)]
            mag = sum(map(abs, a))
            for m in range(BLOCKS):
                n = 32+8*isqrt(1 << j.bit_length())+m*m
                coarse = n*mag*(-p*ys[0]*(j+2*m*m)).exp()
                if coarse < R('1e-37'):
                    total += coarse
                    continue
                for u, _ in rule(n, ctx.prec):
                    t = j+2*(m+u)**2
                    x = (-p*t/1000).exp()
                    ratio = x**8
                    y = a[-1]
                    for b in a[-2::-1]:
                        y = y*ratio+b
                    total += abs(y)*x**start
        return total


def apply(data, offset, mix=None):
    ys = heights(offset)
    links = weights(ys, mix or {0: 1})
    H = response(ys, links)
    sums = [R(0)]*8
    for j, items in zip(range(23, STOP), data, strict=True):
        for i, y in enumerate(ys):
            c = 2*y.sqrt()*H[i][j]
            for k, arr in enumerate(items):
                sums[k] += (abs(c) if k == 1 else c)*R(arr[2*i+offset])
    error = 4*tail()*sum(abs(w) for _, w in links)
    print("coarse budget", sums[1].str(6), flush=True)
    sums[1] = rounded(ys, H)
    return [sums[0]+R(0, error.upper())]+sums[1:]


def show(sums):
    base, radius, *diff = sums
    print('rounding', radius.str(10))
    for q in range(2, 9):
        val = base+sum(diff[:q-2])
        print(q, val.str(14), (val/radius).str(8))


def box_floor(sums):
    """Adversarial 0..1 coefficient for each independent missing image."""
    base, radius, *diff = sums
    if len(diff) != 6 or not radius > 0:
        raise ValueError('box')
    return base+sum(min(x.lower(), R(0)) for x in diff)


def verify(data):
    if not tail() < R('2.1e-55'):
        raise ArithmeticError('omission bound')
    for off in (0, 1):
        simple = apply(data, off)
        print('grid', off, 'first 299 edges')
        show(simple)
        if not simple[0] > R('1.8e10')*simple[1]:
            raise ArithmeticError('E65 comparison')
        combined = apply(data, off, SEPARATORS[off])
        lower = box_floor(combined)
        print('box floor', lower.str(8), 'allowance', combined[1].str(8),
              'multiple', (lower/combined[1]).str(8), flush=True)
        if not lower > 28*combined[1]:
            raise ArithmeticError('repair box')


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--workers', type=int, choices=range(1, 11), default=10)
    args = parser.parse_args()
    ctx.dps = 240
    verify(generate(args.workers))

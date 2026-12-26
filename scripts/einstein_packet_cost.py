"""E60. Sum the infinite rotating sector with explicit tail enclosures."""
from functools import partial
from multiprocessing import Pool
from flint import arb as R, ctx
from einstein_chiral import samples
from einstein_chiral_cap import budget
from einstein_strip import pairs
from einstein_packet import levels, spin_end, tail


def cases():
    for l, r in pairs():
        yield l, r, R(0)
    for l, r, x in samples():
        yield l, r, x
        d = l*r+x*x
        yield r/d, l/d, -x/d


def contribution(j, generate=levels):
    data = generate(j, 9)
    pi = R.pi()
    out = []
    cache = {}
    for i, (l, r, x) in enumerate(cases()):
        if j >= spin_end(l):
            out.append(R(0))
            continue
        B = l+r
        # Only the first 205 inputs are defined on the 1/200 lattice.
        key = (B*200).unique_fmpz() if i < 205 else None
        if key is None:
            rate = -pi*B
            val = sum(c*(rate*d).exp() for d, c in data)
        else:
            k = int(key)
            if k not in cache:
                rate = -pi*k/200
                cache[k] = sum(c*(rate*d).exp() for d, c in data)
            val = cache[k]
        val *= ((-2*pi*l*j).exp()+(-2*pi*r*j).exp())*(2*pi*j*x).cos()
        out.append(val)
    return out


def chunk(first, generate=levels):
    ctx.dps = 56
    totals = [R(0) for _ in cases()]
    for j in range(first, min(first+8, 750)):
        totals = [a+b for a, b in zip(totals, contribution(j, generate), strict=True)]
    return [v.str(56) for v in totals]


def aggregate(workers=10, generate=levels):
    totals = [R(0) for _ in cases()]
    with Pool(workers) as pool:
        for values in pool.imap(partial(chunk, generate=generate), range(23, 750, 8)):
            totals = [a+R(b) for a, b in zip(totals, values, strict=True)]
    for i, (l, r, _) in enumerate(cases()):
        totals[i] += R(0, tail(l, r, spin_end(l)).upper())
    return totals


def inspect(totals):
    slacks = [(1-value/budget(l, r), l, r) for value, (l, r)
              in zip(totals[:205], pairs(), strict=True)]
    worst = min(slacks, key=lambda z: z[0].lower())
    print('least relative slack', *(x.str(14) for x in worst), flush=True)
    if not all(s > 0 for s, _, _ in slacks):
        raise ArithmeticError('budget')
    return slacks


if __name__ == '__main__':
    ctx.dps = 80
    inspect(aggregate())

"""Exact small spin blocks with fixed even moments, including empty sites."""
from fractions import Fraction
from itertools import combinations
from math import prod


def vertices(counts, k):
    """Yield vertices for J=0,...,len(counts)-1 with powers 0,2,...,2k fixed.

    Entries are totals at |J|, including zeros. This is the nonnegative real
    relaxation. Cost grows as binomial(len(counts), k+1) below full rank.
    """
    if type(k) is not int or k < 0 or not counts:
        raise ValueError("expected at least one spin and a nonnegative integer k")
    if any(type(w) not in (int, Fraction) or w < 0 for w in counts):
        raise ValueError("use nonnegative exact counts")
    a = tuple(map(Fraction, counts))
    x = tuple(j*j for j in range(len(a)))
    if k >= len(a)-1:
        yield a
        return
    seen = set()
    for subset in combinations(range(len(a)), k+1):
        b = [Fraction()] * len(a)
        for j in subset:
            # Apply the supplied moment functional to a Lagrange basis polynomial.
            others = [x[i] for i in subset if i != j]
            b[j] = sum(w * prod(z-y for y in others) for z, w in zip(x, a)) / prod(
                x[j]-y for y in others)
            if b[j] < 0:
                break
        else:
            point = tuple(b)
            if point not in seen:
                seen.add(point)
                yield point

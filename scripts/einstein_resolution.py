"""Exact arithmetic checks of E23–25. No inference from finite sampling."""
from fractions import Fraction as Q
from math import isqrt

BAND = Q(201, 100)
ENDPOINTS = ((Q(-94, 100), Q(39, 100)), (Q(8, 100), Q(3, 100)))
SQRT2_LO = Q(141421356237, 10**11)
SQRT2_HI = SQRT2_LO + Q(1, 10**11)


def margin_lower(x, u, theta=BAND):
    """X=j. H=5/2+2√2 and k=3/2+√2. Bound H and k separately."""
    H_lo = Q(5, 2) + 2 * SQRT2_LO
    k_hi = Q(3, 2) + SQRT2_HI
    return H_lo - k_hi * u - x*x/u - (x+theta)**2/(1-u)


def separated_scaled_band(w):
    """w times the squared cutoff F, also defined at w=0 by continuity."""
    if not 0 <= w <= Q(1, 3):
        raise ValueError("Outside the separated regime")
    return 1/(1-w) + Q(1, 2) - w**2/(2*(1-w)**2) - 1/(2-w)


def square_rational(q):
    return isqrt(q.numerator)**2 == q.numerator and isqrt(q.denominator)**2 == q.denominator


def diagnose(h_squared, s, band=BAND):
    """Sufficient rejections only. The band is open, so equality survives."""
    if min(h_squared, s, band) <= 0:
        raise ValueError("Positive steps and band required")
    largest_squared = max(h_squared, s**2)
    if largest_squared * band**2 > 1:
        return "spacing"
    if not square_rational(h_squared / s**2) and 4*band**2*largest_squared > 1:
        return "join"
    return "undecided"


def frozen():
    for b in (2, 3, *range(6, 13)):
        h_squared = Q(21, 2*b*b)
        yield b, tuple(diagnose(h_squared, Q(1, m)) for m in (2, 3, 4))


if __name__ == "__main__":
    print("Lower bounds on X=j margins (decimal display)")
    print([float(margin_lower(*point)) for point in ENDPOINTS])
    print("b, diagnoses for s=1/2,1/3,1/4")
    for b, decisions in frozen():
        print(b, *decisions)

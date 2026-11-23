"""Exact nearest-even binary64 certificates for A+B*sqrt(d), d positive rational."""
from fractions import Fraction
import math
import struct


def sign(value):
    return (value > 0)-(value < 0)


def algebraic_sign(a, b, d):
    if d <= 0:
        raise ValueError('Positive radicand required')
    if b == 0:
        return sign(a)
    if b < 0:
        return -algebraic_sign(-a, -b, d)
    if a >= 0:
        return 1
    return sign(b*b*d-a*a)


def certifies(a, b, d, candidate):
    if not math.isfinite(candidate):
        return False
    previous = math.nextafter(candidate, -math.inf)
    following = math.nextafter(candidate, math.inf)
    if not math.isfinite(previous) or not math.isfinite(following):
        return False
    center = Fraction(candidate)
    lower, upper = (Fraction(previous)+center)/2, (center+Fraction(following))/2
    lo, hi = algebraic_sign(a-lower, b, d), algebraic_sign(a-upper, b, d)
    even = struct.unpack('>Q', struct.pack('>d', candidate))[0] & 1 == 0
    return (lo > 0 or lo == 0 and even) and (hi < 0 or hi == 0 and even)


def controls():
    d = Fraction(2)
    up, down = math.nextafter(1., math.inf), math.nextafter(1., -math.inf)
    upper_midpoint, lower_midpoint = (Fraction(1)+Fraction(up))/2, (Fraction(1)+Fraction(down))/2
    cases = [certifies(Fraction(1), Fraction(0), d, 1.),
             not certifies(Fraction(1), Fraction(0), d, up),
             certifies(upper_midpoint, Fraction(0), d, 1.),
             not certifies(upper_midpoint, Fraction(0), d, up),
             certifies(lower_midpoint, Fraction(0), d, 1.),
             not certifies(lower_midpoint, Fraction(0), d, down),
             certifies(Fraction(0), Fraction(1), d, math.sqrt(2)),
             certifies(Fraction(0), Fraction(-1), d, -math.sqrt(2)),
             certifies(Fraction(0), Fraction(0), d, 0.),
             not certifies(Fraction(0), Fraction(1), d, math.nextafter(math.sqrt(2), math.inf)),
             not certifies(Fraction(0), Fraction(1), d, math.nan)]
    assert all(cases)
    return dict(passed=True, cases=cases,
                scope='Exact rational, positive/negative radical, zero, both neighboring midpoint ties, adjacent-float rejection and NaN rejection. Extreme finite/overflow boundaries not supported.')

"""Exact reduction of rational functions into Q[t]/(t^2-d)."""
import sympy as s


def split(expression, symbol, radicand):
    modulus = s.Poly(symbol**2-radicand, symbol, domain=s.QQ)
    numerator, denominator = s.fraction(s.cancel(expression))
    numerator = s.Poly(numerator, symbol, domain=s.QQ)
    denominator = s.Poly(denominator, symbol, domain=s.QQ)
    reduced = (numerator.rem(modulus)*s.invert(denominator.rem(modulus), modulus)).rem(modulus)
    assert (numerator-reduced*denominator).rem(modulus).is_zero
    return reduced.nth(0), reduced.nth(1)


def controls(radicand):
    t = s.Symbol('t')
    cases = [(s.Rational(7, 3), (s.Rational(7, 3), s.Integer(0))),
             (t, (s.Integer(0), s.Integer(1))),
             (t*t, (radicand, s.Integer(0))),
             (t**3, (s.Integer(0), radicand)),
             (1/(1+t), (1/(1-radicand), -1/(1-radicand))),
             ((3+2*t)*(3-2*t), (9-4*radicand, s.Integer(0)))]
    rows = []
    for expression, expected in cases:
        observed = split(expression, t, radicand)
        assert observed == expected
        rows.append(dict(expression=str(expression), pair=[str(v) for v in observed]))
    modulus = s.Poly(t*t-radicand, t, domain=s.QQ)
    corrupt = s.Poly((1+1/(1-radicand)-t/(1-radicand))*(1+t)-1, t, domain=s.QQ)
    assert not corrupt.rem(modulus).is_zero
    return dict(passed=True, cases=rows, corrupted_pair_rejected=True)

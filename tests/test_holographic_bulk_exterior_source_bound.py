from fractions import Fraction
from pathlib import Path
import sys

from mpmath.ctx_iv import MPIntervalContext
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_exterior_source_bound import (
    exact_float, encode_interval, cap_derivative_bounds, evaluate, source_norm_bound,
    continuous_source_mass)


def endpoint(row, side):
    return Fraction(int(row[side]['numerator']), int(row[side]['denominator']))


def test_endpoint_serialization_and_binary_parameters():
    ctx = MPIntervalContext()
    ctx.dps = 40
    x = exact_float(ctx, .16)
    row = encode_interval(x)
    assert endpoint(row, 'lower') <= Fraction(.16) <= endpoint(row, 'upper')
    root = encode_interval(ctx.sqrt(2))
    assert endpoint(root, 'lower')**2 <= 2 <= endpoint(root, 'upper')**2


def test_cap_bounds_positive_and_scale_with_width():
    ctx = MPIntervalContext()
    a = cap_derivative_bounds(ctx, ctx.mpf(1)/4)
    b = cap_derivative_bounds(ctx, ctx.mpf(1)/2)
    assert a[0] == 1
    for j in range(1, 4):
        ratio = encode_interval(a[j]/b[j])
        assert endpoint(ratio, 'lower') <= 2**j <= endpoint(ratio, 'upper')
        assert a[j].a > 0


def test_tail_bounds_decrease_and_precision_enclosures_overlap():
    low, high = evaluate(30), evaluate(50)
    for label in low['results']:
        a, b = low['results'][label], high['results'][label]
        for ra, rb in zip(a['rows'], b['rows']):
            xa, xb = ra['covariant_response_bound'], rb['covariant_response_bound']
            assert max(endpoint(xa, 'lower'), endpoint(xb, 'lower')) <= min(endpoint(xa, 'upper'), endpoint(xb, 'upper'))
        for rows in (a['rows'][:7], a['rows'][7:]):
            for first, second in zip(rows, rows[1:]):
                assert endpoint(first['orthonormal_response_bound'], 'lower') > endpoint(second['orthonormal_response_bound'], 'upper')


def test_source_mass_linear_and_radial_mass_squared():
    ctx = MPIntervalContext()
    ctx.dps = 40
    common = (ctx, ctx.mpf(4)/25, ctx.mpf(1)/4, ctx.mpf(2)/5)
    base, _ = source_norm_bound(*common, ctx.mpf(1), ctx.mpf(1))
    twice, _ = source_norm_bound(*common, ctx.mpf(2), ctx.mpf(1))
    radial, _ = source_norm_bound(*common, ctx.mpf(1), ctx.mpf(2))
    for value, expected in ((twice/base, 2), (radial/base, 4)):
        row = encode_interval(value)
        assert endpoint(row, 'lower') <= expected <= endpoint(row, 'upper')


def test_angular_integral_identity_and_nested_mass_bounds():
    a, b, rho = sp.symbols('a b rho', positive=True)
    third = sp.diff(1/sp.sqrt(a*a-b*b), a, 2)/2
    expected = (2*a*a+b*b)/(2*(a*a-b*b)**sp.Rational(5, 2))
    assert sp.simplify(third-expected) == 0
    assert sp.expand((a*a-b*b).subs({a: 1+rho*rho, b: 2*rho})-(1-rho*rho)**2) == 0
    ctx = MPIntervalContext()
    ctx.dps = 40
    coarse, fine = [encode_interval(continuous_source_mass(ctx, n)) for n in (32, 64)]
    assert endpoint(coarse, 'lower') < endpoint(fine, 'lower')
    assert endpoint(fine, 'upper') < endpoint(coarse, 'upper')
    assert Fraction(1, 100) < endpoint(fine, 'lower') < endpoint(fine, 'upper') < Fraction(1, 10)

from fractions import Fraction
from pathlib import Path
import sys

import mpmath as mp
from mpmath.ctx_iv import MPIntervalContext
import pytest
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_exterior_radial_tail_bound as radial


def endpoint(value, side):
    return Fraction(int(value[side]['numerator']), int(value[side]['denominator']))


def contains(value, expected):
    row = radial.encode_interval(value)
    assert endpoint(row, 'lower') <= expected <= endpoint(row, 'upper')


def test_exact_cutoff_factorization_and_endpoint_order():
    t = sp.symbols('t')
    polynomial = 1-10*t**3+15*t**4-6*t**5
    assert sp.expand(polynomial-(1-t)**3*(1+3*t+6*t*t)) == 0
    assert sp.factor(sp.diff(polynomial, t)) == -30*t**2*(t-1)**2
    assert [sp.diff(polynomial, t, k).subs(t, 1) for k in range(3)] == [0]*3
    assert (1+3*t+6*t*t).subs(t, 1) == 10


def test_moment_majorants_against_independent_quadrature():
    ctx = MPIntervalContext()
    ctx.dps = 50
    q = radial.CollarWeight(.04, .4, 36).normalization
    args = [radial.exact_float(ctx, v) for v in (.4, .04, q)]
    bounds = radial.radial_moment_bounds(ctx, *args)
    # Numerical sanity only: cancel the endpoint singularity analytically.
    with mp.workdps(55):
        r, eps, norm = [mp.mpf(v) for v in (.4, .04, q)]
        for k, bound in enumerate(bounds, 1):
            left = mp.quad(lambda x: mp.exp(-x/eps)/(eps*norm*(r-x)**k), [0, r/2])
            def right(x):
                t = 2*x/r-1
                return (mp.exp(-x/eps)/(eps*norm)*8/r**3
                        *(r-x)**(3-k)*(1+3*t+6*t*t))
            actual = left+mp.quad(right, [r/2, r])
            upper = endpoint(radial.encode_interval(bound), 'upper')
            assert 0 < actual < mp.mpf(upper.numerator)/upper.denominator


def test_mass_linear_and_inverse_normalization_squared():
    ctx = MPIntervalContext()
    ctx.dps = 45
    r, eps, q = [radial.exact_float(ctx, v) for v in (.4, .04, .998)]
    base, constants = radial.source_norm_bound(ctx, r, eps, q, ctx.mpf(1))
    twice, _ = radial.source_norm_bound(ctx, r, eps, q, ctx.mpf(2))
    scaled, changed = radial.source_norm_bound(ctx, r, eps, q/2, ctx.mpf(1))
    contains(twice/base, 2)
    contains(scaled/base, 4)
    for key in ('J1', 'J2', 'J3'):
        contains(changed[key]/constants[key], 2)
    for key in ('M', 'H'):
        contains(changed[key]/constants[key], 4)


def test_report_precision_decrease_and_covariant_scaling():
    low, high = radial.evaluate(30), radial.evaluate(50)
    assert high['continuous_mass_panels'] == 512
    assert high['kernel_majorant_start'] == 4
    for label in high['results']:
        rows = high['results'][label]['rows']
        assert [(v['observer_z'], v['cutoff']) for v in rows] == [
            (z, d) for z in (.8, 1.) for d in (8, 12, 16, 20, 24, 28, 32)]
        for a, b in zip(low['results'][label]['rows'], rows):
            x, y = a['covariant_response_bound'], b['covariant_response_bound']
            assert max(endpoint(x, 'lower'), endpoint(y, 'lower')) <= min(
                endpoint(x, 'upper'), endpoint(y, 'upper'))
            orth = b['orthonormal_response_bound']
            factor = Fraction(b['observer_z'])**2
            assert endpoint(y, 'lower')*factor <= endpoint(orth, 'upper')
            assert endpoint(orth, 'lower') <= endpoint(y, 'upper')*factor
        for group in (rows[:7], rows[7:]):
            for a, b in zip(group, group[1:]):
                assert endpoint(a['orthonormal_response_bound'], 'lower') > endpoint(
                    b['orthonormal_response_bound'], 'upper')


def test_cli_exclusive_output_without_writing(monkeypatch):
    # Existing test file is a read-only collision target; no report is created.
    monkeypatch.setattr(radial, 'evaluate', lambda *a: pytest.fail('evaluated before collision check'))
    with pytest.raises(FileExistsError):
        radial.main(['--output', __file__])


def test_invalid_parameters():
    ctx = MPIntervalContext()
    for values in ((0, 1, 1), (1, 0, 1), (1, 1, 0), (1, 1, -1)):
        with pytest.raises(ValueError):
            radial.radial_moment_bounds(ctx, *(ctx.mpf(v) for v in values))
    with pytest.raises(ValueError):
        radial.evaluate(10)

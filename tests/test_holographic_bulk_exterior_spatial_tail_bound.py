from fractions import Fraction
from pathlib import Path
import sys

from mpmath.ctx_iv import MPIntervalContext
import pytest
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_exterior_spatial_tail_bound as bound


def endpoint(value, side):
    return Fraction(int(value[side]['numerator']), int(value[side]['denominator']))


def test_plane_tail_integrals_exact():
    r, length, ell = sp.symbols('r L ell', positive=True)
    assert sp.integrate(2*sp.pi*r*r**-12, (r, length, sp.oo)) == sp.pi/(5*length**10)
    gaussian = sp.integrate(2*sp.pi*r*sp.exp(-r*r/(8*ell*ell)), (r, length, sp.oo))
    assert sp.simplify(gaussian-8*sp.pi*ell*ell*sp.exp(-length*length/(8*ell*ell))) == 0


def test_enclosures_geometry_and_positive_far_term():
    reports = [bound.evaluate(dps) for dps in (30, 50)]
    for label in reports[0]['results']:
        low, high = [report['results'][label]['rows'] for report in reports]
        for a, b in zip(low, high):
            for ratio in b['cylinder_endpoint_ratios']:
                assert endpoint(ratio, 'upper') < 1
            assert endpoint(b['separation_ratio'], 'lower') > 1
            assert endpoint(b['far_slab_bound'], 'lower') > 0
            assert endpoint(b['gaussian_exponent'], 'lower') > 1000
            x, y = a['covariant_response_bound'], b['covariant_response_bound']
            assert max(endpoint(x, 'lower'), endpoint(y, 'lower')) <= min(endpoint(x, 'upper'), endpoint(y, 'upper'))
        for rows in (high[:9], high[9:]):
            for a, b in zip(rows, rows[1:]):
                assert endpoint(a['covariant_response_bound'], 'lower') > endpoint(b['covariant_response_bound'], 'upper')


def test_cutoff_protocol_rejects_too_small_radius():
    ctx = MPIntervalContext()
    with pytest.raises(ValueError, match='D>=8'):
        bound.row(ctx, ctx.mpf('.4'), ctx.mpf('.16'), ctx.mpf(1), ctx.mpf(1), {}, (1, 0, 0), 6, ctx.mpf(1))


def test_original_source_mass_enters_once():
    ctx = MPIntervalContext()
    ctx.dps = 40
    radius, ell, eps, q = [ctx.mpf(v) for v in ('.4', '.16', '.04', '1')]
    _, constants = bound.source_norm_bound(ctx, radius, eps, q, ctx.mpf(1))
    rows = [bound.row(ctx, radius, ell, q, ctx.mpf(m), constants, (1., 0., 0.), 12, ctx.mpf(1)) for m in (1, 2)]
    a, b = [r['covariant_response_bound'] for r in rows]
    assert endpoint(b, 'lower') <= 2*endpoint(a, 'upper')
    assert 2*endpoint(a, 'lower') <= endpoint(b, 'upper')

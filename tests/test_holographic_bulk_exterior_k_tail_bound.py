from pathlib import Path
import sys

import pytest
from mpmath.ctx_iv import MPIntervalContext

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_exterior_k_tail_bound import bound
from holographic_bulk_exterior_source_bound import exact_float
from holographic_bulk_collar_smear_transport import CollarWeight


def fixture():
    ctx = MPIntervalContext()
    ctx.dps = 40
    w = CollarWeight(.04, .4, 36)
    return ctx, [exact_float(ctx, v) for v in w.z], [exact_float(ctx, v) for v in w.measure*w.base(w.z)[0]]


def test_positive_tail_decreases_with_cutoff_and_depth():
    c, r, a = fixture()
    values = [bound(c, exact_float(c, z), c.mpf(k), c.mpf(1), r, a)
              for z, k in ((.4, 48), (.4, 64), (.8, 48))]
    for key in values[0]:
        assert values[0][key].a > 0
    for key in ('covariant_stress_difference_bound', 'scalar_square_difference_bound'):
        assert values[1][key].b < values[0][key].a
        assert values[2][key].b < values[0][key].a


def test_source_mass_multiplies_once():
    c, r, a = fixture()
    x = bound(c, c.mpf(1), c.mpf(48), c.mpf(1), r, a)
    y = bound(c, c.mpf(1), c.mpf(48), c.mpf(2), r, a)
    for key in ('covariant_stress_difference_bound', 'scalar_square_difference_bound'):
        ratio = y[key]/x[key]
        assert ratio.a <= 2 <= ratio.b


def test_depth_damping_tightens_error_without_changing_full_field_bound():
    c, r, a = fixture()
    mass = exact_float(c, .064)
    plain = bound(c, exact_float(c, .4), c.mpf(48), mass, r, a)
    damped = bound(c, exact_float(c, .4), c.mpf(48), mass, r, a, True)
    for key in ('delta_field', 'delta_gradient_norm', 'covariant_stress_difference_bound', 'scalar_square_difference_bound'):
        assert damped[key].b < plain[key].a
    for key in ('full_field_bound', 'full_gradient_norm_bound'):
        assert str(damped[key]) == str(plain[key])
    assert damped['covariant_stress_difference_bound'].b < c.mpf('3e-15')


@pytest.mark.parametrize('kind', ['depth', 'cutoff', 'mass', 'atom', 'support'])
def test_invalid_inputs_rejected(kind):
    c, r, a = fixture()
    z, k, mass = c.mpf(1), c.mpf(48), c.mpf(1)
    if kind == 'depth': z = c.mpf(.3)
    elif kind == 'cutoff': k = c.mpf(0)
    elif kind == 'mass': mass = c.mpf(-1)
    elif kind == 'atom': a[0] = c.mpf(-1)
    else: r[0] = c.mpf(.4)
    with pytest.raises(ValueError): bound(c, z, k, mass, r, a)

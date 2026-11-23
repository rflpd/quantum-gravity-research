import os
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_factorized_exterior import FactorizedExterior, FactorProducts, Factors
from holographic_bulk_local_blas import LocalBlas, LocalBlasExterior


@pytest.fixture
def library():
    value = os.environ.get('HOLOGRAPHIC_LOCAL_BLAS')
    if not value:
        pytest.skip('Explicit LP64 local BLAS path required.')
    return value


def test_product_adapter_preserves_axes(library):
    rng = np.random.default_rng(139)
    c, a, b = rng.normal(size=(5, 7)), rng.normal(size=(7, 3)), rng.normal(size=(3, 4))
    adapter = FactorProducts(LocalBlas(library))
    np.testing.assert_allclose(adapter.product(c, Factors(a, b)), (c@a)@b, rtol=1e-12, atol=1e-14)
    np.testing.assert_allclose(adapter.product(c, a), c@a, rtol=1e-12, atol=1e-14)


@pytest.mark.parametrize('z', [.401, .8, 2.])
def test_factorized_jets_and_state_match(library, z):
    config = dict(library=library, source=2, order=8, cutoff=64., radial_order=36, transition=64)
    dense, fast = LocalBlasExterior(**config), FactorizedExterior(**config)
    for name in ('bx', 'by', 'weights', 'fy', 'k', 'q', 'wk', 'wq'):
        np.testing.assert_array_equal(getattr(dense, name), getattr(fast, name))
    assert fast.weight.normalization == dense.weight.normalization
    points = [[.3, .4], [-.2, .7], [.3, -.4]]
    for reference, actual in zip(dense.jets(z, points, 7), fast.jets(z, points, 7), strict=True):
        for x, y in zip(reference, actual, strict=True):
            np.testing.assert_allclose(x, y, rtol=2e-11, atol=2e-13)
    for x, y in zip(dense.stress_points(z, points), fast.stress_points(z, points), strict=True):
        np.testing.assert_allclose(x, y, rtol=2e-11, atol=2e-13)
    before = fast.multipliers(z)
    assert fast.multipliers(z) is before
    assert not before[0].left.flags.writeable
    fast.multipliers(z+.1)
    assert fast.cached_depth == z+.1
    assert fast.cached_factors is not before


def test_rank_one_is_not_silently_accepted(library):
    config = dict(library=library, source=2, order=8, cutoff=64.)
    dense, poor = LocalBlasExterior(**config), FactorizedExterior(rank=1, **config)
    a, _ = dense.stress_points(.401, [[.3, .4]])
    b, _ = poor.stress_points(.401, [[.3, .4]])
    assert np.linalg.norm(a-b)/np.linalg.norm(a) > 1e-3
    with pytest.raises(ValueError, match='rank'):
        FactorizedExterior(rank=True, **config)
    with pytest.raises(ValueError, match='dimensions'):
        FactorizedExterior(rank=10000, **config)
    with pytest.raises(ValueError, match='depth'):
        poor.multipliers(.4)

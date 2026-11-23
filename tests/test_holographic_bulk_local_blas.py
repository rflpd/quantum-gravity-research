import os
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_local_blas import LocalBlas, LocalBlasExterior
from holographic_bulk_exterior_fourier_ring import ExteriorFourierRing


@pytest.fixture
def library():
    path = os.environ.get('HOLOGRAPHIC_LOCAL_BLAS')
    if not path:
        pytest.skip('Explicit LP64 OpenBLAS library required.')
    return path


def test_products_and_input_validation(library):
    blas = LocalBlas(library)
    rng = np.random.default_rng(139)
    a, b = rng.normal(size=(19, 13)), rng.normal(size=(13, 7))
    for left, right in [(a, b), (a[::-1], b[:, ::-1]), (a.T, a)]:
        aa, bb = left.copy(), right.copy()
        np.testing.assert_allclose(blas.product(left, right), left@right, rtol=1e-12, atol=1e-13)
        np.testing.assert_array_equal(left, aa)
        np.testing.assert_array_equal(right, bb)
    np.testing.assert_array_equal(blas.product(np.empty((3, 0)), np.empty((0, 2))), np.zeros((3, 2)))
    with pytest.raises(ValueError, match='float64'):
        blas.product(a.astype(np.float32), b)
    with pytest.raises(ValueError, match='compatible'):
        blas.product(a, a)


@pytest.mark.parametrize('z,batch', [(.401, 1), (.8, 7), (2., 16)])
def test_jets_stress_and_frozen_arrays(library, z, batch):
    settings = dict(source=2, order=8, cutoff=64., radial_order=12)
    reference = ExteriorFourierRing(**settings)
    local = LocalBlasExterior(library=library, **settings)
    for name in ('bx', 'weights', 'fy', 'pk', 'pq', 'momentum'):
        np.testing.assert_array_equal(getattr(reference, name), getattr(local, name))
    assert reference.weight.normalization == local.weight.normalization
    xy = [[.3, .4], [.3, -.4], [-.2, .7]]
    for a, b in zip(reference.jets(z, xy, batch), local.jets(z, xy, batch), strict=True):
        for x, y in zip(a, b, strict=True):
            np.testing.assert_allclose(x, y, rtol=2e-12, atol=2e-14)
    for x, y in zip(reference.stress_points(z, xy, batch), local.stress_points(z, xy, batch)):
        np.testing.assert_allclose(x, y, rtol=2e-12, atol=2e-14)
    with pytest.raises(ValueError, match='paired'):
        list(local.jets(z, [[np.nan, 0.]]))
    with pytest.raises(ValueError, match='positive integer'):
        list(local.jets(z, xy, True))
    with pytest.raises(ValueError, match='z>R'):
        list(local.jets(.4, xy))

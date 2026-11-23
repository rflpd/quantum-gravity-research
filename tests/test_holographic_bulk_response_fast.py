import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_continuum_plane_real import RealContinuumPlane
from holographic_bulk_continuum_plane_blas import BlasContinuumPlane
from holographic_bulk_euclidean_kernel import contract
from holographic_bulk_euclidean_kernel_fast import contract as fast_contract


def test_contiguous_and_cached_plane_equivalence():
    old = RealContinuumPlane(source=2)
    new = BlasContinuumPlane(source=2)
    for z in (.08, .8):
        args = (z, np.array([-.3, .2]), np.array([-.4, -.18, 0., .18, .4]))
        for a, b in zip(new.plane(*args, batch=5), old.plane(*args, batch=3)):
            np.testing.assert_allclose(a, b, rtol=1e-10, atol=2e-12)


def test_fast_kernel_against_original_fallback():
    point = np.array([.8, .3, .4])
    sources = np.array([[.001, 1.3, -1.4], [.2, -.3, -.4], [.80001, .3, .4]])
    rng = np.random.default_rng(31)
    t = rng.normal(size=(3, 3, 3))
    t += t.transpose(0, 2, 1)
    np.testing.assert_allclose(fast_contract(point, sources, t), contract(point, sources, t), rtol=1e-10, atol=1e-12)

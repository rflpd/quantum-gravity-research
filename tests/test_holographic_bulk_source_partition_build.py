import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_source_partition_build import build_partition
from holographic_bulk_source_partition import partition
from holographic_bulk_continuum_plane_blas import BlasContinuumPlane


def test_direct_partition_builder_matches_full_then_slice():
    config = dict(order=4, cutoff=32., radial_order=12, transition=24)
    old = BlasContinuumPlane(source=8, **config)
    original = partition(old, 1, 3)
    new, built = build_partition(8, 1, 3, **config)
    assert original == built
    for name in ('bx', 'by', 'weights', 'fy', 'unique', 'inverse'):
        np.testing.assert_allclose(getattr(new, name), getattr(old, name), rtol=1e-14, atol=1e-14)
    args = (.16, np.array([-.2, .3]), np.array([-.18, .4]))
    for a, b in zip(new.plane(*args, moment_order=8), old.plane(*args, moment_order=8)):
        np.testing.assert_allclose(a, b, rtol=1e-12, atol=1e-12)

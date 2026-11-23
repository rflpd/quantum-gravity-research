import sys
from pathlib import Path
import numpy as np
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_continuum_plane_blas import BlasContinuumPlane
from holographic_bulk_moment_snapshot import write_snapshot, read_snapshot, CachedMomentPlane

CONFIG = dict(order=4, cutoff=32., radial_order=12, transition=24)


def test_snapshot_reuse_across_source_orders(tmp_path):
    original = BlasContinuumPlane(source=2, **CONFIG)
    target = BlasContinuumPlane(source=4, **CONFIG)
    path = tmp_path/'moments.npz'
    write_snapshot(path, original, .16, 8)
    cached = CachedMomentPlane(target, path, .16, 8)
    args = (.16, np.array([-.2, .3]), np.array([-.18, .4]))
    for a, b in zip(cached.plane(*args, moment_order=8), target.plane(*args, moment_order=8)):
        np.testing.assert_array_equal(a, b)
    assert all(not a.flags.writeable for a in cached.moments(.16, 8))


def test_snapshot_rejects_incompatible_reuse(tmp_path):
    calc = BlasContinuumPlane(source=2, **CONFIG)
    path = tmp_path/'moments.npz'
    write_snapshot(path, calc, .16, 8)
    for z, order in ((.17, 8), (.16, 10)):
        with pytest.raises(ValueError):
            read_snapshot(path, calc, z, order)
    changed = BlasContinuumPlane(source=2, **(CONFIG | dict(cutoff=48.)))
    with pytest.raises(ValueError):
        read_snapshot(path, changed, .16, 8)
    changed = BlasContinuumPlane(source=2, **(CONFIG | dict(radial_order=16)))
    with pytest.raises(ValueError):
        read_snapshot(path, changed, .16, 8)
    cached = CachedMomentPlane(calc, path, .16, 8)
    with pytest.raises(ValueError):
        cached.moments(.17, 8)
    with pytest.raises(FileExistsError):
        write_snapshot(path, calc, .16, 8)

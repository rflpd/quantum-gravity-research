import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
import holographic_bulk_moment_snapshot as snapshot_module
from holographic_bulk_continuum_plane_blas import BlasContinuumPlane
from holographic_bulk_moment_snapshot import write_snapshot, read_snapshot


def test_snapshot_rejects_changed_code_manifest(tmp_path, monkeypatch):
    calc = BlasContinuumPlane(source=2, order=4, cutoff=32., radial_order=12, transition=24)
    path = tmp_path/'moments.npz'
    write_snapshot(path, calc, .16, 8)
    monkeypatch.setattr(snapshot_module, 'DEPENDENCIES', ())
    with pytest.raises(ValueError, match='code mismatch'):
        read_snapshot(path, calc, .16, 8)

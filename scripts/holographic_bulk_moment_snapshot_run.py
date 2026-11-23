"""Production-setting moment reuse check without changing the running refinement."""
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from holographic_bulk_continuum_plane_blas import BlasContinuumPlane
from holographic_bulk_source_partition_build import build_partition
from holographic_bulk_moment_snapshot import write_snapshot, CachedMomentPlane


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/holographic-bulk-moment-snapshot-v1'
    out.mkdir(parents=True, exist_ok=False)
    config = dict(order=16, cutoff=384.)
    origin = BlasContinuumPlane(source=2, **config)
    path = out/'z0.08-order16-cutoff384.npz'
    started = time.monotonic()
    snapshot_hash = write_snapshot(path, origin, .08, 24)
    compute_write = time.monotonic()-started
    base, part = build_partition(64, 0, 16, **config)
    started = time.monotonic()
    cached = CachedMomentPlane(base, path, .08, 24)
    load_seconds = time.monotonic()-started
    args = (.08, np.array([-.3,.3]), np.array([-.18,0.,.4]))
    expected = base.plane(*args)
    actual = cached.plane(*args)
    errors = [float(np.max(abs(a-b))) for a,b in zip(actual,expected)]
    exact = all(np.array_equal(a,b) for a,b in zip(actual,expected))
    paths = ['scripts/holographic_bulk_moment_snapshot.py', 'scripts/holographic_bulk_moment_snapshot_run.py',
             'scripts/holographic_bulk_continuum_plane_blas.py', 'scripts/holographic_bulk_source_partition_build.py',
             'scripts/holographic_bulk_preparation_tail.py', 'scripts/holographic_bulk_regulated_quantum_ward.py',
             'scripts/holographic_bulk_collar_smear_transport.py', 'tests/test_holographic_bulk_moment_snapshot.py']
    report = dict(config=config,z=.08,moment_order=24,partition=part,max_absolute_errors=errors,
                  exact_arrays=exact,passed=exact,snapshot_sha256=snapshot_hash,snapshot_bytes=path.stat().st_size,
                  timing=dict(compute_and_write_seconds=compute_write,load_and_validate_seconds=load_seconds),
                  scope='Cached vs fresh production-setting moments and a small plane from one source64 partition. Timing is local under load; not whole-solver speed or physical accuracy.',
                  sha256={p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report,stream,indent=2,allow_nan=False)
    print(json.dumps(report),flush=True)
    if not exact:
        raise SystemExit('Snapshot equivalence failed; evidence retained.')


if __name__ == '__main__':
    main()

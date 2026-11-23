"""Substantial-weight source control for the frozen moment-snapshot benchmark."""
import hashlib
import json
from pathlib import Path
import numpy as np
from holographic_bulk_source_partition_build import build_partition
from holographic_bulk_moment_snapshot import CachedMomentPlane


def main():
    root = Path(__file__).resolve().parents[1]
    prior_path = root/'data/derived/holographic-bulk-moment-snapshot-v1/report.json'
    prior = json.loads(prior_path.read_text())
    snapshot = prior_path.parent/'z0.08-order16-cutoff384.npz'
    if hashlib.sha256(snapshot.read_bytes()).hexdigest() != prior['snapshot_sha256']:
        raise SystemExit('Snapshot integrity mismatch.')
    out = root/'data/derived/holographic-bulk-moment-snapshot-control-v1'
    out.mkdir(parents=True, exist_ok=False)
    base, part = build_partition(64,8,16,order=16,cutoff=384.)
    cached = CachedMomentPlane(base,snapshot,.08,24)
    args = (.08,np.array([-.3,.3]),np.array([-.18,0.,.4]))
    expected, actual = base.plane(*args), cached.plane(*args)
    errors = [float(np.max(abs(a-b))) for a,b in zip(actual,expected)]
    peaks = [float(np.max(abs(a))) for a in expected]
    exact = all(np.array_equal(a,b) for a,b in zip(actual,expected))
    gates = dict(exact=exact,nontrivial=part['source_weight']>1e-6 and peaks[0]>1e-12)
    paths = list(prior['sha256'])+[str(prior_path.relative_to(root)),str(snapshot.relative_to(root)),
             'scripts/holographic_bulk_moment_snapshot_control.py','tests/test_holographic_bulk_moment_snapshot_code.py']
    report = dict(partition=part,max_absolute_errors=errors,reference_peaks=peaks,gates=gates,
                  scope='Fresh vs cached source64 partition8, six points, production moment settings. Not the complete integrated source or physical convergence.',
                  sha256={p:hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths})
    with (out/'report.json').open('x') as stream:
        json.dump(report,stream,indent=2,allow_nan=False)
    print(json.dumps(report),flush=True)
    if not all(gates.values()):
        raise SystemExit('Nontrivial snapshot control failed; evidence retained.')


if __name__ == '__main__':
    main()

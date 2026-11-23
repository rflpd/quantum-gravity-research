# Completed cached coupled collar integral

## Result and scope

All 40 moment snapshots and 512 response jobs completed. The 32-worker
process exited zero; session14305 is terminal and PID1977230 is absent.
The finite-window radial, spatial and partition-mass gates all pass.

This integrates only 0<s<.4, x/y in [-2,2], at observations (.8,.3,.4)
and (1,0,0). It is not the full metric, a complete entropy contribution,
a uniform source/momentum error certificate, or a new physical prediction.
Collar spatial tails and the physical exterior integral remain missing.
Local conformal response must still be included exactly once when assembling
the metric. Historical failed coarse reports remain unchanged.

## Frozen numerical prescription

Source64, eight paired original-weight partitions; momentum order16,
ky cutoff384, kx cutoff48; inner radial order36, transition64, moment24.
Radial panels are (0,.02,.08,.2,.4). Cases are:

- baseline: spatial panel order5, radial order4 (128 jobs);
- radial: spatial panel order5, radial order6 (192 jobs);
- spatial: spatial panel order7, radial order6 (192 jobs).

The fine source/panel/momentum prerequisite reports and their historical
failures are embedded in the manifest. No failed prerequisite was bypassed.
The moment snapshots reproduce the original moment arrays; source
compression, interpolation and source-weight renormalization are not used.

| Comparison | maximum tensor relative change | maximum trace relative change |
|---|---:|---:|
| baseline to radial | 4.665777112157742e-5 | 1.237361585826072e-4 |
| radial to spatial | 2.8869386982254385e-5 | 1.6054412413357018e-5 |

The threshold for each is 1e-3. Reported partition-mass error is zero
against threshold1e-14. These are successive-refinement differences,
not rigorous bounds on all numerical errors. The source/momentum checks
inherited from two fixed depths do not prove uniform depth accuracy.

Finest partial extra-trace responses psi_extra/G are
-0.0003320915741416158 at (.8,.3,.4) and
-0.0002206270393738086 at (1,0,0).
The full partial tensors are retained in the report. Do not compare these
pointwise metric pieces directly with the frozen replica entropy targets.
The sum of partition absolute integrals is labelled an upper bound, not a
measurement of total-source cancellation.

## Provenance and replay

Report: `data/derived/holographic-bulk-cached-collar-integral-v1/report.json`

SHA256:
`53c93d1be3021260b8d67cd448008a611b7d7140300b11dc7c5a47e0d6380af3`

After process termination, all 58 input hashes and 593 artifact hashes
were checked. The artifacts comprise the manifest, 40 snapshots, 40 snapshot
receipts and 512 response checkpoints. Payload digests, manifest digest,
snapshot/depth provenance and full job identity/coverage were checked.
All totals, refinement changes, gates and mass error were reaggregated from
the 512 payloads and matched the report exactly in JSON representation.
This is aggregation replay, not an independent rerun of all numerical jobs.

An initial direct Python-object equality assertion failed on totals because
the implementation emits observation tuples and JSON reads them as lists.
All other fields already matched. JSON round-trip normalization alone made
all fields exactly equal. No tolerance, numerical value, checkpoint, report,
or frozen implementation was changed to resolve that representation issue.

The substantive replay can be repeated from the project root with one
numerical-library thread and the following Python body:

```python
import json
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0, 'scripts')
import holographic_bulk_cached_collar_integral as d

out = Path('data/derived/holographic-bulk-cached-collar-integral-v1')
report = json.loads((out/'report.json').read_text())
manifest = json.loads((out/'manifest.json').read_text())
d.validate_hashes(Path.cwd(), report['sha256'])
d.validate_hashes(out, report['checkpoint_sha256'])
assert d.digest(manifest) == report['input_digest']
records = [json.loads(p.read_text()) for p in sorted(out.glob('*-part*.json'))]
assert all(d.digest(r['payload']) == r['payload_sha256'] for r in records)
rows = [r['payload'] for r in records]
snapshots = {s['s']: s for s in report['snapshots']}
assert all(r['input_digest'] == report['input_digest']
           and r['snapshot_sha256'] == snapshots[r['job']['s']]['sha256']
           for r in rows)
replay = d.aggregate(rows, manifest['jobs'], float(2*np.sum(d.source_grid(64,128)[2])))
replay = json.loads(json.dumps(replay, allow_nan=False))
assert all(replay[k] == report[k] for k in replay)
```

## Next work

The accompanying exterior-tail work is recorded in
`holographic_bulk_exterior_tail_results_20261015.md`: three frozen interval
majorant reports, independent derivation reviews, a finite-ball integrator,
and 35 passing focused tests. Those bounds concern the ideal continuous
exterior source, not omitted collar tails or finite quadrature errors.

Next extend the collar spatial domain with controlled outer panels, check
source/momentum adequacy at the integrated response's important depths, and
compute the exterior finite-ball contribution with its own source and
quadrature refinements. Radius12 has an explicit exterior-tail majorant at
the two current observers; finite-ball accuracy is still unproved.
The full state, gauge, modular volume/surface, shape, matter-state,
counterterm and entropy requirements remain unchanged. Goal remains active.

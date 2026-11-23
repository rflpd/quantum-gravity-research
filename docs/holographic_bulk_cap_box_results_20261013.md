# Pointwise periodic-image refinement of the full cap metric

## Purpose and unchanged problem

The position-v2 pilot passed its aggregate criterion but retained1.23%
box sensitivity at the origin. This supplement enlarges the domain at
fixed dx=12/255, without fitting an extrapolation or changing the metric
equation, state source, wall position, smoothing or observation points.

The anchor is (N,halfwidth)=(341,6*341/255). New boxes are (425,10)
and (511,6*511/255). Each uses source16x32, radial order12, ell=.16,
w=.08, z=.2 and X=(0,0),(.375,.375). Independent boxes run in two
processes. The old report and all five of its declared input hashes are
checked before the anchor is used. No old output is overwritten.

Each consecutive difference is measured separately at each point,
using the tensor Frobenius norm (twice the squared xy component).
The predeclared criterion requires the last relative difference below
0.5% AND smaller than the preceding difference at both points.
This avoids hiding a weaker origin result behind the larger off-center
tensor. Wall and zero-trace tests remain at1e-10.

## What this cannot certify

Consecutive finite-box differences do not bound the remaining error to
infinite volume without a proven image expansion or independent open
boundary reconstruction. They also do not measure the remaining grid,
source or radial error, which are separate diagnostics from position-v2.
No power law is fitted and no constant Fourier mode is removed by hand.

In particular, scalar legs are propagated on the periodic box before
their bilinears are formed. Their product contains cross terms between
images; deleting one isolated zero-frequency metric contribution would
not generally remove the image error. A converged-looking sequence is
not permission to replace the finite-wall source prescription by the
physical gravitational inverse.

The prescribed metric still includes its growing radial contribution.
Whether the globally completed family has the boundary/state properties
needed for the selected modular-Witten surface term remains an additional
physical test. No entropy coefficient or discovery is claimed here.

## Results

The final box has halfwidth12.023529411764706 and511 points per axis.
Metric entries (xx,xy,yy) are approximately

```text
X=(0,0):       (0.02851304975, approximately0, 0.02911048142)
X=(.375,.375): (0.18916372006, 0.03940502705, 0.03356120702).
```

Pointwise relative changes are

```text
halfwidth8.0235->10:       origin0.4251%, second point0.07687%
halfwidth10->12.0235:      origin0.1925%, second point0.03478%.
```

All four frozen gates and two focused tests pass. Maximum wall residual
is7.587e-15; maximum zero-trace mismatch1.365e-16. These do not upgrade
the estimates into whole-plane error bars. In particular the previous
fixed-box grid uncertainty has not been removed by enlarging the box.

```text
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_cap_box.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_cap_box.py
```

Report: data/derived/holographic-bulk-cap-box-v1/report.json
SHA256 318854abfcca9199a0f5558beb73148b386d0c8158845159a02b539d8c8e62fc.
Seven inputs retained, including the unchanged position-v2 report.
Full replay matches, with all five anchor-input hashes checked again.
All production, replay and test jobs finished; no thresholds changed.

The independent physical eligibility audit is recorded in
[prepared-state matching](holographic_bulk_prepared_match_audit_20261013.md).
It redirects the next substantive test toward independently prepared
Cauchy data and boundary charges, rather than treating more box checks
as evidence of physical inverse selection.

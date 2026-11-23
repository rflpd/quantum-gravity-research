# Exterior source sequence: source24 remains unresolved

## Decision

The previous goal turn made concrete progress in matched evaluator controls
and direct-image discrepancy diagnosis. This turn also made concrete progress:
128 new ring jobs measure source16/24 on the identical saved coarse geometry,
with independent Fourier-order checks. Source16->24 fails the declared1e-3
relative gate. Do not combine these partial exterior amplitudes with the
collar result as an accepted full metric.

The full research objective remains ACTIVE, with no change to its physical
state, replica targets or completion requirements. This is an error-control
result, not new physics, novelty or full order-G entropy control.

## Run and reproducibility

Runner: `scripts/holographic_bulk_exterior_source_sequence.py`.
Frozen prospective protocol:
`docs/holographic_bulk_exterior_source_sequence_protocol_20261015.md`.
Test file: `tests/test_holographic_bulk_exterior_source_sequence.py`.
Output: `data/derived/holographic-bulk-exterior-source-sequence-v1/report.json`.
SHA256 `183c87cf8a4248f59e8d61a38429266b4cda806dcc01900fac29edbc9da0dd6d`.

Session62121 terminal exit1 after128/128 jobs; parentPID2037288. There were
32 processes, each numerical library restricted to one thread. Every ring
was computed at Fourier24 and32, cutoff128, radial36, transition64.
The old source8/12 Fourier32 totals are reused only after verifying the same
nodes, volumes, indices, observer and node count in both cases. New source
orders use original weights, not mass-renormalized or compressed weights.
Explicit Q36=.9991528223929708 is checked, along with independently computed
source-grid masses and unique complete node coverage.

80 input hashes and129 artifact hashes verified. All128 payload digests and
manifest identities checked. Reaggregation of every report aggregate exactly
matches after JSON normalization. The reused reference report and its payloads
were also verified. No frozen prior report/input was modified.

Replay (read-only, no new production run):

```python
import json
from holographic_bulk_exterior_fourier_response_replay import read_verified, REFERENCE
from holographic_bulk_exterior_source_sequence import aggregate
r, m, rows = read_verified('data/derived/holographic-bulk-exterior-source-sequence-v1/report.json')
reference, _, _ = read_verified(REFERENCE)
a = aggregate(sorted(rows, key=lambda x: x['job']['key']), m['jobs'], reference)
assert json.loads(json.dumps(a)) == {k: r[k] for k in a}
```

Run with `PYTHONPATH=scripts` and single-thread numerical-library settings.
Production output is exclusive and has no resume interface; do not rerun it
over the saved directory.

## Numerical findings

Each entry is the norm of the tensor difference divided by the norm of the
higher-source result. Spatial geometry remains the old distance3, radial4,
polar4, azimuth8 pilot. The failed original angular/domain checks remain failed.

| Source pair | Observer(.8,.3,.4) relative / absolute | Observer(1,0,0) relative / absolute |
| --- | --- | --- |
| 8->12 | .5682643445 / .00671174375 | .9283500807 / .00717568729 |
| 12->16 | .2559141199 / .00316577684 | .3156290958 / .00277145789 |
| 16->24 | .1734878924 / .00197982047 | .0564329358 / .00050729248 |

Source masses16=.06355750353517144 and24=.06356569290713887 differ by
about.0129%, while the observable changes by up to17.35%. Scalar mass
convergence alone does not validate the spatially dependent source integral.
No fitted normalization may be used to conceal this difference.

All Fourier24->32 gates pass:

- Maximum integrated relative difference2.5800992861e-10.
- Maximum ring-stress relative difference2.1518174938e-8.
- Maximum ring-square relative difference2.3170840302e-8.

These compare quadrature orders at a fixed cutoff and panel structure. They
do not prove that cutoff128, kx48 or the panel layout is uniformly sufficient,
and do not bound spatial integration or continuous-source quadrature error.

## Localization and next calculation

An additional read-only inspection paired source16 and24 rows by observer
and their original first spatial index, subtracting per-node order32 terms
before summing each ring. Largest ring-sum discrepancy norms:

| Observer | Depth | Ring norm | Sum of per-node norms |
| --- | ---: | ---: | ---: |
| (.8,.3,.4) | .5817511331 | .00115431461 | .00150648023 |
| (.8,.3,.4) | .4281423504 | .00075082880 | .00083418352 |
| (1,0,0) | .5855979103 | .00056026693 | .00161965582 |
| (1,0,0) | .4285782745 | .00049460138 | .00056271920 |

These are diagnostic locations, not a proof that all error is confined there.
Ring norms cannot be added as signed contributions; substantial cancellation
is visible in the second observer. No domain was discarded based on these
rankings. The full ring payloads preserve reproducibility of the inspection.

Next: compute higher source orders32/48, with64 if still required, on the same
full saved geometry to establish the source trend without changing the state.
Use the listed rings to inspect the source-coordinate distribution and
separate radial/angular center quadrature if refinement remains expensive.
Qualification should include matched independent-image checks near z=.4 and
Fourier cutoff/panel changes, not only order24/32. No claim that32/48/64 is
sufficient in advance. Once source error is controlled, use fixed disjoint
radial shells and finer polar/azimuth quadrature, including joint refinement.
An efficient implementation may cache source-independent multipliers, but
must not approximate or truncate the original covariance without a new audit.

The full completion acceptance protocol remains
`docs/holographic_bulk_completion_acceptance_20261015.md`: unresolved collar
tails/depth controls, exterior integration, physical metric and equations,
modular volume AND surface in the actual state, state mapping, independently
challenged matter feasibility, same-order shape/counterterms/entropy and an
unfitted replica comparison. The current two-point integral cannot replace
any of those requirements.

## Tests

Independent static review completed by Tesla the 2nd; agent closed. See
`docs/holographic_bulk_exterior_source_sequence_review_20261015.md`, SHA256
`492c0d8d893424663cd2d1bcc175a6aa77a50a1a0023ecd5402913b4ecc086b4`.
The reviewer independently checked receipts and exact reaggregation, and found
no blocking measure/normalization/coverage defect. Source convergence remains
a blocker for acceptance, not a reason to stop research. Rotated spatial
azimuth grids should supplement angular-order refinement to expose aliasing.
Pointwise stress/square and contracted changes should accompany integrated
source diagnostics. No extrapolation rate follows from decreasing differences.
This is agent review, not external specialist peer review.

The review notes that `read_verified` validates receipts but trusts reference
totals until separately reaggregated. The preceding matched-response replay
and this turn's source replay supply that check; future runs must retain it.
Software environment provenance was absent from frozen production manifests.
A separate post-run capture is now saved at
`data/derived/holographic-bulk-exterior-source-sequence-environment-20261015.json`,
SHA256 `721b8b05a2983e8e7e84dab0113c6ccf487a739215dbdab016fda9e6ad134108`.
It records Python3.12.3, NumPy1.26.4, SciPy1.11.4, platform/build metadata and
declared thread variables. The first capture attempt failed because optional
threadpoolctl is not installed; the successful capture records that limitation.
It is not a historical worker snapshot or proof of actual loaded thread counts
or cross-platform bitwise reproduction. Future runners should capture their
environment at startup. No new dependency was installed.

All owned sessions and reviewer are terminal/closed; parentPID2037288 absent.

Eight new tests pass, including duplicate/missing jobs, duplicate indices,
nonfinite terms, changed mass, consistently wrong Q36, and a source failure
with passing momentum agreement. Grouped run:29 focused tests pass in16.41s
(source8, matched response6, Fourier ring6, derivative/KG2, shell geometry7).
The full historical suite is not claimed green.

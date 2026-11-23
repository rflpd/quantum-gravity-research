# Independent restartable spatial runner review

Date: 2026-10-15. Read-only review of the runner, its tests, protocol, and the
imported validation/assembly/reference paths. Only this document was created.
No production, field evaluations, qualification reruns, or tests were run;
the parent's testing and launch work remain separate.

## Findings

### P1: Bind production and reference binaries to the accepted backend audit

Location: `scripts/holographic_bulk_exterior_spatial_run.py:242` and `:258`;
reference construction at `:108`.

`setup()` verifies the audit's source/report hashes and `passed` flag, then
accepts any requested library that satisfies `LocalBlas`'s LP64/single-thread
checks and appears in the current loaded inventory. It never compares that
inventory with the audit's `reported_library_postrun_sha256`, nor the selected
library with the qualification report's `binary_sha256`. Those binary maps
are separate from the `sha256` map that setup validates.

Consequently a different LP64 OpenBLAS, or replaced bytes at the qualified
path, can inherit the earlier qualification. Likewise `ExteriorFourierRing`
uses the current NumPy backend; its class name does not establish that this
is the protocol's ATLAS reference. A changed runtime can record a perfectly
consistent new inventory without establishing continuity with the accepted
baseline/reference backend. The new two-point spot checks are useful, but
do not reproduce the earlier qualification's coverage or identify ATLAS.

Before freezing/launching, explicitly bind the requested library and required
reference/dependency binaries to the accepted audit identities, verify those
identities in the actual loaded inventory, and retain the existing per-worker
checks. The audit correctly describes its own historical inventory as
post-run evidence; binding to it must not retroactively claim stronger
historical provenance. A deliberate backend change needs its own acceptance.
This is a launch blocker for claiming reuse of the accepted qualification,
not evidence that the intended library currently produces wrong numbers.

### P2: Baseline payload validation happens only after all production jobs

Location: `scripts/holographic_bulk_exterior_spatial_run.py:232`, `:294`,
and `:336`.

Startup validates preflight and acceptance report hashes, but does not read
and validate the baseline checkpoint inventories. The frozen preflight
report's `sha256` map contains no source48/source64 checkpoint payload paths.
The calls to `prerequisites()` and `read_verified(TARGET)` that actually check
those payloads occur only at complete coverage. For example, removing a
midpoint32 checkpoint while leaving its report intact does not prevent the
first batch or subsequent incomplete batches from starting; it fails only
when the runner reaches 2688 jobs. This wastes computation and makes
`--resume --max-new-jobs 0` an incomplete check of required inputs.

Validate the accepted baseline artifact chain before submitting work on
initial launch and resume. Retain the completion-time checks too. This is a
fail-late operational defect, not a route to accepting a bad final baseline:
the existing completion path will reject changed or missing payloads.

### P2: Checkpoint validation does not connect contracted terms to tensors

Location: `scripts/holographic_bulk_exterior_spatial_run.py:135`, `:152`,
and `:180`.

`verify_row()` checks tensor/square/terms dimensions and finiteness, and
replays the saved tensor/square reference comparisons. It never verifies
that `terms` equals the declared volume/kernel contraction of `tensor`.
A finite same-shape change to `results['32']['terms']` therefore passes
`verify_row()` with the reference checks unchanged, although every physical
aggregate gate consumes those terms. The producer at line 99 currently has
the expected formula; this finding concerns the validation contract rather
than a demonstrated error in that formula.

Replay the inexpensive contraction from saved tensors and frozen geometry
during row verification, at both orders. This requires no field evaluation.
The payload digest detects accidental byte corruption, and published progress
hashes protect older receipts; neither checks an internally inconsistent row
produced before those hashes are recorded. A changed already-published
checkpoint without matching its prior progress receipt is correctly rejected.

## Paths reviewed without a finding

- `atomic_json` fsyncs the complete temporary file, links exclusively to the
  destination, fsyncs the directory, and removes the temporary name. Existing
  evidence is not overwritten. A crash before publication leaves an ignored
  temporary file; a crash after publication leaves a complete checkpoint.
- The nonblocking `flock` encloses manifest selection, checkpoint verification,
  worker execution and publication. With forked workers the inherited lock
  can remain held after parent death until workers exit; this supports the
  protocol's instruction that a timeout does not authorize another launch.
  Do not unlink the lock file to bypass that condition.
- Explicit resume, manifest digest, exact job equality, frozen geometry
  regeneration, previous progress hashes, and unknown-checkpoint rejection
  are present. Orphan complete checkpoints from interrupted batches can be
  recovered without a progress receipt. Partial batches cannot emit the
  physical aggregate report.
- Workers record their own loaded binary inventory and compare before/after
  calculation; saved rows bind to the parent inventory and revalidate files.
  This establishes continuity within the new run, subject to the missing
  qualification binding above. The inventory helper hashes mapped file paths,
  not process memory, and is not an attestation against hostile file swaps.
- Scheduling selects one required reference chunk for each of the 12
  case/source/observer groups. Both Fourier orders retain finite exact-shape
  two-point reference arrays and exactly replayable comparison diagnostics.
  Source-array equality is enforced when producing those chunks.
- `assemble` rejects duplicate/missing jobs and requires each node index
  exactly once. The runner checks each checkpoint against the frozen job
  before assembly. No double counting was found on that path.
- The aligned64 baseline is formed with one-half aligned32 plus one-half
  midpoint32. `combine` scales volumes and already-contracted terms once,
  leaves fields unscaled, and checks unique angular phases. `match_baseline`
  checks a bijective geometry match and equal volumes. The baseline is used
  for comparisons, not added to the refined quadrature totals.
- Spatial comparisons cover baseline to each refinement and both single
  refinements to joint6. Mixed differences use the source64-minus-source48
  change between rules, normalized by the higher rule's source64 total.
  Interaction is joint-minus-radial-minus-polar-plus-baseline. Both source
  orders and observers are included. No cross-rule pointwise comparison is
  imposed. Source/momentum cancellation diagnostics sum nodewise norms before
  division by the fine integrated norm. Gates reject absent/nonfinite ratios
  and use strict `< 1e-3`; failures are retained in the report.

## Test review and limits

The parent added aggregate tests during this review. The reviewed version
includes mixed/interaction denominator checks and cancellation failures,
alongside immutable publication, checkpoint identity, array/normalization
rejection, reference replay and scheduling tests. Aggregate tests mock
assembly and geometry, so they do not exercise real coverage validation.
The supplied runner tests do not exercise process lock contention, interrupted
batch resume, qualification-to-runtime binary binding, baseline startup
validation, or tensor-to-terms consistency. These are coverage observations;
no tests were added or duplicated by this review.

This is static control-flow and artifact-schema review, not a production
readiness test result or a numerical convergence certificate. No incorrect
aggregation formula was identified. Resolve the qualification binding before
claiming the first batch uses the accepted backend; the two P2 checks should
also be addressed before freezing a long-lived restartable run.

Reviewed file SHA-256 values (tests include the parent's aggregate additions):

```text
329b7e981a38cfea977df6f99be4b0281a48001e8e9bb78669594035b2d163e3  scripts/holographic_bulk_exterior_spatial_run.py
03143e13d7af95a6870a38277cc309b67f0bc0fcf4bebaeef0a1d5d12f4004cf  tests/test_holographic_bulk_exterior_spatial_run.py
d470b80c050641bfd12882e225ebf8929f877e99ab2c33e70eb3688407b63cc6  docs/holographic_bulk_exterior_spatial_run_protocol_20261015.md
```

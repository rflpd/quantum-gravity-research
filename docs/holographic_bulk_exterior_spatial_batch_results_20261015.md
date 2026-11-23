# Restartable crossed spatial calculation

## Latest: 384 Checkpoints Verified

The next guarded 128-job batch completed, bringing the inventory to
384/2688 jobs (768 field evaluations);2304 jobs remain. Session12172 and
parent2088386 are terminal. All384 contractions exactly replay and all
checkpoint hashes verify. The earlier256 hashes are unchanged. All12
reference chunks remain accepted. No full spatial convergence gate yet.

Progress384 SHA256:
`e53a796fe8da73a4d1a86d8982c25f7c84fd816e24f8bf0229342d1a5b768119`.
Receipt pair: `guard-1792066454781458338-before.json` and
`guard-1792066454781458338-after.json` in the production directory.

The separate exact-arithmetic factor-truncation bound now covers finite jets
and original weighted stress at32 sampled cases. See
`holographic_bulk_factor_jet_results_20261015.md` for scope and audit receipts.
No factorized backend has been adopted; rounded evaluation, Green-response
and timing gates still remain. Continue the unchanged dense study via guard.

Combined focused suite:79 tests passed in46.00s, optional BLAS enabled,
no skips; `data/derived/holographic-bulk-factor-jet-tests-v1/results.xml`.

## Latest: 256 Checkpoints Verified

The next 128-job guarded batch completed, bringing the inventory to
256/2688 jobs (512 field evaluations); 2432 jobs remain. Session79552 and
parent2080653 are terminal. All256 tensor contractions exactly replay,
all checkpoint hashes verify, and the earlier128 hashes are unchanged.
All12 required reference chunks remain accepted. This is partial spatial
coverage, not a full integral or passed spatial convergence gate.

Progress256 SHA256:
`fca4a54ae616b0df48906e651c0e783574c306089fb5331a7a8f5dca9afcffc7`.
The new receipt pair is `guard-1792065396048351512-before.json` and
`guard-1792065396048351512-after.json` in the production directory.

Six new end-to-end aggregation tests use the actual full crossed geometry
and manufactured volume-weighted identity terms. They check independently
integrated volume totals, complete case counts, missing/duplicate evidence,
measure/normalization rejection and an intentionally failed momentum gate.
Their manufactured arrays are not physical fields. No frozen production
code, reference backend or manifest was changed.

The combined focused suite, including the new full-geometry and matrix-bound
tests, passed 70 tests in45.59s; optional BLAS enabled, no skips. JUnit output:
`data/derived/holographic-bulk-spatial-factor-tests-v1/results.xml`.

A separate finite spectral-factor experiment and its error enclosures are
documented in `holographic_bulk_spectral_factor_results_20261015.md`.
It has not been adopted in production. Continue the guarded dense calculation
while any optional acceleration is separately qualified through field and
response error bounds, physical comparisons and whole-ring timing.

## Latest completed batch

128/2688 jobs are now complete (256 field evaluations);2560 jobs remain.
Guarded96-new-job session71881 completed exit0. All128 checkpoint hashes and
tensor-to-response contractions verify; the first32 hashes are unchanged.
The full reference12-chunk set remains accepted, maxrelative3.971903e-16.
No full spatial aggregate exists and no spatial convergence gate is claimed.

Progress128 SHA256:
`3ceb92793309f3745b144644c141725990bf97059cd88dca4108c6875120e15f`.
The second guard receipt pair is
`guard-1792064922020828943-before.json` and
`guard-1792064922020828943-after.json` in the production directory.
Both batches and verify-only sessions are terminal; review agent closed.

As a partial-grid diagnostic only, the largest norm-relative Fourier24/32
chunk differences over these128 checkpoints are tensor7.31274e-11,
square4.56436e-11, and contracted terms9.10699e-11. These are arrays on
individual16-point chunks, not complete spatial integrals or source/tail
error bounds. The remaining rings must still be computed and checked.

Continue with the guarded resume command below, preserving the entire frozen
2688-job study. Baseline/input replay and guard receipts are required on every
batch. Only after complete coverage evaluate all physical aggregate gates.

## First batch verified

The full2688-job manifest remains the study target; batches do not redefine
completion. First32 jobs completed, session4501 exit0, parent2074626 terminal.
All12 case/source/observer reference chunks completed, at both Fourier orders
and two planar points each. The largest reference norm-relative difference
is3.9719025037152554e-16. This is backend agreement, not source/momentum or
spatial convergence. No full spatial aggregate exists yet.

Manifest SHA256:
`e87baf0e8d9110bfdeed39b7b52541683746ecc0c1c6bd6ad84000e5528c140b`.
Input digest:
`2a4e4e75fab7076b6bc18b9411fab49575a1eac82a44add529d8601a496ce86d`.
First progress receipt SHA256:
`35391699fb5d93b54a7ee99a8be0d8f47313ed708bcdc28263b8ea9aecaab52f`.
Output: `data/derived/holographic-bulk-exterior-spatial-run-v1/`.
The manifest has125 input hashes,109 loaded-file hashes and32 workers.
Actual first-batch workers were observed with one thread each at97-99% CPU.
Initial available memory was55GiB and disk176GiB.

An intentional concurrent verify-only launch was rejected by the OS lock
(session73591 exit1, BlockingIOError). It did not compute or alter checkpoints.
The later legitimate verify-only resume completed exit0 (session54584),
verified all32 saved checkpoints and did not recompute their fields.

## Independent review and supplemental guard

Review: `docs/holographic_bulk_exterior_spatial_run_review_20261015.md`.
The reviewer identified a P1 missing qualification-to-runtime binary binding,
and P2 late baseline validation and missing tensor-to-terms replay. No
aggregation formula or double-counting defect was found on the validated path.
The review is an agent review, not external specialist or peer review.

The first batch had already frozen its inputs. Those files are unchanged.
Actual manifest inspection verifies that the selected OpenBLAS bytes and all
six numerical runtime identities in the earlier audit match. Thus the generic
launch-validation gap is not evidence of a different backend in this batch.
The earlier audit's historical library inventory remains explicitly POST-RUN.

New entry point `scripts/holographic_bulk_exterior_spatial_guard.py`:

- Binds actual current and frozen production libraries to the qualification
  and the audit's recorded ATLAS/reference/runtime identities.
- Validates and exactly replays the accepted baseline chain before submitting
  work, including midpoint payloads, aggregate and aligned64 geometry.
- Replays each saved tensor-to-response contraction exactly at both orders.
- Publishes separate immutable before/after receipts linking the guard code,
  tests, review, original manifest and checkpoint inventory.

The first guarded verify-only run passed all checks. Its receipts are
`guard-1792064863653312682-before.json` and
`guard-1792064863653312682-after.json` in the production directory.
Future launches must use the guard, not invoke the frozen runner directly.
The guard supplements validation; it does not change field algebra or the
original experiment's input token. Per-worker before/after loaded-file checks
remain part of every checkpoint. These are file-identity checks, not hostile
process-memory attestation.

## Resume command

```bash
env LD_LIBRARY_PATH=/home/rfl/titan/math-kit/env/lib/python3.12/site-packages/scs.libs \
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 \
python3 scripts/holographic_bulk_exterior_spatial_guard.py \
--library /home/rfl/titan/math-kit/env/lib/python3.12/site-packages/scs.libs/libopenblas-r0-11edc3fa.3.15.so \
--resume --max-new-jobs 96
```

Use max-new-jobs0 for verification without field evaluation. Never launch
another process because a tool observation timed out; inspect/poll the existing
handle and respect the OS lock. Do not remove lock files to bypass live workers.

## Tests and full-goal boundary

51 focused tests passed in25.43s with explicit optional backend enabled.
The suite includes atomic immutable publication, checkpoint corruption and
state rejection, mixed/interaction denominators, cancellation diagnostics,
binary-binding rejection and exact-contraction corruption detection, plus
the prior Fourier/geometry/angular controls. Not the full historical suite.

Only complete2688-job coverage permits the planned physical aggregate.
Then assess source/momentum, radial/polar/joint and mixed controls; preserve
failures and recheck angular sensitivity as needed. Fixed-shell domain and
evaluator closure, collar completion, state mapping, metric/gauge checks,
actual-state modular volume AND surface, matter feasibility, shape,
counterterms and unfitted full entropy comparison all remain. No discovery,
full entropy coefficient or unification is established by these batches.

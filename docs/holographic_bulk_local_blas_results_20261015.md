# Local BLAS qualification

## Outcome

The explicitly loaded LP64 OpenBLAS path agrees with16 saved physical
checkpoint evaluations, with maximum norm-relative difference
3.4919138872486897e-16 across stress, scalar-square and contracted response.
The selected rows are minimum/maximum sampled depth chunks for source48/64,
both observers and Fourier24/32. They do not cover every planar point or depth.

Qualification report SHA256:
`bba5abcd58b147c9fc9c66edbd6d616d80383b147dc8bb17a7aedb59d1e2caf2`.
Report: `data/derived/holographic-bulk-local-blas-qualification-v1/report.json`.
All16 field artifacts and original frozen input hashes are verified.
Session69852 finished exit0; parent2068103 is no longer needed.

At one full16-point source64/order32 ring, three alternating timing pairs were:

| Repeat | Reference seconds | Local seconds |
| --- | ---: | ---: |
| 0 | 38.66549 | 17.54251 |
| 1 | 38.71734 | 17.59293 |
| 2 | 38.55475 | 17.58050 |

The median ratio is about2.20. These are single-process field evaluations,
not a32-worker or whole-solver speed guarantee. Constructors, checkpoints and
future crossed-grid work are outside the timed field calls.

## Isolation and provenance limits

The frozen reference uses the system ATLAS path. The optional subclass copies
the frozen jet algebra and replaces only three matrix products per leg batch.
Source/momentum arrays and radial normalization matched exactly against fresh
reference instances. No frozen evaluator, system alternative, global loader
configuration, or other project's files were changed.

Explicit library:
`/home/rfl/titan/math-kit/env/lib/python3.12/site-packages/scs.libs/libopenblas-r0-11edc3fa.3.15.so`.
Configuration: `OpenBLAS 0.3.15 DYNAMIC_ARCH NO_AFFINITY Haswell SINGLE_THREADED`.
The library is borrowed read-only, not bundled with this project. This is an
environment dependency, not a portable installation. Per-command
`LD_LIBRARY_PATH` points at its directory to resolve its Fortran dependencies.
`RTLD_LOCAL` is not a separate linker namespace or a proof of symbol isolation.

An independent agent review found no LP64 signature defect, but identified
shape-broadcasting and incomplete loaded-dependency provenance in qualification.
The frozen qualification has NOT been retroactively edited. Separate audit
`holographic_bulk_local_blas_audit.py` verifies exact nonempty physical shapes,
finite actual/reference arrays, job identity and exact selected endpoint
coverage. All16 evaluations pass. Audit SHA256:
`0583ee0b57658751a9984113d070ca5db138d175f492590979d3663abbdf6cc5`.

The supplemental loaded-library hash inventory is explicitly POST-RUN. It
does not prove every dependency's identity during the completed experiment.
Before future production, call `loaded_binary_hashes()` after library loading
and relevant imports, validate before/after worker work, and retain hashes in
the manifest/receipts. Keep explicit single-thread settings and reference
spot checks on the new geometry. Do not describe the historical run as having
complete pre-execution binary provenance.

The first launch failed before output creation because BLIS_NUM_THREADS was
unset. Relaunch included all six required numerical thread variables=1.
This was a configuration failure, not a resumed or duplicated calculation.

## Tests and next action

36 focused tests passed in24.16s, with the explicit backend environment set
and no optional backend skips. Coverage includes backend products/jets,
strict audit rejection cases, spatial preflight, frozen Fourier image and
derivative comparisons, midpoint32 and its acceptance audit. This is not the
full historical project suite. The review agent is closed.

The crossed spatial preflight has frozen2688 jobs but has not evaluated their
fields. Prepare a restartable, explicit-backend32-worker runner with per-worker
binary provenance and strict payload identity, then compute all source and
momentum crosses and compare radial6/polar4, radial4/polar6, joint6 against
the accepted aligned64 baseline. Preserve failures and verify cancellation.
Do not normalize away deviations, change the state, fit replica coefficients,
or replace actual-state metric/entropy obligations with these backend checks.

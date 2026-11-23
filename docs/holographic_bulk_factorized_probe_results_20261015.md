# Factorized exterior probe: results and limits

## Subsequent independent review and semantic audit

The bounded v2 review is now complete; see
docs/holographic_bulk_factorized_probe_v2_review_20261015.md.
No blocker was found for the recorded narrow claims. It independently
replayed17 comparisons/28 certificates and checked actual metadata. One P3
gap remains in the FROZEN replay: declared rank, factor dimensions, dense
mode and source/radial metadata are not fully enforced there. The actual
records pass those checks. The reviewer also verified actual chronology and
global provenance entries, which the original replay does not fully enforce.
Its first test attempt lacked LD_LIBRARY_PATH and had5 library-load failures;
the corrected environment passed13 tests. This is retained in the review.
The reviewer is closed. This review does not authorize production adoption.

NEW separate scripts/holographic_bulk_factorized_semantics.py enforces
rank64, expected Fourier matrix/factor dimensions, finite binary64 operands,
dense/factorized mode consistency, source mass/radial normalization against
validated references, exact timing chronology, and input/report/manifest/
sealed-progress provenance links. All17 actual rows pass, session27667exit0.
Frozen experiment and replay files are unchanged. The supplemental report:
data/derived/holographic-bulk-factorized-semantics-v1/report.json
SHA256:0a26ffe73d9bfc70fcd6a50a3861d160bcbed37a3395f8d502b927cc0a211400.
It records its code/test/review hashes. Nine new tests include deliberately
wrong state/rank/order/shape/mode and missing/nonfinite operands. The combined
four-file focused suite passes22tests in1.39s, backend enabled/no skips.
These negative tests target row semantics, not all global provenance branches.
This supplement does not regenerate fields or prove their rounded accuracy.

Dense guarded production subsequently reached544/2688, session26444exit0.
All544 contractions replay exactly,12 reference chunks pass(maxrelative
3.9719025037152554e-16), all512 prior sealed hashes unchanged.2144jobs remain.
Progress544 SHA:f948c3315b7c96e702586eb38623aa1c50d1ccb89f024a85a62f9a05e676baf9.
Guard pair:1792069153661145574.32single-thread workers observed CPU-active.
All owned numerical sessions terminal. The repeated baseline/post-run audits
have substantial serial overhead; next use a larger guarded batch(128 or
more), without weakening the checks or changing the2688-job study.
The historical512-job summary and pre-review statements below describe the
earlier checkpoint, not current status. Full goal remains active unchanged.

## Verified production checkpoint

The guarded dense batch (session75104) ended with exit0 at512/2688jobs.
All512 saved tensor contractions replay exactly;12 required reference chunks
pass with maximum relative difference3.9719025037152554e-16. The sealed384
checkpoint hashes are unchanged in the512 inventory. No full spatial
convergence report exists yet;2176jobs remain.

- Progress512 SHA256:5f07d83c4faaac190886df95dead920342736fa9af8a12ce4b29f9a234975a2b.
- Guard receipt pair:guard-1792067689503645402-before/after.json.
- Output:data/derived/holographic-bulk-exterior-spatial-run-v1.

The guard's after receipt has runner_exit:null for the normal return path;
the terminal tool result separately establishes exit0. Do not interpret null
as a failed run or as standalone proof of process exit.

## Experimental acceleration

FactorizedExterior keeps the original source legs, weights, radial
normalization and inherited stress construction. Rank64 factors approximate
only the finite P/Pz multiplier matrices. It does not compress the state.
Production still uses LocalBlasExterior; no migration has been approved.

The v2 probe (session86684) completed exit0. Its eight qualification cases
cover sources48/64, Fourier orders24/32 and observer indices0/1, using the
first joint6 chunk for each. Each chunk has16 points, not a complete64-point
ring. These chunks cover only two exterior depths near0.411, not all depths.
All eight cases and all nine timed evaluations pass the fixed physical
comparison tolerance rtol2e-12/atol2e-14. Each timed output, comparison,
matrix and factor is retained; before/after loaded-file identities match.

Three rotating serial timing triples atsource64/order32/observer1 give:

| Mode | Median field seconds |
| --- | ---: |
| Existing dense | 18.2053574220 |
| Factorized, cold multiplier cache | 11.4093463080 |
| Factorized, warm multiplier cache | 10.8730800560 |

This is about1.60x cold/1.67x warm on this sample. Cold includes P/Pz and
SVD construction, not a cold CPU cache. Constructors, saved evidence I/O
and residual certification are excluded from field times. This does not
establish robust full-ring, full-solver or32-worker throughput.

Probe report:data/derived/holographic-bulk-factorized-probe-v2/report.json.
SHA256:4784b246f7d9c1ea7c21aff490607c436218e3114e4b05dd62dcc1480c084896.

## Separate replay and tests

scripts/holographic_bulk_factorized_probe_replay.py verifies input and
artifact hashes, endpoint binary hashes, exact scheduled coverage, job
identity, sealed reference payloads,17 raw-array field comparisons and28
saved-operand finite matrix certificates. Replay session46814 ended exit0.
Maximum reference-relative field array norm difference:1.753469231353546e-14.
Maximum relative finite matrix residual upper bound:1.5636949775944914e-14.
These are different quantities and must not be conflated.

Replay report:data/derived/holographic-bulk-factorized-probe-replay-v1/report.json.
The replay reuses the existing comparison and certificate implementations;
it is not an independently implemented field solver or proof checker.
13 focused tests pass in1.44s with the explicit backend enabled, no skips:
test_holographic_bulk_factorized_exterior.py,
test_holographic_bulk_factorized_probe_v2.py,
test_holographic_bulk_factorized_probe_replay.py. Not the historical full suite.

## Retained failures and review

The original v1 probe was intentionally interrupted while waiting for the
shared production lock, before field evaluation or output directory creation.
Its source, protocol and static review are retained. It was not a numerical
failure. Review found missing timed/failed arrays, missing certificate
operands and incomplete endpoint reference checks; v2 addresses these.
No independent reviewer has reviewed the completed v2 experiment yet.

The first supplemental replay attempt (session81804, exit1) failed with
KeyError:'results': its new reader treated a checkpoint envelope as a raw
payload. No audit report was created and no experiment artifacts changed.
The auditor was corrected to use read_checkpoint, including payload digest
and state validation, before its successful full replay. The failing auditor
SHA was f8b40d2dced918e6b7606dc8b806d70626f90758ffe01bb575dd614b2d48b6d1;
the successful auditor SHA is recorded in its report. Coverage unit tests
alone did not catch the envelope-reader error; the real-artifact replay did.

## Next scientific work

Resume dense spatial production only through the mandatory guard, preserving
the2688-job protocol. Do not adopt factors based on these few sampled fields.
Factor adoption still needs rounded reassociation/jet/stress control,
Green-response error propagation, broader depth/geometry coverage and
reviewed versioned production migration. Preserve earlier exact-algebra
factor bounds as distinct from floating field error bounds.

The full goal remains active: domain/evaluator/source closure, physical
trace and tensor metric with gauge/PDE checks, actual-state modular volume
AND surface, state mapping, challenged matter feasibility, shape,
counterterms and gravitational entropy, then complete unfitted replica
comparison. This probe does not establish full entropy, novelty, empirical
evidence, modified gravity or unification. All owned sessions are terminal.

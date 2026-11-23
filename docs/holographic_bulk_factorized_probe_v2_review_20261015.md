# Independent bounded review of completed factorized probe v2

Date: 2026-10-15. Disposition: no blocker found for the recorded narrow experimental claims. The saved comparisons, matrix certificates, timing medians and sample speed ratios reproduce. This is not approval for production substitution or a review of the full physics program.

## Findings, ordered by severity

### P3: replay does not validate all declared evaluator metadata

`scripts/holographic_bulk_factorized_probe_replay.py:48` checks that result metadata agrees with the report, but does not check the probe row's `source_mass` or `radial_normalization` against the validated reference. `read_checkpoint` validates those quantities in the reference, not in the probe row. Lines 67-78 validate residuals for whatever compatible operands are supplied without requiring the declared rank to be 64, the inner factor dimensions to equal that rank, or matrix dimensions to match the row's Fourier order. The truthy-factor branch also permits a dense-labelled row to carry factors and certificates. Separately, `scripts/holographic_bulk_factorized_probe_v2.py:69` records a literal rank 64 instead of `calc.rank`.

These are semantic validation gaps for future reports or future reuse of `measure`, not detected errors in this frozen experiment. The experiment constructs only default-rank evaluators (v2 lines 130-132). I separately checked every saved row's mass and normalization against its reference, all 14 factor archives' rank-64 dimensions, and all three dense rows' absence of factor evidence. All pass. Order 24 operands are 336 by 432; order 32 operands are 448 by 576. A changed JSON field in the current sealed artifacts would still fail the existing hash or row-equality checks; the gap concerns accepting an internally consistent but semantically wrong record.

For a future version, validate rank, mode, state metadata and expected operand dimensions explicitly, and record the actual evaluator rank. Do not modify this frozen record to implement that improvement. This finding does not block the recorded comparison, timing or finite-matrix certificate claims.

## Verified narrow claims

- The eight qualification rows cover sources 48/64, orders 24/32 and observers 0/1. Each job contains 16 nodes in chunk 00 of ring 00. The depths are 0.4106592704278897 and 0.4118318635445444. These are four geometries at two orders, not eight independent geometries or complete rings.
- All 17 saved tensor/square/contracted-term comparisons replay exactly, including the nine timed outputs. The gate is elementwise `rtol=2e-12`, `atol=2e-14`, with exact shapes and finite values enforced by `strict_difference`. Additional direct NumPy elementwise checks of the saved tensor/square arrays pass.
- The replay maximum reference-relative array norm difference is 1.753469231353546e-14. This maximum includes contracted terms as well as tensor and square; the maximum over tensor/square alone is 1.2681866109195759e-14. These norm summaries are distinct from the elementwise acceptance gate.
- All 28 certificates recompute exactly from the saved binary64 operands. The maximum relative Frobenius upper bound is 1.5636949775944914e-14, below the separate 1e-12 gate. It encloses the residual between a stored multiplier and the exact product of stored factors, under the implementation's IEEE arithmetic assumptions. It does not enclose the rounded field evaluator's error.
- The report seals 137 input paths, 85 experiment artifacts and four consumed reference checkpoints. The directory contains exactly those 85 artifacts plus `report.json`. The saved inputs agree with the report and manifest, and the four reference hashes agree with sealed progress 0384. Before/after binary inventories match and their recorded files validate.

The probe report hash is `4784b246f7d9c1ea7c21aff490607c436218e3114e4b05dd62dcc1480c084896`. The successful auditor hash is `c39baabcd8fb7c11fff339be66a325c7730c0f140276907cfbf751baa81328f6`. Both match the saved replay report and current files.

## Timing assessment

| Mode | Saved field seconds, chronological within mode | Median seconds | Dense median / mode median |
| --- | --- | ---: | ---: |
| Dense | 18.1719862180, 18.2427789670, 18.2053574220 | 18.2053574220 | 1 |
| Factorized cold | 11.2638380490, 11.5238413560, 11.4093463080 | 11.4093463080 | 1.59565 |
| Factorized warm | 10.7958853980, 10.8730800560, 10.8894430380 | 10.8730800560 | 1.67435 |

The stated approximately 1.60x cold / 1.67x warm ratios are correct ratios of the sample medians. The actual saved row order is dense/cold/warm, cold/warm/dense, warm/dense/cold, as specified by v2 lines 147-155. All triples use source64/order32/observer1's same 16-node chunk.

The timer surrounds only `stress_points` (v2 lines 49-51). Cold explicitly invalidates the multiplier cache and includes both multiplier construction and SVDs; warm primes outside the timer. Constructors, comparison/contraction of the returned tensor, certificate computation and evidence I/O are excluded. Certificate computation and artifact writes still intervene between measurements and may affect subsequent cache/thermal state. Three rotating samples do not establish a robust speedup distribution or concurrent throughput. The results document already limits the claim appropriately. Replay recomputes the medians of recorded durations; it cannot remeasure historical wall time.

## Evidence retention and replay limits

V2 addresses the original review's three evidence defects. Raw outputs are saved before comparison; factor operands are saved before certification; every successful timed evaluation has start/raw/comparison/result artifacts; the four consumed reference files are rehashed at completion. The certificate gate now affects successful completion. Malformed/nonfinite returned arrays survive in NPZ, while the exception receipt records the current phase. An exception before field return has no returned arrays to retain. The normal exception path is not a guarantee of retention through process kill, power failure or failed storage, and no such guarantee is needed for this completed record.

Replay verifies exact scheduled membership and multiplicity using counters (replay lines 15-21), not chronological rotation. I separately checked the actual row sequence above. Replay also hashes the supplied input/artifact maps without enforcing a complete required-key schema for global provenance: it reads the two endpoint inventories without explicitly requiring their names in the map, and does not cross-check `inputs.json` or selected reference hashes against progress 0384. The current report contains these entries and the additional checks pass. These are future validator-hardening opportunities, not missing evidence in this record.

The replay reuses `compare`, `read_checkpoint` and `finite_certificate`. It is an integrity and arithmetic replay, not an independent solver or independently implemented interval proof. It does not independently regenerate P/Pz from the declared configuration or prove that the saved factors produced the saved fields. That association is supported by the inspected producer: it saves `cached_matrices` and `cached_factors` immediately after field return, and the inherited field path uses those factors. The saved hashes establish consistency against the recorded report, not external attestation of execution. Disk-file endpoint identities do not establish immutable imported Python objects or rule out transient runtime changes. These limitations agree with the original review and the results document's stated scope.

## Already acknowledged production adoption gaps

The finite-matrix residual gate supplies no rounded reassociation, jet, quadratic-stress, phase/reduction, or Green-response error bound. Selected local comparisons supply no global cancellation control, continuum/quadrature closure, full-depth coverage or integrated metric certificate. P and Pz are truncated separately; no interpolated derivative identity follows. These remain adoption requirements, not defects that invalidate this sample.

The depth-only cache assumes fixed constructor-derived state and rank; mutable evaluator attributes can violate that assumption. The actual experiment does not mutate them. Full dense multipliers are retained and full reduced SVDs are performed, so no general memory or setup saving follows. Broader geometry/depth evidence, realistic solver and worker-throughput measurements, and explicit reviewed versioned migration remain necessary before production substitution. None was attempted or authorized by this review.

## Exact review scope and checks performed

Read the three requested scripts, their three corresponding test files, the original static review, the v2 protocol, the results document, and both complete saved reports. Inspected relevant portions of the original probe/comparison implementation, local BLAS adapter, inherited Fourier evaluator, checkpoint reader/validator, hash/thread helpers, binary binding and finite spectral certificate implementation. This was a bounded review of the completed experiment, not a dependency-wide or physics audit.

Executed the following checks serially within each single-thread numerical process:

1. Focused pytest invocation for `test_holographic_bulk_factorized_exterior.py`, `test_holographic_bulk_factorized_probe_v2.py` and `test_holographic_bulk_factorized_probe_replay.py`, using `/usr/bin/python`, `-B`, `PYTHONDONTWRITEBYTECODE=1`, and `-p no:cacheprovider`. All six supplied numerical thread variables (`OPENBLAS_NUM_THREADS`, `OMP_NUM_THREADS`, `MKL_NUM_THREADS`, `NUMEXPR_NUM_THREADS`, `VECLIB_MAXIMUM_THREADS`, `BLIS_NUM_THREADS`) were set to 1. `HOLOGRAPHIC_LOCAL_BLAS` named the manifest's explicit library, `/home/rfl/titan/math-kit/env/lib/python3.12/site-packages/scs.libs/libopenblas-r0-11edc3fa.3.15.so`. The first invocation omitted its dependency directory from `LD_LIBRARY_PATH`: five adapter tests failed at library loading with missing `libgfortran-8f1e9814.so.5.0.0`; eight tests passed in 1.02s. With `LD_LIBRARY_PATH` set to that `scs.libs` directory, all 13 passed, no skips, in 1.34s. This was a review-environment correction, not a source fix.
2. Called `replay(directory)` directly in a read-only Python process, with numerical threads set to 1 and bytecode disabled. Did not invoke its report-writing CLI. All 17 comparisons and 28 certificate recomputations passed in 22.50s, and the returned dictionary equalled the saved replay report after excluding its two provenance hash fields. Independently checked those two hashes against current files.
3. Used an ephemeral read-only structured-data check to compare artifact inventory, inputs/report/manifest/progress bindings, each row's normalization and source mass, factor rank dimensions, dense-mode evidence absence, raw tensor/square shapes and elementwise tolerances, actual rotation sequence, sample medians and ratios. All passed. This did not reconstruct multipliers or run production-sized fields.

The focused tests exercise only small source2/order8 fields plus synthetic failure retention and schedule checks. Their replay tests cover schedule membership, not end-to-end artifact corruption or certificate/mode/state mismatch cases. The real-artifact replay supplies positive integration evidence; it is not negative-case coverage of all validator branches. No mutation-based replay tests were performed.

No production/probe launch, production lock acquisition, process signaling, monitoring or inventory of the active dense batch, full-suite run, costly field evaluation, or production migration was performed. Historical session exit codes and the results document's 512-job production summary were read as context, not independently re-established. Current production progress is outside this review. No parallel research agents were needed. The workspace is not a Git worktree, so Git status could not supply a change inventory.

Only this requested review document was created in the workspace. Frozen code, tests and reports were not edited; pytest's temporary failure-retention fixtures were outside the workspace and bytecode/cache writes were disabled.

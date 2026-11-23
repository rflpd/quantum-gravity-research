# Paired Native Benchmark

## Initial Status

The preceding full matrix assembly, structural verification and target mismatch
audit were substantive progress. This batch begins with the required full
numerical assembly replay, using the original unmodified assembly script:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_paired_design.py --verify
```

This recomputed every raw/corrected column and then reconstructed and compared
all final arrays and the report. It exited0: all1543 column pairs, final arrays
and report match exactly. A receipt was recorded only after terminal success
in `data/derived/sgb-native-paired-design-v1/replay.json`, including the command,
exit code, matrix hash and assembly-script hash. This is same-code replay,
not independent physical validation. All four QR solves, coefficient recovery,
and inspected-point diagnostics have now completed, with the audit/recovery/
diagnostic replays described below also passing.

## Completed Fixed-Protocol Solves

`scripts/sgb_native_paired_qr.py` requires a successful full-replay receipt and
the prior structural report. It uses the same SciPy `gelsy` family and fixed
1e-11cutoff as the earlier QR controls. Four independent solve jobs are fixed
in advance: raw0/raw1/corrected0/corrected1. All outcomes are retained; exact
repeat equality is reported, not used to choose a preferred solve. NumPy/SciPy
versions, requested thread environment and mapped BLAS/LAPACK library hashes
are saved. Prior runs used ATLAS; thread environment variables do not prove
the active library's thread count.

Each result retains solution coordinates, exact stored longdouble column norms,
extended-accumulation residual/gradient arrays and diagnostic norms. No full
rank is assumed and no training-residual threshold qualifies a physical metric.
Stationarity diagnostics are not rigorous optimality bounds.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_paired_qr.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_paired_qr.py --audit
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_paired_qr.py --audit --verify
```

## Recovery And Known-Answer Test

`scripts/sgb_native_paired_benchmark.py` recovers all1592 pre-correction field
coefficients for every run using the existing exact-longdouble unscaling
convention. Require100/120digit agreement at70saved digits; retain80digit
differences. This is recovery of a binary64 solve, not a high-precision solve.

At the same18already-inspected diagnostic points, compare the original target
with both raw and natively corrected candidate fields. Corrected arms apply
the linear boundary operator after coefficient recovery. Compute all24field-jet
errors and fresh L[candidate-original target] errors, using100/120digits and
40saved-digit agreement. This evaluates a manufactured problem, not the
physical sGB source. Preserve all4runs and all per-point outcomes.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_paired_benchmark.py --stage recovery
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_paired_benchmark.py --stage recovery --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_paired_benchmark.py --stage diagnostic
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_paired_benchmark.py --stage diagnostic --verify
```

The numerical settings and comparison structure above were fixed before
inspecting solve outcomes. Both scripts passed syntax compilation and all
listed functional commands subsequently exited0. The two runs within each
arm have exactly equal solution arrays and equal recovered field diagnostics.
The comparison audit and recovery/diagnostic replays reproduce their saved
reports exactly. Neither repetition nor same-code replay is independent
physical validation.

## Results

Both raw runs and both corrected runs report numerical rank1543 at the fixed
QR cutoff. The two repeats in each arm have the following identical results:

| Quantity | Raw | Corrected |
| --- | --- | --- |
| Max normalized training residual | 4.655857675679460e-11 | 1.948150917771581e-16 |
| Training residual L2 | 1.971534502905128e-10 | 3.238217537900552e-15 |
| Max stationarity diagnostic | 4.083630667647967e-16 | 6.814719044401981e-16 |
| Max inspected scaled equation error | 3.224885986608224e-6 | 1.807757103380041e-10 |
| Max inspected field-value error | 2.738645129539683e-8 | 9.217331035094810e-13 |
| Max inspected rr error | 6.504760488905695e-5 | 9.477328651403989e-10 |
| Max inspected ru error | 2.708277885404951e-5 | 1.162804756807297e-9 |
| Max inspected uu error | 1.177581675291128e-5 | 6.918085963584673e-9 |

The corrected maximum inspected equation error is17839.16times smaller;
maximum field-value error is29711.91times smaller. Every one of the18points
has strictly smaller maximum equation error (none equal/worse); the smallest
pointwise improvement factor is1200.27. This comparison uses the same scaling
and same known target in both arms. The scaling is not a curvature invariant.

All four coefficient recoveries agree at70saved digits between100/120digit
arithmetic. At80digits there are51mismatches per raw run and1477per corrected
run; those lower-precision differences are retained, not suppressed. The
100/120diagnostic arrays agree at40digits and reproduce on full replay.

Artifacts:
- `data/derived/sgb-native-paired-qr-v1/`:all4solve/diagnostic arrays, numerical
  library provenance, run reports and comparison audit.
- `data/derived/sgb-native-paired-benchmark-v1/`:all4recovery reports and the
  complete18point known-answer diagnostic report.
- `data/derived/sgb-native-paired-design-v1/replay.json`:full assembly replay
  receipt recorded after observed exit0.

## Interpretation And Next Work

This is strong numerical evidence that native horizon enforcement addresses
the observed error in this manufactured benchmark. Operator precision and
native evaluation alone did not remove it: the new raw control still has
about3.225e-6maximum inspected equation error, similar to the previous raw
benchmark. The paired corrected arm improves substantially with unchanged
source and weights. This is an implementation result, not a new gravity law.

Limits remain important: only one resolution/spin and one manufactured field
have been fitted, its horizon/charge content is restricted, and all18diagnostic
points were already inspected during development. The target's tiny exact-root
mismatch is separately quantified, not erased. This is neither unseen-point
validation nor a continuum-convergence result.

Next freeze separate off-grid manufactured-validation probes (not the24reserved
physical points), include a controlled approach to the true horizon, and test
resolution dependence before qualifying physical-source fits. Keep both arms
and all failures. No qualified physical metric, ringdown prediction, quantum
gravity bridge or discovery has been established.

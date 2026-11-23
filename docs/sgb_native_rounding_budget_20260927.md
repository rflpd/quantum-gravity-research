# Fixed-Baseline Rounding Budget

## Decision And Scope

The preceding user-facing status turn made no research progress. This batch
rechecked the local state and read the earlier fixed-design refinement and
physical-control reports before selecting a new diagnostic. Those experiments
improved algebraic stationarity without uniformly improving physical residuals;
we did not repeat refinement or select a new resolution.

Freeze the existing n26,L30 fits. At the existing 19 selected training points,
evaluate every eight-component residual for both raw and corrected arms.
The two saved fit repetitions are checked exactly equal before collapsing them.
No new fitting, parameter tuning, resolution choice or reserved probes are used.

Using exact integer ratios of stored numbers, decompose the signed residual:

`r_float = r_stored_action + delta_matrix - delta_source - delta_rhs`.

The stored-action expression uses retained longdouble native column actions,
exact arithmetic on the existing weights and column norms, and the independent
rational source. The matrix term combines normalization arithmetic and the
binary64 matrix cast. The source term isolates rational-to-binary64 conversion;
the RHS term combines weighting arithmetic and the final RHS cast.

This is NOT a fresh evaluation of the native operator. It does not measure
operator/action-storage error, map representation error, sensitivity of the
solution, off-grid residuals, or continuum truncation error. The norms and
float-derived frame weights remain fixed, not recomputed in exact physics.

## Results

All entries below are maxima over the selected 152 rows per arm. Maxima need
not occur at the same row; the full report preserves signed row-level values.

| Quantity | Raw | Corrected |
| --- | ---: | ---: |
| Binary64-design residual | 2.175466249e-11 | 9.020995391e-17 |
| Stored-action residual | 2.175466309e-11 | 9.046425228e-17 |
| Matrix normalization/cast contribution | 7.317906795e-18 | 5.371109783e-18 |
| Source binary64 cast | 1.633701991e-21 | 1.633701991e-21 |
| RHS weighting/cast | 8.354519869e-22 | 8.354519869e-22 |
| Combined signed rounding contribution, max absolute | 7.317904495e-18 | 5.371107889e-18 |

The corrected combined contribution is about 5.95% of the maximum selected
binary64-design residual. This is a ratio of maxima, NOT a maximum pointwise
percentage. The stored-action maximum remains essentially unchanged. Thus
these assembly-rounding effects do not account for the largest residual in
this selected set at the fixed solution. This does not bound how a refit with
different arithmetic would change coefficients or physical diagnostics.

## Verification And Provenance

- Reconstructed all selected binary64 design entries exactly from retained
  actions, weights and normalizations using the original assembly operations.
- Checked source/design/fit provenance hashes and unchanged inputs before/after.
- All 304 row decompositions agree at 50 serialized digits between 80/100-digit
  evaluations; signed identity closure is below 1e-65.
- Full rounding-budget replay exits 0 and matches the entire JSON report.
- Separately recomputed all 304 binary64-design residuals using exact Fraction
  dot products, with no mpmath arithmetic. Maximum relative difference from
  the 50-digit serialization is 4.659e-50 (rounded upward).

Script: `scripts/sgb_native_rounding_budget.py`.
Independent arithmetic control: `scripts/sgb_native_rounding_fraction_control.py`.
Artifacts: `data/derived/sgb-native-rounding-budget-v1/report.json` and
`fraction-control.json`, including input/script hashes and signed row records.
Main report SHA256:
`ed77b4dbbdbfc8a519e1850636ea334f7f767159ab3fa3c4cd3c07c5d3adf8f7`.
The primary calculation uses 32 independent row workers with BLAS thread
environment settings of 1; this is not an observed total-thread measurement.

Reproduce read-only:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_rounding_budget.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_rounding_fraction_control.py --verify
```

## Next Decision

Do not promote a precision-only refit as the expected cure on this evidence.
Next separate the known target's corrected constrained-map representation
from solver residual, using a fixed baseline and a target constructed without
fitting the source. That distinction determines whether a solve-precision test
is informative. Broader independently differentiated non-polynomial and
boundary/charge known-answer cases remain required before physical-source
qualification. No new physics, observational discovery or GR/quantum bridge.

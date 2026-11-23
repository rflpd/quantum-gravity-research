# Coefficient Difference Propagation

## Purpose and Method

The previous batch was progress: two isolated fits reproduced the original
and failed replay outcomes, with first recorded variation in the least-squares
solution. This batch tests whether their coefficient difference explains the
residual discrepancy rather than attributing it to evaluation roundoff alone.

`scripts/sgb_coefficient_propagation_audit.py` uses both retained solutions from
`sgb-fit-stage-audit-v1`, the hashed dense cache, and the same binary64 basis.
All 25 interior and 16 corner holdouts are evaluated with extended-precision
jet-first contractions. It independently propagates the coefficient difference
through that linear operator. At the largest scaled propagated difference in
each region, 90-digit sums provide a reference using exact binary64 inputs.
No new fitting, boundary corrections, or changes to earlier artifacts occur.

## Results

| Maximum scaled component difference | Interior | Corner |
|---|---:|---:|
| Observed between saved residual arrays | 3.996689e-10 | 3.440112e-8 |
| Direct coefficient propagation | 3.966743e-10 | 3.132559e-8 |
| Observed minus propagated, pointwise | 2.994631e-12 | 3.075522e-9 |
| Extended residual subtraction minus propagation | 2.122058e-15 | 1.534624e-12 |
| Extended versus mp90 propagation at selected point | 1.351049e-28 | 9.551551e-27 |

These are maxima over component-wise differences, not differences of maxima.
The extended-precision interior residual maxima themselves are
5.292110674385014e-8 and 5.277083685096617e-8. Their discrepancy therefore
persists after reducing residual-contraction roundoff. The tiny retained
coefficient change accounts for most of the observed pointwise discrepancy;
evaluation arithmetic contributes additional error, especially at the corner.

## Limits

This calculation explains propagation, not the origin of the solve variation.
The transient normalized least-squares input, memory layout and backend dispatch
were not captured in the earlier run. High precision here does not improve the
original fit, cache or basis construction. These uncorrected cached residuals
are neither invariant error norms nor corrected horizon-regularity diagnostics.
No spacetime solution qualification or physics discovery follows.

## Verification and Next Action

Initial execution and `--verify` both exited zero. The latter recomputes the
propagation and mp90 checks and compares the report including input/code hashes.
Outputs reside in `data/derived/sgb-coefficient-propagation-audit-v1/report.json`.
Original failed replay remains failed; no tolerance has changed.

Next capture actual normalized lstsq input arrays and layout/backend details in
fresh retained runs. Once reproducibility sensitivity is characterized, resume
the corrected radial-resolution sequence rather than treating arithmetic fixes
as evidence that the model converges.

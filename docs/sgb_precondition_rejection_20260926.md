# Rejected Coefficient-Norm Preconditioner

## Attempt

Let M map factored parameters into legacy polynomial coefficients and Z
span the remaining horizon null space. Compute MZ=QR and use T=Z/R as
the new coordinates. In exact arithmetic MT=Q, so the allowed coefficient
vectors are orthonormal without changing the physical equations, numeric
weights or sampled data. Native factored evaluation would be retained.

The implemented binary64 candidate failed the prespecified1e-8 checks
BEFORE any new fit ran. The candidate script is preserved unchanged:
`scripts/sgb_factored_precondition.py`.

| Check | Maximum error |
| --- | --- |
| MT-Q | 5.15801e-8 |
| (MT)^T(MT)-I | 8.28295e-8 |
| Horizon constraints times T | 1.81474e-8 |
| T projected outside Z span | 3.18788e-9 |

The largest entry of T is477708.1. This coordinate map amplifies
rounding errors. None of the gates was relaxed, no new fit was accepted,
and no preconditioned residual improvement has been measured.

## Diagnostic follow-up

`sgb_precondition_failure_audit.py` records the rejection, singular values
of R, and a contraction-only longdouble comparison using the SAME frozen
double QR and triangular-solve output. This separates some final dot-product
error from errors already embedded in the map. It is not a high-precision
QR or solve, and cannot certify that higher precision fixes the method.

The completed audit finds singular values1.63354 and2.43010e-7 at the
extremes, condition6.72211e6. With63-bit-mantissa longdouble contractions,
map error remains5.15863e-8, Gram error8.28342e-8, and constraint
error1.81148e-8. Thus changing only the final contraction arithmetic does
not rescue the fixed candidate. Errors embedded in construction must be
addressed, or another coordinate preconditioner used. This does not prove
which construction stage dominates. A full failure-audit replay has not
yet been run; the initial candidate and separate audit agree on the double
metrics, but that is narrower evidence than a complete replay.

The residual wrapper `sgb_precondition_diagnostics.py` is prepared but has
not run because there is no candidate fit. It must not be mistaken for a
completed diagnostic result.

Next: use the failure audit to decide whether a higher-precision map
construction is justified. Do not launch new fits with this rejected map.
An alternative is a different boundary-adapted basis whose coordinate map
does not require these large cancellations. Either route needs its own
fixed tolerance gate before fitting. Previous failed replays and horizon
regressions remain unresolved. No new physics or qualified metric.

## Reproduction

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_precondition_failure_audit.py --verify
```

Report: `data/derived/sgb-precondition-failure-audit-v1/report.json`.
The initial candidate invocation exits with AssertionError by design at
the map gate; it does not create a fit report. The failure audit preserves
the actual scalar errors and hashes separately.

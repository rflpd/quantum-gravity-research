# Nonzero-Boundary Fits And Recovery

## Completed Batch

The preceding full-source/rounding batch made concrete progress. This batch
executed all12 frozen fits and independently recovered all19360 field
coefficients. All source/design replay receipts, exact source-rounding
certificates, weight audit and dependency hashes were checked before solving.
The reconstructed weighted RHS is identical across all three resolutions.

`sgb_nonzero_boundary_qr.py` explicitly routes the retained QR worker to this
dataset, leaving older scripts/results unchanged. The old worker's input
loader is NOT called; this driver checks the new algebraic source and certified
binary64 archive. The recovery wrapper similarly routes the unchanged recovery
engine to the new QR module and output directory. Its hash-bound routing
receipt explicitly checks that the input comparison is the nonzero-boundary
one and not the previous non-polynomial fit comparison.

## Training Results

Two separate runs were retained per row. All six solution-vector repetition
pairs match exactly. Numerical ranks equal free-column counts at fixed gelsy
cutoff1e-11. Residual/stationarity diagnostics use longdouble arithmetic on the
saved binary64 solve, not an exact solve or physical error bound.

| Level / arm | Rank | Maximum training residual | L2 residual |
| --- | ---: | ---: | ---: |
| Low raw |1127|7.508864604e-11|1.783860238e-10|
| Low corrected |1127|1.284363505e-15|1.522023240e-14|
| Baseline raw |1543|3.072977093e-11|1.103274433e-10|
| Baseline corrected |1543|3.480582712e-15|2.821107511e-14|
| High raw |2023|2.068103843e-10|4.335937572e-10|
| High corrected |2023|2.296632093e-15|1.541835742e-14|

Maximum stationarity residuals span7.826e-15..1.773e-14. Correction substantially
reduces training residuals, but neither arm improves monotonically with
resolution. This low-degree known-answer case is not a continuum-convergence
study. Do not select the low-resolution result as a preferred physical solution.

Fit session52335, audit45607 and audit replay23824 exit0. The audit reconstructs
the RHS and verifies artifacts; it is not a third independent solve. Twelve
worker processes were configured for the12 solve tasks; no claim of measured
32-thread utilization is made.

## Recovery And Asymptotic Parameter

All19360 coefficients agree at70 serialized digits between100/120-digit
arithmetic. Full recovery replay matches every coefficient, retained precision
record and summary, as well as the wrapper's routing receipt. Both repetitions
remain independently recovered and exactly equal.

The number of80-digit disagreements per repetition is retained:

| Level | Raw | Corrected |
| --- | ---: | ---: |
| Low |49|832|
| Baseline |274|1286|
| High |192|1582|

These are precision-comparison counts at70 serialized digits, NOT physical
error counts or a claim that the coefficients themselves are physically
accurate to70 digits. Build96580 and full replay2845 exit0;32 recovery workers.

As a descriptive extraction, subtract1 from recovered coefficient0 using
100-digit Decimal arithmetic. Both repetitions give the following signed c
errors (all full values retained in the recovery files):

| Level | Raw c-1 | Corrected c-1 |
| --- | ---: | ---: |
| Low |-1.054880668e-8|-1.288885979e-12|
| Baseline |5.067600426e-9|-1.670012532e-11|
| High |-3.026867366e-8|5.623144882e-12|

Thus this implementation asymptotic parameter is recovered closely, but its
error is non-monotonic. It is not an electric/ADM-charge measurement, and this
single coefficient says nothing by itself about field derivatives or horizon
functionals. No new-target field or horizon-functional diagnostics have run.

## Artifacts And Next Step

Scripts: `scripts/sgb_nonzero_boundary_qr.py` and
`scripts/sgb_nonzero_boundary_recovery.py`.
Output directories: `data/derived/sgb-nonzero-boundary-qr-v1/` and
`data/derived/sgb-nonzero-boundary-recovery-v1/`.
All12 solves, residual/gradient arrays, recovered coefficients and precision
disagreements are retained with hashes. Comparison/recovery/routing SHA256:

```text
09a4efad8e613331eb18a81de6090f8b7dcc63d94fdc4eadd8734897aeb5d61f
e2df71de7b5d8b496909a9c1884eb411904522740ec05fc49f2fce9368ef3f28
eb5a1e54f2e2919a2d16ce7e3c7ff5d3de4cbd7c18b2104c634a5534e9da02c0
```

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonzero_boundary_qr.py --audit --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonzero_boundary_recovery.py --verify
```

Next evaluate all48 frozen field locations against the new analytic target and
all six prescribed boundary angles against the nonzero target functionals.
Keep the true algebraic horizon; do not impose target constants on fitted
fields. Preserve precision behavior of near-zero null residuals rather than
silently replacing them with exact zeros. Physical-source qualification,
independent boundary-mode completeness and physical interpretation remain
outstanding. No new physics or GR/quantum bridge; reserved24 untouched.

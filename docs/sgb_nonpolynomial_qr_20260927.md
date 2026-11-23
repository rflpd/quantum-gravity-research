# Non-Polynomial Three-Resolution Fits

## Completed Work

The prior full-source-cache batch made concrete progress. This batch executed
all12 fits in the pre-existing frozen protocol: low22/26,baseline26/30,high30/34;
raw and corrected designs; two repetitions per arm. No inputs were tuned after
the results. Every result, including the small raw/corrected differences, is
retained rather than selecting a preferred outcome.

Before solving, the runner checked the full source replay receipt and hashes,
existing design reconstruction receipts, structural/action audits, source
weight audit and their recorded dependencies. The RHS was reconstructed from
exact rational sources, checked against cached60-digit sources rounded to
binary64, and weighted identically for all three levels. All three reconstructed
RHS vectors are exactly equal. Existing designs and source arrays are unchanged.

## Training Results

Each displayed row represents two identical saved solution vectors. Both
repetitions and their reports remain in the archive. These are coordinate-
weighted algebraic residuals, not physical observables or off-grid field errors.

| Level / arm | Numerical rank | Maximum residual | L2 residual | Maximum stationarity residual |
| --- | ---: | ---: | ---: | ---: |
| Low raw |1127|4.638871405e-8|9.101053731e-7|1.163861501e-16|
| Low corrected |1127|4.638870069e-8|9.101050927e-7|1.580060676e-16|
| Baseline raw |1543|1.527009745e-8|2.487264992e-7|2.047723561e-16|
| Baseline corrected |1543|1.527010979e-8|2.487262838e-7|2.468331108e-16|
| High raw |2023|4.366478145e-9|6.641864117e-8|4.519285003e-16|
| High corrected |2023|4.366501160e-9|6.641862130e-8|3.965073185e-16|

All ranks equal the corresponding numbers of columns at fixed gelsy cutoff
1e-11. Residuals and A.T residuals are evaluated in longdouble after solving;
small stationarity residuals do not bound coefficient or physical-field error.

Both maximum and L2 training residual decrease across the three resolutions
in both arms. Corrected low/high reduction factors are10.62377 for maximum
and13.70256 for L2. Raw and corrected training metrics are very close. This
does not imply their horizon behavior is equivalent: the prior polynomial
study demonstrated why training metrics alone are insufficient.

This target produces a measurable resolution-dependent training error. That
is useful for the intended approximation test, but not yet evidence of general
or continuum convergence. The collocation grid remains fixed and radial/angular
degrees change together. No parameter recovery or new-target off-grid/horizon
field evaluation has been performed in this batch.

## Verification And Runtime

Solve session49510 exited0. Audit88080 and audit replay15823 exited0. All six
solution-repetition comparisons are exactly equal; complete audit report replay
matches. Audit replay reconstructs RHS and checks hashes, not a third fresh
solve. The two actual fits per arm are separately retained executions.

Available RAM before launch was about54GiB. Twelve independent solve workers
were used for the12 frozen tasks. A process-table sample observed each worker
with one thread and about100% of one CPU core; parent had three threads. This
is a runtime sample, not a continuous utilization trace. The mapped BLAS/LAPACK
library hashes and environment settings are recorded in each fit report.

## Artifacts

Script: `scripts/sgb_nonpolynomial_qr.py`.
Directory: `data/derived/sgb-nonpolynomial-qr-v1/`.
Contains input manifest, common RHS, all12 solution/diagnostic archives and
reports, plus `comparison.json` with all outcomes and repetition comparisons.
Comparison SHA256:
`d4c3abff5d3d2edf86d9858bf35452f640417b54c8257712e188923ed3edba7b`.

Read-only audit replay:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonpolynomial_qr.py --audit --verify
```

Next recover every saved fit through its corresponding resolution-specific
map at100/120 digits, retain80-digit discrepancies, and implement diagnostics
against `sgb_nonpolynomial_target.jets`, not the old polynomial coefficient
vector. Then evaluate all original18 and frozen30 probes with the appropriate
raw/corrected field representation. Do not collapse repeated fits before
checking their recovered fields. Boundary/charge controls and physical-source
qualification remain outstanding; reserved24 untouched. No discovery or
GR/quantum bridge has been established.

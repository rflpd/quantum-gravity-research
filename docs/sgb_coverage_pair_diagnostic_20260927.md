# Coverage-only fit regresses at inspected points

## Diagnostic policy

Both retained, unqualified coverage fits were evaluated alongside the original
n26,L30 baseline at all18previously inspected angular-validation coordinates.
No fit was selected, no replay gate relaxed, and the24reserved coverage-validation
coordinates remain untouched. Native fields and fresh frame-scaled equation
residuals were evaluated at90/110working digits and saved at40digits.

## Results

All precision pairs agree. Baseline values reproduce the earlier saved baseline
exactly. Both coverage fits have worse pointwise maximum absolute residuals than
baseline at all18points. Global maxima over these points/components:

| Fit | Maximum absolute residual | Relative to baseline maximum |
| --- | --- | --- |
| Original baseline | 2.9521342976559927586e-7 | 1 |
| Coverage original solve | 3.7708841149168338389e-6 | 12.7734 |
| Coverage replay solve | 3.7743558797307478701e-6 | 12.7852 |

All three maxima occur at x=.9991,u=.9983, component4 (mixed Ricci (1,2)).
The maximum difference between the two coverage fits' residual components is
1.9248407772499082580e-8. Maximum difference across saved native field/derivative
entries is2.8519857895989328368e-10; this mixes different derivative quantities
and is a diagnostic maximum, not a coordinate-invariant norm.

The full18point numerical replay reproduces every saved point and the report
exactly. These results diagnose both retained numerical candidates; they do not
qualify either fit, prove a continuum bound, or establish physical falsification
of the underlying theory. The solve replay remains failed.

## Interpretation

The prescribed coverage-only intervention has not improved the solution on the
inspected regression sample. Both observed solver realizations show the same
direction of regression. The cause is not isolated: changed least-squares
objective, approximation limitations, heterogeneous operator precision and
solver sensitivity remain possibilities. Do not claim coverage is irrelevant
in general or that the small solve discrepancy is globally harmless.

A runtime inspection in a fresh system-Python process found NumPy1.26.4 with
mapped ATLAS libraries:

- `/usr/lib/x86_64-linux-gnu/atlas/libblas.so.3.10.3`
- `/usr/lib/x86_64-linux-gnu/atlas/liblapack.so.3.10.3`
- `/usr/lib/x86_64-linux-gnu/libatlas.so.3.10.3`

This identifies the observed backend, not the causal mechanism or active thread
count of the previous solves. OPENBLAS_NUM_THREADS is not proof of ATLAS control.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coverage_pair_diagnostic.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coverage_pair_diagnostic.py --verify
```

Both exit0;18workers for18independent points. Artifacts in
`data/derived/sgb-coverage-pair-diagnostic-v1/`:18point records and report with
input hashes. Original/replay parameters are read from retained fit reports,
not regenerated or rounded to binary64. This is same-code reproducibility,
not independent physical review.

## Next discriminating check

Do not promote either fit or expand resolution merely to chase a lower number.
Compare the fitted equations with fresh equation evaluations at matching
training coordinates for both retained candidates. Separate normalization/
product errors from cached operator, basis/coordinate, and source differences,
using the existing exact-action and input-stage diagnostic methods. Preserve
signed contributions and closure. This should distinguish a fit-to-equation
inconsistency from a finite-basis/coverage tradeoff before another fit is chosen.
Keep solver-runtime investigation separate and retain all outcomes.

No new physics, qualified metric, or demonstrated convergence. This is a
reproducible negative result for one numerical intervention.

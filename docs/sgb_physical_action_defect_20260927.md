# Physical Fit Action Defect

Yes, the current scalar-Gauss-Bonnet model remains the active model. This batch
tests whether the remaining training-grid residual is caused by the stored
matrix/action assembly or by the solve itself. It uses the corrected baseline
fit only, unchanged source, weights, design and recovered coefficients.

## Method

At all 2313 design points, using the exact stored binary64 `r=p/x` and `u`,
the audit computes at100/120 digits:

```text
native_residual = solve_residual + action_defect + rhs_defect
```

Here `native_action` is a fresh complex-step Ricci action on the recovered
corrected field, `matrix_action` is the frozen design matrix applied by an
exact-multiplication high-precision sum, and `rhs_defect` uses the same fixed
stored scale and source convention. The field source is the retained physical
source cache. This is a complete 18,504-entry comparison, not a selected-row
test. The three saved SVD left vectors are also used for directional projections.

## Results

| Quantity | Maximum absolute | L2 |
| --- | ---: | ---: |
| Solve residual | 1.41727e-14 | 1.33195e-13 |
| Matrix-action defect | 3.17684e-16 | 1.86502e-15 |
| Fixed-scale RHS defect | 1.33629e-19 | 1.11097e-18 |
| Native residual | 1.41387e-14 | 1.33132e-13 |

The solve residual dominates the other two by about two orders of magnitude
in L2. The action defect is nevertheless materially above the measured source
rounding defect, so it remains a separate numerical contribution. The identity
above closes for every row at the retained precision. The earlier full RHS
rounding decomposition cross-check covers all 18,504 entries; its maximum
saved-decimal difference from the corresponding fixed-scale components is
5e-59.

Selected SVD-direction output projections of the native residual sum to about
`kappa1=1.3844e-12` and `Omega1=-3.6474e-12`, with `c=3.6548e-11` under the
current directional sensitivity mapping. These are projections in three
selected solver directions, not total output error bars or physical accuracy
bounds. A frozen-matrix residual correction would reverse the sign of its
listed projected correction; it has not been applied.

All 2313 records pass the100/120-digit arithmetic checks. The fresh replay
completed successfully (session33293), and 32 workers were observed during the
initial run, each using one numerical thread. No fit or matrix was changed.
Reserved24 remain untouched.

## Interpretation

The current model calculation is numerically coherent enough to continue, but
the fit is not yet a qualified physical metric. The dominant defect is now
localized to the finite-precision least-squares solution, with matrix/action
rounding secondary. This does not prove that solving the linear system more
accurately would improve off-grid or near-horizon physics; previous refinement
experiments showed that lower training residual does not guarantee lower
physical residual.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_physical_action_defect.py --verify
```

The output directory is create-only. The audit script and report contain the
full dependency hashes and per-point records.

## Next Step

Run a controlled frozen-matrix residual-correction experiment on the actual
physical RHS, retaining the original solution and every correction. Evaluate
training, off-grid and near-horizon residuals with the same physical source,
then compare the corrected vector's horizon outputs. This is a diagnostic,
not a replacement fit or a selection exercise. Keep the original result as the
primary frozen protocol outcome. If the correction improves only stationarity
but worsens physical probes, retain that falsification and stop treating solve
precision as the leading remedy.

No new physics, observational result, QNM prediction, or GR/quantum bridge has
been established.

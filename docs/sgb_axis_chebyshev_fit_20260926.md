# Controlled radial-axis sampling change

## Experiment

Starting from the coefficient-space kappa fit, replace ONLY the n+1 radial
axis nodes with Chebyshev-Lobatto nodes. The script checks exact equality of
the old axis rows with the rows being replaced. All other boundary rows,
source/operator cache, degrees26/26, spin .85, weights and rcond1e-11 stay fixed.
The fit remains full rank with1347 free coefficients. Prior files are untouched.

## Results

| Diagnostic | Before | After |
|---|---:|---:|
| Axis H3-H4 dense-grid max | 1.98753e-11 | 4.03933e-15 |
| Axis absolute second x derivative at horizon | 1.06491e-6 | 1.75159e-10 |
| Scaled interior equation residual max | 1.17132e-7 | 6.36804e-8 |
| Scaled corner equation residual max | 2.23307e-6 | 2.48473e-6 |
| Ingoing residual max, u=.3, offset1e-4 | 4.88265e-5 | 5.03171e-5 |
| Ingoing residual max, u=.97, offset1e-4 | 1.90414e-5 | 1.01223e-6 |
| Ingoing residual max, u=.998, offset1e-4 | 1.12789e-4 | 1.47103e-4 |

Condition number4.53988e6; normalized boundary error5.69124e-16.
The axis polynomial whole-interval absolute bounds for value/dx/dxx are
7.74098e-15,2.67277e-12,8.16517e-10. Axis evaluation agrees at70/90digits.
The unchanged horizon audit gives null-lapse gridmax4.01784e-15,
kappa range1.47223e-13 and axis kappa second u derivative-7.99448e-10.

## Interpretation and next test

The identified radial sampling defect is strongly reduced, but the remaining
ingoing residual is NOT cured. Improvement at one angle and one offset is
not convergence; cancellation may explain a locally small component.
Do not claim regularity, a physical metric, a ringdown prediction or new physics.
The residuals are chart-dependent components, not invariant error norms.

Next isolate the leading near-horizon residual terms using signed components
over a wider offset sequence at high precision. Check stability of any fitted
Laurent coefficients across offset windows and precision; a fitted pole alone
does not prove a singular exact solution. Quantify sensitivity to fixed-fit
horizon constraint defects before further degree escalation. The remaining
finite-coefficient errors can be amplified by the ingoing transformation.
If stable leading terms persist beyond that explanation, derive which regularity
or field-equation conditions they require. Preserve all controls and failures.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_axis_chebyshev_fit.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_axis_chebyshev_fit.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_axis_chebyshev_fit.py --audit
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_axis_chebyshev_fit.py --audit --verify
```

Reports use separate `data/derived/sgb-axis-chebyshev-*` directories.
Audit mathematics is reused unchanged through explicit input/output path
overrides; the axis audit's `original_node_value_max` still refers to the old
equispaced nodes, not the new fit nodes. Fit provenance and the audit manifest
hash code and inputs/outputs. Bounds are analytic bounds evaluated at high
precision, not interval-arithmetic certificates or external scientific review.
Fit and all three audit replays passed unchanged tolerances; the audit manifest
matched exactly.

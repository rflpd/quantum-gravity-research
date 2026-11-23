# Extended signed ingoing residual scan

## Design

Freeze the latest axis-Chebyshev degree26/26 coefficients and scalar source.
Evaluate three angles u=.3,.97,.998 at eleven radial offsets from .01 to1e-7.
Reuse the existing metric, source, spectral and Ricci helpers. Repeat at70digits
with complex step1e-35 and90digits with step1e-45. Save signed rr residual,
separate metric/source rr contributions and the six signed terms in the
covariant-coordinate transformation. This extends diagnostics, not the fit.

The exact ingoing Kerr metric transformation, residual roundtrip and trace
checks pass, with maxima1.36541e-56 and1.43841e-76 respectively. The saved
50-significant-digit rr residual, metric and source strings agree across both
precision/step settings. This is agreement to saved precision, not exact equality
or independent validation of the shared equation implementation.

## Evidence

Near the smallest offsets, epsilon^2 times the signed rr residual stabilizes.
Fit this scaled residual with degree3/4 polynomials on six-point windows, using
epsilon divided by each window's maximum to condition the fit. Shift the
windows and predict excluded finer offsets.

| u | Fitted inverse-square coefficient, smallest degree4 window | rr residual at1e-7 | Source rr at1e-7 |
|---|---:|---:|---:|
| .3 | -5.16243e-13 | -51.6244 | 5.45610 |
| .97 | -1.70179e-13 | -17.0180 | .271593 |
| .998 | -3.36557e-13 | -33.6552 | .616074 |

At u=.998 the degree3 fit on the broadest window predicts the finest residual
poorly (relative error about2). Moving to the .001..3e-6 degree4 window reduces
the finest holdout relative error to9.925e-8; the .0001..3e-7 degree4 window
gives8.736e-10. At u=.3 the corresponding errors are2.872e-9 and about1e-9.
Thus a broad-window pole fit alone would have been misleading. All windows,
degrees and holdout results, including failures, are retained in JSON.

The source contribution stays finite over this scan. The divergent-looking
residual comes from the frozen fitted metric response, not a matching
divergence of the evaluated source. A small inverse-square coefficient becomes
a large component at very small epsilon. This provides a concrete target for
the next calculation, not a physical discovery.

## Limitations and next action

These are coordinate components of a finite numerical approximation. Neither
pole-like behavior nor high arithmetic precision establishes a singular exact
solution, a missing physical interaction or a violation of GR. Constraints are
still enforced in binary64; derivatives and cancellations can amplify their
remaining defects. The stored radius differs from the exact Kerr root by about
6.3e-17, so epsilon is not exactly distance from the true root. A literal
epsilon->0 Laurent interpretation therefore needs a true-root reanalysis.

Next derive or numerically isolate the leading rr coefficient's dependence on
horizon nullness, angular velocity, surface gravity and their angular
derivatives. Compare that prediction with the fitted coefficients above;
repeat using distance from the exact Kerr root. Use controlled coefficient
perturbations or higher-precision constraint projection while holding interior
data fixed to determine how much of the observed coefficient is enforcement
error. Do not proceed to physical ringdown claims without metric convergence.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_ingoing_extended_scan.py --digits 70
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_ingoing_extended_scan.py --digits 90
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_ingoing_pole_diagnostic.py
```

Each command accepts `--verify`. Outputs and input/code hashes are in
`data/derived/sgb-ingoing-extended-scan-v1`. Earlier fits and diagnostics remain
untouched. Fifty-digit strings deliberately require exact replay agreement;
other report numbers use the existing comparison tolerance.
Both precision-scan replays and the pole-diagnostic replay passed unchanged.

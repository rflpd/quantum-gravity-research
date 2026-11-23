# Coefficient-space surface-gravity refit

## Question and control

Does replacing sampled constant-surface-gravity conditions with polynomial
coefficient constraints fix the residual leakage in the rotating sGB fit?
This follows the algebra audit in `sgb_kappa_coefficient_rows_20260926.md`.
Only those constraint rows change relative to the Chebyshev angular-boundary fit.
Spin 0.85, radial/angular degrees 26/26, original radial axis samples,
asymptotic rows, cached 1152 training/25 interior/16 corner points, r^4 frame
weights, component RMS normalization, column equilibration and rcond 1e-11
remain fixed. Both fits have 1347 free coefficients and full fitted rank.

## Results

| Diagnostic | Previous | Coefficient constraints |
|---|---:|---:|
| Scaled interior residual max | 3.50794e-7 | 1.17132e-7 |
| Scaled corner residual max | 2.34381e-6 | 2.23307e-6 |
| Horizon null-lapse grid max | 4.40074e-15 | 4.37836e-15 |
| Horizon kappa angular range | 7.27056e-13 | 2.11471e-13 |
| Absolute kappa second u derivative at axis | 1.79839e-8 | 1.18466e-9 |
| Ingoing residual max, u=.3, offset=1e-4 | 4.21175e-5 | 4.88265e-5 |
| Ingoing residual max, u=.97, offset=1e-4 | 3.18882e-5 | 1.90414e-5 |
| Ingoing residual max, u=.998, offset=1e-4 | 1.07459e-4 | 1.12789e-4 |

Condition number is 3.97842e6; normalized boundary error is 6.56382e-16.
The unchanged horizon audit evaluates saved binary64 coefficients at 80 digits;
the unchanged ingoing residual audit uses 70 digits. These are separate
numerical diagnostics, not external independent scientific review.

## Interpretation

The coefficient formulation improves constant-kappa enforcement and interior
equation errors, but does NOT remove the near-horizon residual growth. The
u=.3 residual increases from 1.24259e-7 at offset .001 to 4.88265e-5 at .0001.
The extreme-axis ingoing residual becomes slightly worse. Do not describe this
as uniform improvement, established convergence, a regular metric, or new physics.
These coordinate-component maxima are not invariant residual norms. Fixed
coefficient high-precision evaluation does not eliminate fitting/truncation error.

## Reproduction and provenance

Run with system Python (SymPy is needed), single-threaded BLAS:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_kappa_coefficient_fit.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_kappa_coefficient_fit.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_kappa_coefficient_fit.py --audit
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_kappa_coefficient_fit.py --audit --verify
```

Fit and both audit replays passed the existing comparison tolerance without
modifications; the audit manifest also matched exactly.
Fit and audit outputs use distinct `sgb-kappa-coefficient-*` directories in
`data/derived`. The fit report hashes code, the source cache and its report;
`audit-manifest.json` hashes this runner, fit, unchanged audit scripts and outputs.
All prior variants and failed tests remain intact.

## Next bounded test

Audit H3-H4 along the axis between the still-equispaced radial constraint nodes,
including radial derivatives and the conditioning of that constraint matrix.
If leakage is appreciable, change only the radial axis nodes to Chebyshev and
repeat the same fit and audits. If it is negligible, do not assume another
sampling change will cure the problem: examine leading ingoing residual terms
and their sensitivity to the remaining horizon constraint defects. Require
fresh degree/refinement and holdout tests before any ringdown prediction.

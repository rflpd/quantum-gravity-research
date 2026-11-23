# Spectral And Source Precision Audit

## Scope

Complete the arithmetic checks at the previously localized degree22/26 residual
maxima. Preserve saved metric/scalar coefficients and coordinates as binary64
numbers; evaluate their polynomials at70 and90 decimal digits. This cannot
recover errors already present in the coefficients or certify spectral
truncation. All action/source conventions remain inherited.

## Spectral Evaluation

Implement independent Chebyshev/Legendre value/first/second derivative
recurrences using arbitrary precision. Check them against mpmath special-function
derivatives at degrees128/64 and two arguments; maximum discrepancy1.102e-63.
Then reconstruct metric jets and scalar gradient/partial Hessian from the saved
coefficients, using the existing compact-coordinate chain rule.

Across the four selected fit/point combinations:

- Maximum metric-jet difference from production:2.665e-14.
- Maximum scalar-derivative difference:1.777e-15.
- Maximum induced r^4-frame operator change:2.640e-10, at the corner.
- 70/90-digit values agree after rounding to binary64.

The high-precision operator with reevaluated jets retains the original residuals
at approximately2.803e-6,8.856e-5,8.105e-5,1.483e-4. Spectral evaluation roundoff
does not explain their magnitude at these points.

## Source Geometry And Contractions

Separately reimplement Kerr connection, Riemann tensor, raised-index curvature,
scalar Hessian and generalized-delta contraction with mpmath scalar arithmetic.
Use the high-precision scalar recurrence above. This is the SAME source formula,
not an independent derivation from the action. Compare its Ricci source directly
to the cached Ricci targets at the three unique selected points.

| Point (x,u) | Maximum raw source correction | Maximum r^4-frame correction |
| --- | ---: | ---: |
| (.027,-.923) | 3.984e-20 | 2.873e-15 |
| (.683,-.923) | 3.469e-17 | 8.058e-16 |
| (.9995,-.997) | 2.286e-10 | 1.245e-9 |

70/90-digit source matrices agree after binary64 rounding. The background
covariant Kerr Ricci check drops below1.94e-82 at90 digits at the difficult
corner. Scalar PDE residual there is2.883e-15 for the fixed saved interpolant.
These are sampled diagnostics, not global error bounds.

## Decision

Operator arithmetic, spectral evaluation arithmetic and source-contraction
arithmetic corrections are all much smaller than the selected residuals. Their
maximum scaled magnitudes sum to roughly3.3e-9, compared with corner residuals
of order1e-4. This comparison does not include errors in fitted coefficients,
spectral truncation, collocation, inherited field equations or source formulas.

Do not spend more precision work here absent new evidence. Next cross-refine
radial degree at fixed angular26 using at least the r^4 and row-norm controls,
retain degree22 as a reference, and test fresh corner/outer points. If derivative
stability still fails, investigate regular-coordinate boundary equations rather
than treating a least-squares residual as a physical result.

## Reproduction

- `env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_spectral_precision_audit.py --verify`
- `env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_source_precision_audit.py --verify`

Reports and provenance are in `data/derived/sgb-spectral-precision-audit-v1/`
and `data/derived/sgb-source-precision-audit-v1/`. Replays use the shared numerical
tolerance comparator; tiny arbitrary-precision regression values are recorded
separately and are not certified merely by passing the replay tolerance.

No new physics, qualified rotating metric or ringdown inference.

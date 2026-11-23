# Operator Arithmetic Precision Audit

## Scope

Locate the worst r^4-frame residual in the fresh interior and corner sets for
angular degrees22 and26, radial18. Recompute the mixed Ricci directional action
using explicit mpmath matrix inversion and tensor contractions at70 and90
decimal digits. Use complex step1e-35, keeping the fitted field jets fixed at
their original binary64 values. Kerr metric and local metric-map expressions
are evaluated with high-precision arithmetic at the same binary64 coordinates.

The Ricci formula is reimplemented with arbitrary-precision scalar loops, but
shares tensor conventions and analytical metric expressions with production.
This isolates operator arithmetic; it is not independent field-equation
validation. The source remains the cached double-precision source, and field
jets are NOT reevaluated spectrally at high precision.

## Results

| Angular degree / set | Worst location (x,u) | Component | Scaled residual | Max scaled operator correction |
| --- | --- | --- | ---: | ---: |
| 22 / interior | (.683,-.923) | uu | 2.803e-6 | 8.057e-15 |
| 22 / corner | (.9995,-.997) | phiphi | 8.856e-5 | 1.784e-9 |
| 26 / interior | (.027,-.923) | phiphi | 8.105e-5 | 1.066e-11 |
| 26 / corner | (.9995,-.997) | ru | 1.483e-4 | 1.787e-9 |

The high-precision operator leaves these residuals essentially unchanged.
Largest raw operator correction is8.92e-11, at the horizon-axis corner.
70/90-digit actions agree after conversion to binary64; this is NOT a claim
of equality to70 decimal digits. Kerr vacuum residuals computed by the new
kernel fall from approximately2.84e-67 at70 digits to5.11e-86 at90 digits at
the difficult corner, providing a local background regression.

The localized residuals differ slightly from the original fit report because
the contractions are evaluated as operator@(basis@coefficients), rather than
(operator@basis)@coefficients. The degree26 corner difference is about4.75e-10,
also far smaller than the residual. Both original and audit reports are kept.

An initial implementation incorrectly used a callable initializer with
mpmath.matrix, producing a zero matrix and a singular-inverse error. This was
corrected to construct an explicit nested-list matrix before any result was
accepted. That failed run produced no accepted report; it was a coding error,
not evidence of a singular spacetime.

## Interpretation And Next

At the four selected points, cancellation in the tensor operator arithmetic
is not the dominant explanation of the residuals. This does NOT rule out
errors in spectral field-jet evaluation, source geometry/contractions, scalar
derivatives, or discretization. In particular the worsened degree26 interior
scaled maximum lies at the outer test radius x=.027, not only near the horizon.

Next audit the source arithmetic and the spectral derivative evaluation at
these saved points. Then cross-refine radial order at fixed angular26, keeping
the same residual norms and multiple weighting controls. All fits remain
unqualified; no metric, QNM, or new-physics claim.

## Reproduction

`env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_operator_precision_audit.py --verify`

Report with input/code hashes:
`data/derived/sgb-operator-precision-audit-v1/report.json`.
The shared replay comparator checks floats at atol1e-10,rtol1e-8, and checks
metadata/hashes exactly. Very small high-precision background numbers are thus
recorded diagnostics, not certified by the replay tolerance alone.

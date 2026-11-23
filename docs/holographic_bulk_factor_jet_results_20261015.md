# Finite factor-truncation jet and stress bounds

## Result

The separate factor experiment now propagates the stored matrix residual
enclosures through exact-arithmetic finite field jets and the quadratic
source stress, keeping every original nonnegative source weight.
All 32 scheduled cases completed: source48/64, Fourier24/32, four depths
and planar points (.3,.4),(0,0). Production still uses dense matrices.

Maximum absolute upper bounds across the sampled cases:

| Quantity | Upper bound |
| --- | ---: |
| Per-leg scalar field error | 1.39159672295e-13 |
| Per-leg gradient norm error | 8.64157235866e-13 |
| Original weighted source-stress Frobenius error | 5.53893713462e-12 |
| Original weighted scalar-square source error | 5.67339567577e-14 |

These are conditional exact-arithmetic FACTOR-TRUNCATION bounds, not bounds
on a rounded implementation, the continuum field, a metric or entropy.
The field/gradient maxima include zero-weight legs. No relative error or
whole-space conclusion follows from these absolute sampled bounds.

Primary report:
`data/derived/holographic-bulk-factor-jet-bound-v1/report.json`, SHA256
`35d959725aef90c3b9c3f4c44d862aa8b68ee4c5ba65ed6b891e798968d76653`.
It records 132 input hashes, eight norm/weight artifacts and 32 bound rows.
Session68948 completed exit0. It does not change the frozen spectral-factor
matrices, source state, production runner or any replica coefficient.

## Proof and scope

For exact stored coefficient vectors, use
`abs(c*(P-A*B)*d) <= norm(c)*norm(P-A*B)_F*norm(d)`.
This controls the field and x/y derivative terms; the separate Pz residual
and the `psi/(2*z)` contribution both enter the z derivative. Target matrix
norm upper bounds supply independent field and gradient majorants.

The stress bound keeps the gradient outer-product term, the gradient-square
trace and the scalar-mass term, with coefficients `1+sqrt(3)/2` and
`3*sqrt(3)/(8*z^2)` inside the overall sqrt(2). The bound includes the cross
terms and products of errors. Absolute per-leg errors are summed with the
original nonnegative weights, without relying on cancellation.

Outward-rounded positive arithmetic and explicit squared-norm accumulation
retain the same IEEE754/gradual-underflow assumptions as the matrix result,
including correctly rounded scalar division and square root. The target is
the exact algebra on constructed binary64 coefficient vectors, not their
unrounded transcendental definitions. Coefficient construction error,
reassociated BLAS products, reductions, final stress rounding, quadrature,
Green-function contraction and spatial integration errors remain excluded.

## Independent checks and retained limitations

Independent agent review found no blocker for these 32 cases:
`docs/holographic_bulk_factor_jet_review_20261015.md`, SHA256
`284435d2159abf2c47e128e9b4f294b74de91b19e73c16637df2cfc39420c9ae`.
This is not external specialist review or backend-adoption approval.

It found that extreme denominator overflow may saturate to a conservative
finite lower denominator, contrary to the original protocol's unconditional
rejection wording. None of the scheduled depths approaches that range.
Frozen inputs remain unchanged. The supplementary
`holographic_bulk_factor_jet_audit.checked_propagate` explicitly rejects
overflow in denominator intermediates before invoking the frozen routine.
Use this guard for future reuse, with finite binary64 norms/weights.

The audit exactly replayed all 32 rows and checked all eight stored weight
arrays against the original two-cap source grid. Source48 has 384 stored
zero weights; source64 has 512. Every zero position is unchanged. These
underflow zeros describe the frozen numerical source, not an assertion that
the continuous source vanishes there. Bound arithmetic adds conservative
subnormal slack to products with zero, but does not alter the source weights.

The audit's initial 96 rational coefficient-norm checks sampled first,
middle and last legs. Those positions happen to have zero weights at these
source orders. The checks remain valid arithmetic evidence, but do not test
the dominant weighted source. A separate supplementary oracle therefore
checked 96 MORE norms at strictly positive-weight legs, including the
largest-weight leg and its reflected counterpart. This is a read-only
coefficient view for verification, not a truncated state or field calculation.

Audit report SHA256:
`55310725c3423588f06ae98c17778d9840f61ddf26c5d4d577b0f0a8b9763a67`.
Positive-weight oracle report SHA256:
`6d8734beacb0c90d5ddb4d245efb85fed77b82d5188cfc222aabe4684d1cd786`.
Sessions62360 and91580 completed exit0. All 192 sampled norm inequalities
pass exact rational checks. This is not a full regeneration of all
coefficient rows; the report and norm arrays remain reproducible separately.

Nine new focused tests cover rational norm/sum bounds, a high-precision
bilinear/jet/stress calculation, source noncancellation and retained zeros,
batch invariance, the isolated psi/(2z) derivative term, depth overflow,
coefficient corruption and positive-leg selection.

Final combined run:79 focused tests passed in46.00s, optional local BLAS
enabled, no skips. JUnit evidence:
`data/derived/holographic-bulk-factor-jet-tests-v1/results.xml`.
This is not the full historical project suite. All owned sessions and the
independent review agent are terminal/closed.

## Next acceptance requirements

Continue the full dense crossed spatial study; do not silently switch its
backend. Before adopting factorization, bound rounded matrix-product
association and jet/stress arithmetic, test physical checkpoint agreement,
propagate error through actual Green contractions and compare whole-ring
timings including factor construction and caching. Preserve failures and
all source, angular, radial/polar, domain and cancellation controls.

The state dictionary, regulator/gauge ledger, published modular volume AND
surface calculation, matter feasibility, counterterms and independently
computed entropy comparison remain required. This result is numerical
error-control progress, not new physics or completion of those obligations.

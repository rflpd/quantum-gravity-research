# Independent finite factor-jet review, 2026-10-15

Disposition: no blocker found for the declared 32-case exact-arithmetic
factor-truncation experiment. This is not approval for field-backend adoption.
The parent owns execution and assessment of those cases and the separate full
spatial batch; neither was run for this review.

## Findings

1. Low severity, outside scheduled depths: the unconditional overflow-rejection
   claim in `holographic_bulk_factor_jet_protocol_20261015.md:26` is stronger
   than the implementation. At script line 55, `nextafter(+inf, -inf)` becomes
   the largest finite float. Thus intermediate overflow can survive the finite
   denominator check at lines 56-57. A lightweight reproduction,
   `stress_error(1e200, 0., 0., 0., 0.)`, returns finite bounds
   `(4e-323, 1e-323)` despite overflowing denominator construction. This does
   not establish an underestimated bound: the saturated denominator remains
   below the exact positive denominator. It does contradict the stated failure
   policy. Before general reuse, check intermediates or narrow that statement.
   None of the four scheduled depths approaches this condition.

2. Nonblocking coverage gaps: the four tests cover rational norm/sum checks,
   one high-precision bilinear/stress example, noncancellation and zero-weight
   acceptance, and coefficient batch invariance. They do not isolate the
   `psi/(2z)` contribution with a zero Pz residual; compare extracted coefficient
   arrays directly against evaluator arrays; assert unchanged zero-weight
   positions in saved artifacts; or exercise denominator overflow rejection.
   The zero-weight test at test line 61 only checks that the call succeeds.
   These are coverage limitations, not evidence that the scheduled bound fails.

## Mathematical checks

For exact real arithmetic on the stored binary64 vectors and matrices,
`|c R d| <= ||c||_2 ||R||_F ||d||_2`. This follows from Cauchy-Schwarz and
`||R||_2 <= ||R||_F`; it does not require rounded matrix multiplication to
reproduce the exact product. Script lines 74-85 apply this inequality to the
three coefficient pairs C0/D0, C1/D0, and C0/D1. The same construction using
target matrix norms bounds the unapproximated field and gradient.

Since `F = sqrt(z) psi`, the radial derivative is
`sqrt(z) (psi_z + psi/(2z))`. Both the target majorant and residual majorant
include this second term at line 81. Combining the three nonnegative component
bounds by an outward Euclidean norm is valid. Comparing script lines 95-103
with `holographic_bulk_exterior_fourier_ring.py:42` confirms the same density,
phase, real coefficient extraction, and derivative coefficient formulas.
The certificate is conditional on the constructed coefficient values, not on
their agreement with analytic coefficients or a separately reconstructed run.

Write the perturbed gradient as `g+h`, with `||g|| <= G` and `||h|| <= D`.
The outer-product change has Frobenius norm at most `(2G+D)D`, and the change
in squared gradient norm has absolute value at most the same quantity.
Because `||I_3||_F = sqrt(3)`, the gradient stress coefficient is
`1+sqrt(3)/2`. The field-square change is at most `(2F+E)E`, and its stress
coefficient is `3 sqrt(3)/(8 z^2)`. The overall factor is `sqrt(2)`.
These are exactly script lines 52-61 and protocol lines 28-35, and agree with
`holographic_bulk_heat_realspace.py:54`. The scalar-square sign is irrelevant
to its absolute error bound.

## Weights and arithmetic

The constructor inherits the original two-cap source weights via
`ContinuumCollar`, which tiles the original source-grid weights without
normalizing or filtering them. The runner saves `calc.weights` at line 129
and passes the same array to `propagate` at line 133. Validation permits
finite zero weights and rejects negative weights. Lines 88-89 multiply each
leg's absolute bound by its original weight and explicitly sum outward.
The triangle inequality therefore bounds the original weighted stress sum;
there is no reliance on cancellation or source compression.

An original underflow zero remains a zero in the stored weight array.
Outward multiplication of zero produces the smallest positive subnormal,
and subsequent outward addition can add further slack. This is conservative
enclosure arithmetic, not replacement or renormalization of the original
weights. Field and gradient maxima still range over all legs, including
zero-weight legs.

Under the declared binary64 round-to-nearest, gradual-underflow and elementary
operation assumptions, one upward `nextafter` encloses each nonnegative
product, addition, division and square root. Explicit squared-norm accumulation
also covers products that underflow to zero. Nonfinite upper results reject.
`propagate` and `row_norms` call the inherited rounding-mode guard; standalone
`stress_error` and `positive_sum` rely on the caller's arithmetic assumptions.

For the depth derivative, `nextafter(2*z, -inf)` is positive and at most exact
`2*z` at all scheduled depths, and the upward reciprocal is conservative.
For stress, the nested downward rounding at line 55 gives a positive lower
bound on exact `8*z*z`. Exact rational checks of both denominators and the
radial reciprocal passed at depths 0.4106592704278897, 0.8, 2.0, and
7.351557289164234. This review does not certify arbitrary non-binary64 inputs
to the public helper functions.

## Verification and scope

Ran only the focused test file, with bytecode and pytest cache writes disabled
and BLAS/OpenMP limited to one thread:

```text
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m pytest -q -p no:cacheprovider tests/test_holographic_bulk_factor_jet_bound.py
4 passed in 4.47s
```

Additional in-memory probes checked the four denominators using exact
`Fraction` arithmetic and reproduced the extreme-depth policy discrepancy.
No batch, factorization, full spatial run, or production backend was executed.
The reviewed files and frozen inputs were not edited.

The runner's two source orders, two Fourier orders, two planar points and
four inherited depths imply 32 rows, conditional on the expected prior report.
The runner validates inherited file/checkpoint hashes and hashes its own inputs
and output norm/weight artifacts. This review does not validate the parent's
pending output rows or independently recertify the inherited matrix artifacts.
Saved artifacts contain norm bounds and weights, not the full coefficient
vectors; reproduction of coefficients retains the stated construction scope.

The script's report scope and protocol correctly exclude coefficient
construction error, rounded BLAS association and evaluation, rounded field
reductions and stress evaluation, continuum/source quadrature, unsampled
points, Green-operator contraction and integration, and integrated metric
error. Small matrix-relative residuals do not imply relative field accuracy.
No state, matter, surface, entropy, physical checkpoint, or adoption obligation
is discharged by this review.

Reviewed input SHA-256 values:

```text
28b6d10a344c148ec83dd828d4806d6d46dabe22365e0f37025107efa5941804  scripts/holographic_bulk_factor_jet_bound.py
80b2400bc65176288a2edabcf61fd7d6a7f56f5d89d080df1e6e8c86c765f373  tests/test_holographic_bulk_factor_jet_bound.py
8a774af18f7bc638001abafcd2509d7a22da2a5041ca048f40dd4c1a4acf333a  docs/holographic_bulk_factor_jet_protocol_20261015.md
```

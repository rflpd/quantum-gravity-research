# Independent spectral factor review, 2026-10-15

## Findings

1. **Medium: relative-bound overflow escapes the certificate's finite-result checks.**
   `scripts/holographic_bulk_spectral_factor_bound.py:75` checks only whether
   the target lower bound is positive. The division, or its outward
   `nextafter`, can overflow despite finite residual and target norm bounds.
   A reproduced 1-by-1 example is `P=[[1e-160]], A=[[1e154]], B=[[1.]]`, all
   binary64. The residual upper bound is `1.000000000000001e154`, the target
   lower bound is `9.992530561600295e-161`, and the relative bound is infinity.
   This is a vacuous upper bound, not an underestimated absolute residual.
   However, `main` prints nonstandard JSON `Infinity` at line 109 and its
   final `write_json` call rejects it because the imported writer uses
   `allow_nan=False` (`holographic_bulk_cached_collar_integral.py:52`).
   That writer opens the report before serialization, so failure can leave
   a partial report. Recommended follow-up: explicitly reject nonfinite
   relative results or represent an unavailable finite relative bound with
   a documented status and null value, retaining the absolute certificate.
   Test both quotient overflow and outward-step overflow. This blocks a
   general claim that every returned certificate obeys the advertised
   no-overflow contract; it is not evidence of a failure in the parent's
   sixteen selected matrices.

2. **Low: exact-oracle regression coverage does not exercise several claimed
   norm edge cases.** `tests/test_holographic_bulk_spectral_factor_bound.py:29`
   checks a mixed norm dominated by `1e140`; the subnormal test at line 36
   checks a residual, while the zero certificate assertion checks only the
   null relative result. There is no direct exact-sum assertion for the norm
   of an all-zero or all-subnormal matrix, no nonzero target with zero norm
   lower bound, no relative-bound rational comparison, and no norm-overflow
   rejection test. Add focused cases for these, signed underflow/cancellation,
   and the relative-overflow example above. The proof below supports the
   current recurrences; missing tests are a regression risk, not evidence
   that these absolute bounds are wrong.

No mathematical blocker was found for the finite absolute residual
enclosures under the stated arithmetic assumptions. No parent certificate
outputs were audited, and this review does not authorize production adoption.

## Proof assessment

Interpret every stored array entry as its exact binary64 rational value.
For a finite correctly rounded operation result `r`, its predecessor and
successor enclose the exact real operation result. This remains true at a
tie and when a nonzero exact result rounds to signed zero, provided gradual
underflow holds. Expanding an already exact result is conservative.

For each rank index, the expanded multiplication encloses the exact
`A[i,k]*B[k,j]`. Starting from exact zero, addition is monotone in each
operand. Adding lower endpoints and expanding downward therefore remains
a lower bound for the exact partial sum; the upper recurrence is analogous.
Induction proves that lines 35-38 enclose the exact stored-factor product,
without assuming anything about SVD accuracy or orthogonality. Subtraction
reverses endpoint order, so expanding `P-upper` downward and `P-lower`
upward gives the desired exact residual enclosure at lines 39-40.
The zero-rank case starts and ends with a zero product interval and still
encloses P. Nonfinite endpoints are rejected; no accepted finite residual
relies on recovering information from an overflowing intermediate sum.

For the Frobenius norm, each exact square is nonnegative. Clamping its
expanded lower endpoint to zero preserves a valid lower bound, including
when the square underflows to zero. The same reasoning applies after each
rowwise and then inter-row addition. These two explicit accumulation stages
enclose the exact sum of squares; no BLAS reduction error model is needed.
Square root is monotone on nonnegative reals. Correct rounding followed by
outward expansion and a zero clamp on the lower endpoint therefore encloses
the exact norm. Rejection of a nonfinite upper result is conservative.

For finite endpoints, absolute value is exact on binary64 and `maximum`
selects an operand. Thus `E=max(abs(L),abs(U))` bounds every absolute residual
entry exactly; the upper Frobenius norm of E bounds the residual Frobenius
norm. It also bounds the induced Euclidean operator norm, though this does
not by itself certify a field or response. If the target norm lower bound
is positive, monotonicity of positive division plus outward rounding proves
the relative bound, subject to the overflow reporting issue above.
The maximum entry bound is likewise valid without a separate rounding step.

Zero and underflow are conservative but potentially very loose. On this
runtime, both `norm_interval([[0.]])` and the norm interval of the smallest
positive binary64 have endpoints `(0., 3.8499310870764165e-162)`.
Repeated outward expansions create a positive sum-of-squares upper bound
even for exact zeros. A nonzero matrix can consequently have a zero norm
lower bound and a null relative certificate. Null means no certified finite
relative result, not that the target matrix must be zero. Direct squaring
can also overflow for a representable norm (for example `[[1e200]]`);
rejection is safe but limits the routine's usable dynamic range.

## Assumptions and scope

The argument requires binary64 round-to-nearest multiplication, addition,
subtraction, square root, and the scalar division used for the relative
bound, together with correct `nextafter` adjacency and gradual underflow.
Division should be included explicitly in the report's assumption string
at line 113. The Linux `fegetround()==0` check and scalar subnormal probe
are sanity checks, not proofs of NumPy vector-kernel behavior, correctly
rounded square roots, or all processor modes. The protocol correctly states
this conditional status. No process rounding mode was changed in this review.

The certificate concerns the saved P/Pz arrays and the exact real product
of the saved A/B entries. Rounded SVD construction is harmless to this
claim because it only chooses the stored factors. Singular tails are
diagnostics, not independent certified error bounds. Matrix construction,
exponentials, normalization, and quadrature errors lie outside the claim.
Inspection of `ExteriorFourierRing.multipliers` confirms that source arrays
do not enter P/Pz; this does not certify a source integral or state.

The protocol correctly excludes continuum, physical-state, and gravitational
response certification. Four depths at two Fourier orders establish neither
a uniform depth bound nor a convergence bound. Separately approximating Pz
does not establish that it is the derivative of any interpolated factorized
P. For later field propagation, a finite bilinear contraction obeys
`|c (P-AB) d| <= ||c||_2 ||P-AB||_F ||d||_2` for exact c and d. Applying this
requires certified contraction-vector norms and their own rounding errors.
In the actual jets, P contributes to the field, x/y derivatives, and the
`psi/(2*z)` term of the z derivative; Pz contributes separately to the z
derivative. The phase factors, momentum factors, quadrature weights,
`sqrt(z)`, reductions, and changed matrix-product association all need
accounting. A small relative matrix residual does not imply small relative
field error near cancellation.

Both physical legs and all derivative components must then be propagated
through the original positive source weights and quadratic stress. Bilinear
errors include cross terms and the product of perturbations. The actual
Green-function contractions, geometry and integration weights, spatial
tails, source errors, and momentum/collar discretization errors require
their own controls. Physical checkpoint comparisons and whole-ring timing
are additional adoption gates, not consequences of these certificates.
The current dense production backend and frozen spatial evidence remain
outside this review's authorized changes.

## Verification and reviewed versions

Ran only the focused test file with bytecode/cache writes disabled and
BLAS/OpenMP threads limited to one: **5 passed in 0.61 seconds**.
Additional in-memory 1-by-1 Fraction checks passed for zero/subnormal norm
bounds and positive/negative half-subnormal products, exact cancellation,
and a subnormal residual. The relative-overflow example was reproduced.
No matrix-certificate batch, SVD experiment, or spatial calculation was run.
Only this review document was created; module, tests, and protocol were not
edited. The workspace is not a Git checkout, so no Git diff was available.

Reviewed SHA-256 digests:

- Module: `6ebfb79e993c383e91298b3c9469162e7f41a3c48fb5b2181b53d7879fb96a91`
- Tests: `6bd8602934db5ea505183ac4b0e9ced2f56c5e6360f2521252577ea730ede3db`
- Protocol: `37e1db5e31fc7f2ddc959a9018a5cc5d9ae257c4f14d9e05451a2c0b591ce637`

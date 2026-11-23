# Post-run domain and saved-rank follow-up

Date: 2026-10-24. This follow-up was specified AFTER the first pilot returned
exit2, before running the supplemental audit. Original report SHA256:
`9e8bc92187ab86f1ca97222e0d78e81af44a8bc8bc1136ca2cf2154a08c77056`.
Do not alter the original protocol, script, arrays, argument or report.

The original all-positive binary64 source-weight gate failed. Saved arrays
have zero weights at source orders48,64,96 (192,256,384 entries respectively),
with no negative weights. The first inspection found source-time and compact
support bounds satisfied. All other original gates passed. The strict
original gate and overall FAIL remain part of the record.

The supplement will separate the individual domain checks, identify the
temporal nodes responsible for zero weights, and reevaluate their analytic
weight formula at 80 decimal digits using the same binary64 quadrature
nodes and weights as inputs. Report the maximum log weight and omitted
mass. With all spatial z>=0.18, K<=0.18^(-3/2)/sqrt(2pi); therefore the
spectral norm of the positive omitted Gram contribution is bounded, for
those fixed nodes and exact weights, by 3 Kmax^2 times their total mass.
The evaluated 80-digit bound is a high-precision estimate, not an
outward-rounded enclosure or a full quadrature error bound.

For each of the 28 saved kernel matrices, choose three linearly independent
rows with strictly positive stored weights. Row selection may use floating
arithmetic, but compute the 3x3 determinant exactly over Fraction values
representing the stored binary64 kernels. A nonzero rational determinant
is an exact rank-three witness for that stored rectangular kernel matrix.
Positive stored weights then give a positive-definite exact weighted Gram
matrix constructed from those stored numbers. This is a finite-data
certificate, not a certificate of the true kernels or the continuum limit.

Check original file receipts, retain witness row indices and rational
determinants, and save a separate supplemental JSON report and receipt.
No new gate retroactively converts the original report into a passing run.

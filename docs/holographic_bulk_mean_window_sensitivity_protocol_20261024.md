# Finite-window omission sensitivity from retained fields

2026-10-24, frozen before evaluating these variants. Reuse only the L48,
radial-order12 stress arrays from rect-v2; do not compute new fields. Require
the original run and product-integration controls/results to pass their
declared checks, with input and array hashes unchanged.

Evaluate the same raw opposite-cap functional with the reviewed polynomial
radial rule at (Z,inner radius,outer radius): (4,4,6), (3.2,4,6),
(1.6,4,6), (4,3,5), (4,2,4). All radial cutoffs are existing panel endpoints.
Use each rule's principal submatrix for its retained complete panels. For
every case form the moment from those same panels and apply the specified
smooth spatial window before its Fourier transform. Recompute both interior
and boundary pieces; never subtract the interior tail alone. Keep padding
periods32/64 at fixed spatial mesh. The largest window reproduces the saved
product result and the original boundary pieces within normalized1e-10.

Record signed and absolute changes from (4,4,6), changes in each piece,
and cancellation ratios. Require finite values, real boundary sums by the
original absolute-normalized1e-10 rule, baseline replay and unchanged hashes.
No numerical smallness criterion is imposed on the omitted-window effects:
their measured size determines which unresolved error needs attention.

These are inward truncations within the existing finite field sample.
Their differences cannot bound the uncomputed region beyond Z=4 or r=6,
and a plateau cannot prove convergence. The scalar period, field bandwidth,
source quadrature and preparation regulators remain fixed. The diagnostic
does not construct a globally conserved windowed source or physical entropy.

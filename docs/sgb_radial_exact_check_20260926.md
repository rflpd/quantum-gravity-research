# Exact Radial Product Checks

Degree22 and30 each pass checks on the same16 prescribed scalar rows
used for the degree26 audit. Both complete audit replays pass with exact
report equality, including product fingerprints and source/input hashes.

## Method

Finite binary64 operands are exact dyadic rationals. Convert each stored
map entry into a Python integer with a shared power-of-two denominator;
do the same for each expanded operator row. Every conversion is checked
by an exact integer identity. NumPy object-array dot products then sum
Python arbitrary-precision integer products without floating-point rounding.

All columns in each prescribed product row are checked against this exact
reference. Three columns (first, middle, last) per row are also computed
with the original mpmath fsum formulation at80 and100 digits. The allowed
relative discrepancy for these cross-checks is10^(-digits+10).

At100 digits, propagate exact products through the saved physical scales,
component weights and column normalization to compare emitted binary64
solver entries. Column norms are the stored extended values, not an
independent arbitrary-precision recalculation of the full matrix norm.

## Results

| Degree | Max product error | Max normalized-entry error | Max unit-vector action bound |
| --- | --- | --- | --- |
| 22 | 5.378153887e-20 | 2.148227771e-17 | 1.526471932e-16 |
| 30 | 5.373352011e-20 | 2.179647452e-17 | 2.028769545e-16 |

Entry errors use abs(actual-reference)/(1+abs(reference)), as in the
earlier product gate. Both product and normalized-entry gates are1e-12.
The last column is the Euclidean norm of the normalized row error: a
bound on its action on any unit Euclidean solver vector, not a physical
residual bound for the eventual solution.

The prior degree26 action test used an existing frozen fitted vector.
There is no corresponding fit yet at22/30. This prefit entry check does
not replace the physical scaled-action gate1e-9; test actual fitted vectors
after solving, including source subtraction and normalization effects.

## Artifacts And Reproduction

Script: `scripts/sgb_radial_exact_check.py`.
Reports: `data/derived/sgb-split-radial-design-v1/degree-{22,30}/exact-check.json`.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_radial_exact_check.py --n 22 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_radial_exact_check.py --n 30 --verify
```

These are exact products of the stored binary64 operands, not exact
continuum differential operators. Coverage remains16 rows, not full-matrix
accuracy certification. No fit, resolution convergence, qualified metric
or new physics was established. Next fit/recover/replay both resolutions,
audit their physical scaled actions, and evaluate fresh native probes.

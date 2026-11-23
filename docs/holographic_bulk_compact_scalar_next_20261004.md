# Next Compact Scalar Endpoint Test

October 4, 2026. Proposed next derivation, NOT an accepted theorem or an
executed numerical result. It addresses the exact remaining gap in the
[paired-fold review](holographic_bulk_compact_pair_review_20261004.md),
under the unchanged full reconstruction goal.

## Candidate Uniform Jet Argument

On a bounded plane boundary chart at either initial cap bank, let
external source j(s,b) be smooth compact with s>=s0>0. Write

```text
P_j(z,e,x)/z^3 = integral j(s,b)
                 /[z^2+(x-b)^2-(s+i e)^2]^3 ds db,
R=sqrt(z^2+(x-b)^2).
```

The opposite bank reverses the sign of e. There are two useful regions:

1. R<s0/2: the denominator is uniformly separated from zero for small e.
   Differentiate directly in z^2,e,x; the potentially nonsmooth square
   root is unnecessary in this region.
2. R>s0/3 on a bounded chart: factor the denominator as
   `(R-s-i e)^3(R+s+i e)^3`. The second factor is bounded away from zero.
   Treat the first factor as a one-dimensional Cauchy boundary value
   acting on the smooth compact amplitude `j/(R+s+i e)^3`.
   Integration by parts in s should move higher powers to smooth test
   derivatives. Establish uniform finite-jet bounds before e->0, with
   explicit dependence on finitely many source seminorms.

Use a smooth partition in R^2 to combine the regions; for the second
region R and its z^2,x derivatives are uniformly smooth. Integrate b on
its fixed compact support. The intended conclusion is uniformly bounded
finite jets of P_j/z^3 in z^2,e,x near both banks. This must be proved,
not inferred from pointwise convergence or an unqualified finite grid.

If proved, convert to the actual Rindler cap with its exact coordinates
and weights. In the source-free angular collar both H[F] and H[P_j]
should be O(r^-3) in orthonormal frames. Their product with the cap volume
would then have an integrable r^-5 tail. Separately control transverse
infinity uniformly in eta, and interior boundary values after external
smearing. Elsewhere the already positive angular separation applies.

## Required Challenges

- Make the Cauchy-transform uniformity statement precise for e-dependent
  amplitudes and all derivatives actually needed by H, rather than citing
  a fixed-amplitude distributional limit.
- Check bank signs and the conformal-coordinate displacement. Do not
  replace a Wightman scalar by q_A or use finite-width causal support.
- Keep this compact-source result separate from the original modular
  weighting and expanding/infinite external support.
- Even a successful endpoint bound only closes eta removal for the
  ordered Lorentz-first functional. The original six-dimensional common
  cutoff limit needs a uniform integrated radial remainder or a physical
  contour prescription that demonstrably selects that order.
- The radial numerical face remains unqualified. A source-adapted rule,
  akin to the successful initial-face polar change, is preferable to
  reporting its apparent convergence as proof.

Do not erase the finite-width diagonal-regulator counterexample, surface
or matter terms, state-map requirements or any original completion gate.

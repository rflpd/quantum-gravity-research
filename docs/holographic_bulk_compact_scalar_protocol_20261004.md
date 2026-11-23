# Compact Scalar Endpoint Controls

October 4, 2026. This tests the proposed uniform endpoint argument in
[the next-step note](holographic_bulk_compact_scalar_next_20261004.md),
not a new state or a modification of the fixed fundamental scalar.
The dimension-three scalar is the auxiliary/composite source leg.

Use the frozen compact plane source j(s,b)=bump((s-1)/.3)bump((b-2)/.3),
with support s in(.7,1.3), b in(1.7,2.3). On either cap bank write

```text
P(z,e,x)=z^3 Phi(u,e,x), u=z^2,
Phi=integral j(s,b)/[u+(x-b)^2-(s+i e)^2]^3 ds db.
```

The lower Euclidean bank uses e>0; at e=0 retain the chosen bank.
At fixed u,e,x the exact advanced response is `-2 Im P` on the lower
bank, not the Wightman field itself. No finite-width one-sided truncation
is introduced. Test that relation against the independently implemented
future-root response at e=0.

## Stable Representation

For R=sqrt(u+(x-b)^2)>0 split the rational kernel into poles at +/-R.
Move higher pole powers onto compact smooth source derivatives by
integration by parts. A Cauchy integral uses constant subtraction and an
exact logarithmic integral; split its numerical intervals around the pole
and finite width. Keep the two logarithms separately with the selected
bank. Near R=0 use the unsplit, nonsingular original denominator rather
than subtracting large cancelling partial fractions.

Compute finite u/e/x jets analytically, including second derivatives.
Check the Euclidean scalar equation after dividing by z^3:
`Phi_ee+12 Phi_u+4u Phi_uu+Phi_xx=0`.
These are mathematical controls of the auxiliary leg, not measured fields.

## Frozen Gates

1. Verify rational pole coefficients and derivative recursion independently.
2. Compare partial fractions with high-precision integration of the
   UNSPLIT kernel and its u/e derivatives at finite positive widths.
   Require relative1e-8 on nonzero test components.
3. Check both banks, the exact advanced discontinuity and the normalized
   scalar-equation residual at1e-8 or better, with independent source and
   Cauchy-panel refinements at1e-6 or better.
4. Evaluate u down to0 and width down to0 for a declared compact set of
   points. Save the actual field/jet values and cutoff changes. Bounded
   numerical samples alone do not prove a uniform seminorm estimate.
5. Preserve coarse failures, source quadrature errors and branch errors.
   No fitted target normalization or relaxed physics gate is allowed.

The independent review must supply or reject the uniform finite-jet
proof, its conformal conversion and transverse/infinite-depth bounds.
Even success only closes eta removal for the ordered compact functional,
not the original six-dimensional common-limit or actual modular integral,
surface term, same-order matter/entropy sum, state map or new physics.

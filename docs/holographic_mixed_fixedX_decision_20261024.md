# Fixed-X matching decision after the covariance calculation

2026-10-24. This is conditional accounting and a feasibility gate, not a
computed complete entropy. It preserves the original reconstruction goal.

The [area covariance result](holographic_mixed_area_covariance_results_20261024.md)
resolves one explicit pitfall: the p^2G quadratic area of the mean metric
cannot stand in for the expected area of the affine state. The separately
derived between-endpoint covariance cancels that piece. It does not
construct the full physical observable or evaluate endpoint fluctuations.

## What the probability expansion can actually simplify

Suppose a common regulated subregion algebra, fixed relational cut X0,
state-independent geometric entropy operator L_X(G), and a generalized
entropy formula have been constructed at the order in question. The
operator can include local entropy counterterms with fixed couplings.
Let sigma_G be the reference density matrix and d_G the difference of
the two endpoint reduced states on this SAME algebra. Then, at finite
regulator with faithful reference,

```
sigma_p,G=sigma_G+p d_G,
S_alg(sigma_p,G)=S_alg(sigma_G)+p Tr(d_G K_G)-p^2 Q_alg(G)+o(p^2),
Q_alg(G)=(1/2) integral_0^infinity Tr(d_G R_s d_G R_s) ds,
R_s=(sigma_G+sI)^(-1).
```

Tr(sigma_p,G L_X(G)) is affine in p. Therefore it contributes no p^2
term at fixed X, regardless of unknown endpoint values. This statement
depends on common state/operator domains and any continuum limit. It is
not a proof that the finite-regulator density matrices or relational
operator just posited have already been built for quantum gravity.

When the perturbative expansion and the state/shape derivatives exist,
write Q_alg=Q_alg,0+G Q_alg,1+..., and retain the previously calculated
conditional shape coefficient C_shape. If this algebra entropy and L_X
exhaust the generalized entropy at the required order, the boundary
relative-entropy coefficient must obey

```
Q_boundary,1 = Q_alg,1 - C_shape.                         (1)
```

The sign follows because fixed-reference modular energy is affine,
so the p^2 coefficient of boundary entropy is -Q_boundary; the displaced
surface adds +G p^2 C_shape. Equation(1) is a consistency equation to
test with independently calculated inputs, NOT a way to manufacture the
missing bulk number from a desired boundary answer. Neither side's
complete order-G coefficient has been independently evaluated here.
Using the preceding C_shape in this equation also requires checking that
its force is the full leading state-dependent shape force in that common
algebra. If the completion supplies another leading force, recompute the
joint stationary surface; it cannot be silently placed only in a fixed-X
remainder. The fixed-X covariance calculation does not settle that issue.

If only a scalar matter algebra has been constructed and additional
gravitational/edge or nonlocal entropy remains outside it, introduce its
uncomputed p^2G coefficient C_extra. The correct conditional accounting is

```
Q_boundary,1 = Q_scalar,1 - C_extra - C_shape.             (2)
```

C_extra is a ledger placeholder, not an independently additive entropy
of a tensor factor known to exist. Gravity may require a center and
nonfactorizing algebra; neither additive factorization nor C_extra=0 is
licensed by this notation. Fixed local operator counterterms belong in
L_X, not both in L_X and C_extra. A state-dependent cut or regulator needs
its explicit transport terms before applying either equation. No appeal
to a leading-order JLMS identity establishes these next-order premises.

## Required physical input, already identified but still missing

The October1 [state argument](holographic_bulk_state_argument_20261001.md)
already derives the derivative of the BKM coefficient. For
sigma_G=sigma+G r and d_G=d+G d1 it is

```
Q_alg,1 = integral_0^infinity ds {
    Tr(d1 R_s d R_s) - Tr(r R_s d R_s d R_s) },
R_s=(sigma+sI)^(-1).
```

Both reference and tangent changes are required, with a common algebra,
gauge/dressing, normalization and regulator. The finite-matrix checks
were done on October1; repeating them would not supply the physical r
and d1. The leading coherent stress, first mean metric, null force and
area covariance are insufficient to determine those operators.

The alternate boundary interface in
[the interacting four-leg note](holographic_mixed_wavepacket_orderG_20261024.md)
requires the complete connected four-point correction and its
normalization derivative. Fixed physical dimension/unit two-point
normalization sets Z1=0 in that branch. This does not change the separate
fixed-bare-mass static benchmark. All exchange channels, regular/contact
completion and the specified SK ordering are needed. Free Wick
factorization does not reduce the connected interacting four-leg object
to two independent propagator products.

## Next action and refusal to substitute easier results

1. Make the common interacting algebra/operator identification concrete
   enough to assign r,d1 and gravitational/edge terms, or exhibit the
   precise obstruction. Start from a shared perturbative constrained
   action and contour, retaining angular fluctuations; axisymmetry of
   the mean wavepacket does not make the full fluctuation operator
   axisymmetric. Do not replace this step with another mean-field saddle.
2. Independently challenge that construction and its regulator before
   an interacting entropy integration. The present analytic reviewer
   approved only the bounded covariance calculation, not this next step.
3. Keep the published pure double-trace volume AND surface benchmark
   separate from the affine mixture. The pure/mixed state-map obstruction
   and noncausal Euclidean-TT-kernel issue remain; neither was repaired by
   the covariance identity. Resolve the actual contour/boundary/surface
   completion before restarting expensive selected-diagram production.
4. Compare an unfitted full bulk coefficient only after these inputs and
   the remaining local/gravitational ledger have independent support.
   Preserve a negative feasibility result if a required construction
   fails. Do not infer a missing term from the replica residual.

The numerical pilot is complete; the quantum-gravity reconstruction is
not. No finite-G entropy differentiability theorem, full gravitational
area operator, experimental evidence or novelty was established.

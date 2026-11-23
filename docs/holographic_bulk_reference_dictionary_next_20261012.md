# Decisive gate: which reference is varied?

Continue the full reconstruction goal, not merely the heat-regulator toy
model. The heat-wall calculations supplied finite source-supported stress
and compatible global initial constraints. They do not determine which
metric-dependent reference and state are appropriate to the target entropy.

## A distinction that changes the next action

For a finite Gaussian field with precision K(g), covariance C=K^-1,
quadratic source A(g), and c-number subtraction r(g), the source action is
lambda(q^T A q-r)/sqrt(2). Exactly,

```
log Z(g,lambda)-log Z(g,0)
 = -.5 logdet[K+sqrt(2)*lambda*A] + .5 logdet K + lambda*r/sqrt(2)
partial_lambda log Z|0 = -[Tr(AC)-r]/sqrt(2)
partial_lambda C_lambda|0 = -sqrt(2)*C A C.
```

If r(g)=Tr[A(g)C(g)] for the whole varied family, the first-order source
coefficient vanishes identically for every g. Its complete mixed metric
derivative therefore vanishes. If r is frozen at the preparation background,
the mixed derivative instead is -Tr[(delta A)C+A delta C]/sqrt(2), generally
nonzero. Both prescriptions yield identical normalized covariance responses
at fixed g. Canonical bulk stress from that response can remain nonzero.

Thus matching scalar covariance and its canonical stress cannot by itself
identify the complete gravitational action derivative. Nor can a numerical
PDE solution select between these prescriptions. This is not a claim that
the physical gravitational response vanishes or that any prior local PDE
identity was false. A full-geometry vacuum subtraction is a different
functional choice, potentially nonlocal in the metric, not automatically an
allowed local renormalization counterterm.

## Required next work

1. Return to the published state's definition and the frozen preparation/
   normalization dictionary. Tabulate what is held fixed under bulk metric,
   induced boundary metric, source, embedding and replica variations.
   Distinguish the normalized observable insertion, state norm, gravitational
   effective action and vacuum-subtracted entropy. These are not interchangeable.
2. Specify the reference as one of: fixed preparation background, a family
   depending only on boundary data, full varied bulk vacuum, or a local
   geometric singular subtraction plus declared finite terms. Matching their
   value at AdS is not matching their functional derivative. Do not choose
   whichever gives a preferred nonzero answer.
3. Derive the actual operator/reference variations for the chosen physical
   dictionary with heat, wall and independent radial contact regulators.
   Retain both heat legs, momentum/normal variation and measure. Check the
   tangential Ward identity and separately normal/Weyl terms. If the source
   prescription differs from the published state, prove the map or record
   the obstruction before physical transfer.
4. Only then match the complete boundary tensor to B=(delta tr p-p)/
   (16*pi*G*zeta), solve the permitted global regularity problem and return
   to modular/QES and the full same-order entropy ledger. The analytic
   heat-regulated initial tensor is available but not yet physically selected.

## Existing checks and literature

The original matrix diagnostic was degenerate and remains failed. A
separate constant-mode perturbation makes the fixed-reference target
nonzero and verifies this distinction without changing any original gate.
These are finite matrix checks of the exact identity, not AdS state matching.

Independent internal analytic review confirmed the reference identity.
For the distinction between state normal ordering and local covariant
composite renormalization, a relevant primary starting point is
[Hollands and Wald, Local Wick Polynomials and Time Ordered Products
(2001)](https://arxiv.org/abs/gr-qc/0103074). Its local covariant construction
has finite renormalization freedom under stated axioms. Its curved-spacetime
results are not automatically a theorem for this Euclidean finite wall and
its mixed boundary condition; those hypotheses need a separate audit.

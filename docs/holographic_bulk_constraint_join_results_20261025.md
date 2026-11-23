# Direct constraint/join result, 25 October 2026

The bounded calculation obtained an explicit fixed-source Euclidean
constraint coefficient and a provably nonzero Ward row at the join of
the regular/excess windows. It did not compute the physical entropy
correction or find a failure of general relativity.

The [argument, CJ1--12](holographic_bulk_constraint_join_argument_20261025.md)
has two completed internal challenges:
[Euclidean action and source normalization](holographic_bulk_euclidean_constraint_join_review_20261025.md)
and [Green kernel, domain and join limit](holographic_bulk_constraint_green_join_review_20261025.md).
Both record the final parent hash
`f926ce10081a632c5f2351e7388f2f3c4ff1f4026a746aa919ceedc8dfd4499a`.
These are agent reviews, not external peer review or a novelty assessment.

## What was established

For the complete Poincare H2 slice, lapse N=1/z and
G=(-Delta+2)^-1, the weighted inverse has the explicit kernel

```text
H(q,p)=(G N G)(q,p)
      =-(N(q)+N(p))(cosh(d)-1)Q1'(cosh(d))/(8pi),
H(q,q)=N(q)/(8pi).
```

The regular/excess ordered overlap is spatially nonlocal. Its first
small-window coefficient has weight `[v_+(p)-v_+(q)]_+`, where
`v_+=(a^2-x^2-z^2)_+/(2a)`. CJ7 gives the full scalar density including
both trace couplings and the original half-vertex factors. For the
actual fixed reflected source its spatial integral is absolutely
convergent. Reflection sets the vector coefficient at this order to
zero only after the complete source is assembled.

More directly useful for the physical matching, multiplying the actual
conserved source by the excess window produces

```text
W_n[chi_X K]/delta -> v_+ rho_0 delta'(y).
```

The coefficient is nonzero for the original source. A compact proper
normal gauge test pairs with it to give
`integral chi(q)[v_+ rho_0]^2 dSigma > 0`. Thus the isolated windowed
constraint saddle cannot be used as the full physical metric response.
Its missing join response is an explicit term to carry through the
charged, source and interface equations. The regular window has the
opposite Ward row; the unwindowed sum cancels it. This is not a nonzero
proof for the complete physical residual or even the integrated CJ7.

## Numerical scope and reproducibility

The [protocol](holographic_bulk_constraint_join_protocol_20261025.md)
was written before the saved-array postprocess. The
[diagnostic script](../scripts/holographic_bulk_constraint_join_diagnostic.py)
reused three existing, hash-verified scalar jets without generating
new source data. Its
[frozen receipt](../data/derived/holographic-bulk-constraint-join-20261025/diagnostic-v1.json)
passes 18 algebra, input-integrity and point-evaluation checks.

The two ordered point densities per kappa are
`-4.934555680390847e-11` and `-1.740520856086043e-11`, with respect to
`dSigma_q dSigma_p`. Existing high/reference methods agree to less than
`3.23e-8` relative difference. This is method agreement on the same
128 ket centers plus reflected bra, not a continuum error certificate,
source-center convergence, an integrated sign, or a physical entropy.
The Ward-row nonzero proof does not depend on these numerical samples.

## Remaining physical task

1. Retain the explicit Ward row in the full original-action charged,
   gauge, source and face matching; EJ17 specifies the remaining
   effective charged block. Derive its source-contracted completion
   without duplicating constraint or preparation contributions.
2. Prove GJ17 weighted continuity for the genuinely transported alpha
   source. Fixed-alpha bounds alone do not allow the source parameters
   to be reset or the transported-source limit to be assumed.
3. Perform the prescribed continuation first, then the alpha-to-one
   limit, keeping both joins and the separate preparation contribution.
   The Euclidean derivative computed here is not that physical limit.
4. Compare the completed volume plus RT result with the published
   selected exchange in the same state before tackling missing matter.

The full goal remains ACTIVE and incomplete. No new source campaign
is justified by the two samples alone. The next bounded calculation
should target the explicit join completion, not repeat a generic
existence test or the older source/shape benchmarks.

The [integrity receipt](../data/derived/holographic-bulk-constraint-join-audit-20261025/report-v1.json)
binds the argument, reviews, diagnostic and previous audit lineage.
Hashes establish documentary integrity, not correctness of physics.

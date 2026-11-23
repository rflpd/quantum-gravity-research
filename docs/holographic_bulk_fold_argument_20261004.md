# Finite Original-Rindler Double Fold

October 4, 2026. This implements identity (15) of the frozen
[global review](holographic_bulk_global_review_20261004.md), within the
explicit finite domains and regulators of the
[protocol](holographic_bulk_fold_protocol_20261004.md). The active full
reconstruction goal and its completion criteria remain unchanged.

## Exact Finite Identity

Let x belong to the Lorentzian finite region D, y to the Euclidean cap E,
with y's analytic Lorentz time t_y=-i tau. The full mixed TT covariance
is U(x,y); neither it nor its projector is replaced by homogeneous modes.
Let F be the fixed actual compact-cylinder-source solution and c the
regulated scalar commutator to the fixed boundary point. At separated
complex cap times U is smooth and TT in both variables. Thus

```text
V = integral_D dV_x integral_E dV_y
      H[c](x) : U(x,y) : H[F](y)
  = sum_(a in faces(D), b in faces(E))
      integral_a dSigma_m integral_b dSigma_n
      partial_l c(x) U^(ml,nk)(x,y) partial_k F(y).
```

There are 36 ordered face pairs. This follows from applying
`U:H[f]=div(U grad f)` separately at the two vertices, with trace and
divergence zero. Finite volumes and nonzero contour separation justify
Fubini here. This argument makes no assertion about subsequently
removing regulators or exhausting these regions.

In Rindler coordinates volume density is r. Upper faces have positive
Stokes sign and lower faces negative sign. For cap time,
`partial_t=i partial_tau`, so its directed flux is i times the Lorentz
time component. The normalized cap volume is written in d tau; no
canonical32piG, source sign, symmetry factor or operator normalization
is included in the reported V. Those must be reinstated in the complete
diagram rather than inferred from this control's number.

## Independent Numerical Contractions

The direct route integrates both Hessians in six dimensions. The face
route uses scalar gradients in four dimensions. Neither is defined from
the other's value. For face direction m, symmetrize the tensor
`(delta_m^a partial_b f+delta_m^b partial_a f)/2` before raising indices.
Its contraction with a symmetric tensor is precisely the directed flux.

For contravariant symmetric tensors A,B and raw invariant derivatives
p=d_x Z, q=d_y Z, M=d_x d_y Z, define
`ta=A:g_x`, `tb=B:g_y`, `pa=p.A.p`, `qb=q.B.q`.
The five raw structures contract to

```text
[ta*tb, pa*qb, 2 A^ij M_ia M_jb B^ab,
 ta*qb+tb*pa, 4 (A.p)^i M_ia (B.q)^a].
```

All five are retained: face tensors are not generally traceless. Explicit
six-component tensor contractions independently check the collapsed form.
The complete closed scalar generating function and its derivatives are
the previously qualified global ones. Source jets and scalar-commutator
jets use the frozen helpers, including both source reflections.

Separate spatial and cap-time quadrature refinements distinguish an
accidental volume/face agreement from convergence. Failed coarse rules,
the effect of dropping each time-face set, and a wrong cap-Wick-factor
branch are recorded, without fitting to the equality.

## Regulator Diagnostic and Claim Ceiling

The [adversarial boundary challenge](holographic_bulk_boundary_challenge_20261004.md)
derives a truncated scalar contact factor

```text
rho(kappa)=1-3 beta/2+beta^3/2,
beta=kappa/sqrt(1+kappa^2), eta=kappa*z.
```

At kappa=1 this is `1-5/(4sqrt(2))`, rather than1. The separate
one-dimensional quadrature in this batch integrates the two-bank scalar
kernel after exact transverse integration and checks that coefficient.
It is not evidence that the complete contour, with its endpoint terms,
has an anomaly. It refutes discarding those terms in an arbitrary joint
limit. The compact exact-advanced weak theorem survived the audit within
its fixed-observation assumptions.

The cap and Lorentzian boxes are finite cutoff subsets of the original
charts, not the complete original diagram. The sharp real-causal support
argument does not permit discarding finite-width Wightman tails. The
variable-cutoff Rindler boundary graph, tilted-normal flux, observation
integration, full cap and spatial limits, original time window, both
modular orientations and endpieces remain to be controlled. The Einstein
current rewrite must retain Q=L A and its edge improvement. The same-order
state/matter/counterterm/gravitational-entropy ledger, surface-term match,
independent feasibility and unfitted total comparison are still required.
No selected diagram, renormalized entropy, full orderG or discovery claim.

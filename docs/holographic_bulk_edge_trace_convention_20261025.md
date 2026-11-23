# Trace convention versus physical state/edge data

2026-10-25, interval9. Parent calculation for independent challenge.
Its purpose is to remove a spurious degree of freedom from the sewing
question, not to declare a physical gravitational algebra constructed.
It distinguishes relative entropy and its tangent form from the full
nonlinear entropy family in the active three-state dictionary.

## 1. Exact finite algebra statement

At a common finite cutoff let A be a direct sum of matrix algebras,
with trace tau and a faithful normalized reference density rho0.
Let z be positive, invertible and CENTRAL in A, independent of the
state parameter lambda. Change only the trace representation:

```text
tau_z(a)=tau(z a),
rho_lambda,z=z^-1 rho_lambda,
X_z=z^-1 X, X=partial_lambda rho_lambda|0.
```

Then tau_z(rho_lambda,z a)=tau(rho_lambda a) for every observable a.
This is the SAME physical state functional on the SAME algebra.
It is not a change to the preparation measure while keeping its
normalized density fixed.

Centrality gives the exact logarithm identities

```text
log rho_lambda,z=log rho_lambda-log z,
K0,z=K0+log z,
delta K_z=delta K,
D(rho_lambda,z||rho0,z)_tau_z=D(rho_lambda||rho0)_tau.    (T1)
```

The adjoint modular action on A is unchanged, because log z commutes
with all its observables. The identity holds block by block even when
rho0 and X fail to commute inside a block. It is not based on replacing
the quantum logarithm by a classical probability logarithm.

Writing L_rho[X]=D log(rho)[X], the tangent form is invariant too:

```text
L_(z^-1 rho0)[z^-1 X]=L_rho0[X],
B_z(X_z,X_z)=tau_z(X_z L_(rho0,z)[X_z])
            =tau(X L_rho0[X])=B(X,X).                    (T2)
```

The first equality follows either by differentiating T1 or by changing
the integration variable separately in each central block in
L_rho[X]=integral_0^infinity (rho+s)^-1 X(rho+s)^-1 ds.
Consequently the integrated modular charge from M1 is also invariant:
i tau_z(rho0,z[O,delta K_z])=i tau(rho0[O,delta K]).

A continuum extension requires a specified semifinite algebra, traces,
central Radon--Nikodym derivative and finite entropy/tangent domains.
Bounded invertible z is a simple sufficient setting when those objects
exist. This finite proof does not assert that our unconstructed
gravitational right algebra has those properties, or that a typeIII
wedge has a trace-class thermal density matrix. Relative modular
operators offer a different continuum formulation; it is not needed
for this finite exclusion of a trace-normalization fit.

## 2. Full entropy still retains the nonlinear state curvature

Assume a twice differentiable normalized finite family

```text
rho_lambda=rho0+lambda X+(lambda^2/2)Y+O(lambda^3),
tau X=tau Y=0.
```

Then, with K0=-log rho0,

```text
S''(0)=tau(Y K0)-B(X,X),
D''(rho_lambda||rho0)|0=B(X,X),
S_tau_z(rho_lambda,z)=S_tau(rho_lambda)+tau(rho_lambda log z),
S_tau_z''-S_tau''=tau(Y log z).                         (T3)
```

The compensating change in the reference modular-energy curvature
is identical, so relative entropy stays invariant. For an affine
family Y=0, entropy's second derivative is invariant under this fixed
central trace change. A Euclidean-source family is generally not
affine. Its finite-cutoff normalization makes this explicit: for
unnormalized A_lambda=rho0+lambda A1+(lambda^2/2)A2+...,
with z1=tau A1 and z2=tau A2,

```text
X=A1-z1 rho0,
Y=A2-2z1 A1+(2z1^2-z2)rho0.                            (T4)
```

A1 and A2 retain the original ordered source insertions and their
action signs; they are not replaced by powers of a commuting source.
The fixed C0, both normal/geodesic rows, center measure, metric/matter
couplings and reference remain as in the existing ledger. The free
scalar tangent result alone does not prove existence of this full
nonlinear family after removing the cutoff. T4 makes no such claim.

Thus this argument cannot transfer a pure-primary result to an affine
mixture or to the Euclidean source state. Even a matched tangent would
only match the relative-entropy Hessian; the full entropy can retain
the different Y term. The actual tangent dictionary is a separate
obligation and has not been supplied by this trace argument.

## 3. The physical conditional edge data that remain

If an explicitly chosen algebra has central blocks alpha, write its
physical state as probability p_alpha times a normalized conditional
matrix sigma_alpha. Then relative entropy is

```text
D(omega||omega0)=sum_alpha p_alpha log(p_alpha/p0_alpha)
                  +sum_alpha p_alpha D(sigma_alpha||sigma0_alpha).
```

For a tangent through the reference this gives

```text
B=sum_alpha (dot p_alpha)^2/p0_alpha
   +sum_alpha p0_alpha Tr[dot sigma_alpha
                         L_(sigma0_alpha)[dot sigma_alpha]].    (T5)
```

The cross terms vanish by Tr dot sigma_alpha=0. These probabilities
and conditional states refer to physical state functionals and do not
depend on the rescaling in T1. Unknown dot p or dot sigma CANNOT be
repaired by choosing a central trace weight. They must come from the
original prepared state and the specified right restriction.

Nor do charge one-point functions alone determine them. In a finite
matrix block rho0=diag(p,1-p), a nonzero off-diagonal Hermitian X has
zero first-order expectation of every diagonal charge, but

```text
Tr[X L_rho0[X]]
 =2 |X12|^2 [log p-log(1-p)]/[2p-1] >0,
```

with its continuous value at p=1/2. Restriction to the diagonal algebra
removes this tangent entirely. This is an algebraic adverse example,
not a claim that both algebra choices are realized by our gravitational
cut. It shows exactly why equality of Ward projections or one-point
charges alone is not an identification of the physical reduced state.

## 4. Application to the actual sewing task, with its limits

The [state/edge entry AW13--15](holographic_bulk_actual_weight_cut_review_20261025.md)
still requires the original right algebra and its induced conditional
sewing response. At fixed algebra and state, a pure central trace
convention cannot change the selected COMPLETE relative-entropy tangent
form or its integrated modular charge. This removes a convention from
the list of quantities to fit; it does not set delta R_Gamma to zero.

In particular it does NOT authorize any of the following operations:

- Changing the actual path-integral gluing measure while leaving its
  density/state untransformed. That generally changes the physical state.
- Applying T1 to a noncentral insertion, or changing which edge
  observables and off-diagonal operators belong to the right algebra.
- Using a lambda-dependent trace weight or a moving QES identification
  without its derivative. Those add state/shape terms to T3.
- Deleting metric derivatives of mu_Gamma in AW14 while holding the
  corresponding conditional kernel fixed. A representation change
  cancels only after density, reference, source and trace are transported
  together; the actual metric variation has to implement that change.
- Claiming invariance of one isolated E/L graph under all repartitions
  of the full answer. T1--T5 concern the complete algebraic quantity;
  the original branch/vertex ledger still determines individual terms.

The practical next calculation therefore concerns the state-conditioned
Schur kernel and the physical right observable restriction. It should
produce dot p, dot sigma or their equivalent operator response and the
original contour placement, not choose a measure to force a desired
boundary coefficient. No entropy coefficient or gravitational algebra
has been obtained from T1--T5 alone.

Status: finite analytic identities and scoped application, pending
independent challenge and exact finite checks. No numerical source
campaign and no new-physics claim.

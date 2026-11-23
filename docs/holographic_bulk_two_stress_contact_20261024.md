# Local contact diagnostic for the two-stress line sector

2026-10-24. This supplement follows the frozen separated-integrand pilot.
It neither changes its protocol nor chooses the physical AdS graviton.

On compact bulk sets inside the preparation gap, the source-integrated
mean and crossed blocks are smooth and bounded. The previously qualified
Euclidean TT inverse is O(1/distance) at coincidence. Its contraction with
either block is therefore locally absolutely integrable in three dimensions:
the radial envelope is proportional to integral_0^epsilon r dr. This is
only a compact Euclidean local statement. It supplies no physical state,
boundary/modular limit, or equivalence to the paper's cut.

The line block contains up to two derivatives of the scalar Green function,
so a naive absolute envelope is O(distance^-4) after graviton contraction.
That envelope is not integrable in three dimensions. It does NOT prove the
actual tensor contraction diverges: conservation or gauge-dependent tensor
cancellations can remove its separated leading singularity. Such a
cancellation also does not prove that the distributional contact is absent.

## Exact principal-symbol control

In a local flat Euclidean frame of dimension d>2, use the de Donder tensor

```
P_ab,cd = (delta_ac delta_bd+delta_ad delta_bc)/2
            -delta_ab delta_cd/(d-2),
S_ab(u,e_mu) = (u_a delta_bmu+u_b delta_amu-delta_ab u_mu)/2.
```

This P is a diagnostic, NOT a replacement for the project's full AdS TT
kernel or a justification for ignoring its trace/constraint completion.
Straight contraction gives

```
S(u,e_mu):P:S(v,e_nu)
 = [(u.v)delta_munu+u_nu v_mu-u_mu v_nu]/2.
```

For a symmetric internal derivative covariance W_munu, the antisymmetric
terms cancel, leaving (u.v) tr(W)/2. With a flat translation-invariant
massless scalar, W_munu=partial_Xmu partial_Ynu C(X-Y), so
tr W=-Delta C=delta, NOT zero as a distribution. It is zero at distinct
points. Thus arbitrarily accurate separated-point checks can miss a
local one-body term. Here u,v are external scalar gradients; this is only
the principal derivative piece, not the full massive AdS stress vertex.

For an explicit common heat cutoff in three dimensions define

```
C_epsilon(r)=erf[r/(2 sqrt(epsilon))]/(4 pi r),
-Delta C_epsilon=delta_epsilon
  =(4 pi epsilon)^(-3/2) exp[-r^2/(4 epsilon)].
```

Regulating both factors in the same way yields

```
integral_R3 C_epsilon delta_epsilon d^3x
 = integral d^3p/(2pi)^3 exp(-2 epsilon p^2)/p^2
 = 1/[4 sqrt(2) pi^(3/2) sqrt(epsilon)].
```

This is an illustrative regulated contact product, not the counterterm of
our actual AdS calculation. It shows why setting the separated Laplacian
to zero before forming a loop/contact contraction changes the answer.
No coefficient here is fitted to a boundary entropy target.

## Prospective check

Before producing contact-check.json, independently contract the full
three-dimensional P with symbolic u,v for all nine mu,nu entries. Require
exact agreement with the identity above. At u=(1,2,3), v=(-2,1,4),
n=(1,2,2)/3, W=I-3nn^T, verify the full contraction is exactly zero and
the result with the trace term omitted is nonzero. This is an algebraic
negative control, not a claim that changing gauge is intrinsically invalid.

Independently integrate the radial heat-regulated product at epsilon=.04,
.01,.0025 using 50-digit quadrature. Require relative error <1e-40 against
the Fourier result and the predicted factor two on quartering epsilon.
Retain all values, inputs and scope in a new exclusive JSON receipt.
These tests do not evaluate a physical graviton loop or license its removal.

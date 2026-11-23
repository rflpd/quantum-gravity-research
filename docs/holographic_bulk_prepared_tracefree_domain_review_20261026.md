# Prepared tracefree cap: radial obstruction and source domain

2026-10-26. Completed bounded independent sidecar. Parent PT1--PT8 and
the action review's conserved-approximation supplement were independently
reviewed. Only this new file is edited.

**Concrete result:** finite ordinary x-derivative loss on top of the basic
component energy is NOT a universal propagation remedy. An outgoing radial
null packet gives an exact leading-transport counterexample, with no high
x-frequency. The same issue is not removed merely by requiring Gaussian
x-regularity. This is not a counterexample on the original prepared-source
range. It identifies radial/constraint information a theorem on that range
must retain.

## 1. Exact radial transport test

Use the full six-component frame system TE1 in
[the tensor-energy argument](holographic_bulk_tensor_energy_argument_20261026.md):

```text
L y=y_TT-y_xx-y_zz+z^-1 y_z
                  +z^-1(B_T y_T+B_x y_x)+z^-2 C y.
```

For outgoing radial phase phi=T-z, substitute
y_lambda=lambda^-1 exp(i lambda phi) A. The lambda term vanishes exactly
when

```text
(partial_T+partial_z)A=(I-B_T)A/(2z).                    (PD1)
```

In the order (a,b,V_T,V_x,T_b,U), choose

```text
e=(1/2,0,-1,0,-1,1),      B_T e=-4e,     T_b+U=0,
s=z-T,
A(T,x,z)=(z/s)^(5/2) e f(x) chi(s),
supp chi subset [z0,(1+eta)z0].                         (PD2)
```

Thus the example is tracefree. For each fixed z0>0 its moving support
stays away from the conformal boundary for all 0<=T<=T0. The field is a
leading transport solution, not an exact homogeneous solution:

```text
L y_lambda=lambda^-1 exp(i lambda phi) L A.              (PD3)
```

All residual norms with any FIXED finite number of x derivatives are
O_(z0,T0)(lambda^-1). The potential and all radial derivatives remain in
L A; none were omitted. Since the phase has no x dependence, an x
derivative does not cost a power of lambda.

Let E be TD1/FD21, with the fixed positive frame inner product H. Directly,

```text
lim_(lambda->infinity) E_T(y_lambda)
 =2 |e|_H^2 int dx ds s^-1 ((s+T)/s)^4 |f(x)chi(s)|^2.  (PD4)
```

At T=0 the ratio factor is one. At T=T0>0 it is at least
[1+T0/((1+eta)z0)]^4. For any fixed m, the initial sum
sum_(j<=m) E_0(partial_x^j y_lambda) has the same radial integral times
the fixed finite number sum ||partial_x^j f||_2^2.

Suppose a universal reflecting estimate E_T(U_H e0) <= C_T times that
initial sum existed. Apply its own Duhamel consequence to PD3, as in
[the action review, TE8--TE9](holographic_bulk_tensor_energy_action_review_20261026.md).
The forcing and its first m x derivatives are O(1/lambda), so the exact
solution and PD2 have energy difference tending to zero at fixed z0.
Then take z0 to zero. PD4 contradicts the proposed bound. This proves
failure for every fixed finite m. It does not require a uniform geometric
optics error estimate as z0 tends to zero.

The same contradiction applies to an asserted universal bound whose only
extra regularity is a Gaussian multiplier in x, provided its claimed
domain includes smooth compact radial data times a fixed Gaussian in x.
Choose that Gaussian wide enough for the stated multiplier. The residual
has the same Gaussian regularity, independently of lambda and z0. This
is a test of such a proposed evolution theorem, not an assertion that
compactly supported x functions have Gaussian Fourier norms.

## 2. What a simple extra radial weight would cost

For a candidate initial norm with squared integrand z^(-2beta) times TD1,
PD4 demands at least beta>=2 for this radial family: the output squared
amplification is z0^-4, while the additional squared input weight is
z0^(-2beta). This is a necessary condition, not a sufficient energy
theorem. Even adding finite x-derivative loss does not change it.

For a nonzero leading frame coefficient q=z^2 a(x), the extra-weight
initial integral behaves as int_0 z^(1-2beta) dz. It is finite only for
beta<1. Therefore this unrenormalized weight remedy cannot admit a
generic nonzero z^2 coefficient while meeting the necessary beta>=2.
No assertion that every actual component has such a coefficient is made.
The known original source allows these lower powers, so their projected
coefficients and cancellations must be checked, rather than assuming the
strong weight.

This leaves a genuine distinction: a radial norm can subtract or twist
specific Frobenius jets and impose correlated outgoing/incoming data.
That is different from multiplying the old energy by z^-4. Deriving such
a norm on the SAME cap range remains necessary; this calculation does not
supply it and does not authorize dropping P or replacing the cap by its
sourced continuation.

## 3. Exact checks and scope of the core

Three small symbolic identities were checked without creating a script:
B_T e=-4e with zero trace; PD1 for the explicit amplitude; and the factor
((s+T)/s)^4 in PD4. There was no numerical source campaign. The general
incoming/outgoing constraints of the actual preparation have not been
imposed on this packet. A source-range theorem may therefore still hold.


## 4. Parent PT1--PT8: accepted initial-source theorem

Read the actual `source()` and `factors()` in
[continuum preparation, lines 11--25](../scripts/holographic_bulk_continuum_preparation.py).
The x factor is exactly the fixed Gaussian with ell=.16; the nonanalytic
cap depends only on real y. The source shift is therefore legitimate
without continuing the cap or assuming a global Wick-analytic metric.

The finite Schwartz-seminorm bounds in
[D2--D6, lines 28--121](holographic_bulk_actual_prepared_domain_review_20261025.md)
and [S2--S4, lines 410--480](holographic_bulk_boundary_mode_modular_review_20261024.md)
extend to complex input by the same absolute product estimates. Both
factors of the completed source are continued bilinearly; one must NOT
insert a complex conjugate as if the analytic continuation were a
sesquilinear norm. The positive norm is taken only after this continued
tensor has been assembled. In particular the code's final real-part
operation is a representation of the real-input integral, not the
definition of its complex extension.

For the specified x-independent weight, every geometric derivative in
the H2 norm commutes with x translations. The pointwise Fourier identity
for the continued tensor is exp(-s k) times the original transform.
Its squared norm thus contains exp(-2s k), and exactly

```text
int ds exp[-s^2/(2sigma)-2s k]
          =sqrt(2pi sigma) exp(2sigma k^2).              (PD5)
```

This confirms PT5, including its factor of two. The squared bilinear
source bound grows as a polynomial times exp(2s^2/ell^2). Convergence
requires sigma<ell^2/4=.0064, not ell^2/2. No endpoint claim follows.

The full P term has the same shifted-source bilinear structure and the
same lower radial power. All center integrals retain the original
finite total variation. No independent bilocal source or new smoothing
of K is introduced by proving its existing Gaussian norm.

PT7 is a valid closed-multiplier consequence of the old X2-to-Y2 map:
first apply bounded spectral truncations in k, then use the unchanged
weighted inverse and trace bounds, then close the multiplier. It gives
the actual full initial data and their tracefree part additional Gaussian
x-regularity. It does not assert propagation of that norm.

PT8 correctly avoids compact-in-x analytic approximation. For
sigma<a<ell^2/4, J=exp(a D_x^2)K lies in X. Approximate J in the ordinary
X norm and heat it forward; the remainder is `exp[-(a-sigma)D_x^2](J_n-J)`,
a contraction in X. The resulting tensors are not compact in x and
need not be conserved. Their ordinary X convergence identifies the
old initial map; this is not a new noncompact Lorentzian theorem.

Accepted parent PT1--PT8, SHA256:

```text
6ad6a4f70c9f3c4bab8cae7120660107ae5a6590242dd481540d65bca4a10fe7
```

## 5. Conservation-preserving approximation: accepted PT11--PT12

Independently reviewed section 4 of
[the action review](holographic_bulk_prepared_tracefree_action_review_20261026.md),
FINAL version SHA256
`92060cab4391892fc7efd78df3635bbdaea0a2a83b827e5da50e15fc3162c5e3`.
Section 4/PT11--PT12 was reread and fingerprinted at 11:05:39 UTC;
the boundedness, signs and approximation conclusions below apply to
that final section. No acceptance of unreviewed sections is implied.

With A_v=-Box_oneform+2=Delta_1+4, F R=-A_v gives
R^dagger F^dagger=-A_v. Therefore

```text
P_c=I+F^dagger A_v^-1 R^dagger,
R^dagger P_c=0,         P_c K=K if R^dagger K=0.          (PD6)
```

The signs agree with the old complete-H3 adjoint harmonic projector;
this is not an orthogonal TT projection. For w=z^(-alpha), the Agmon
identity loses alpha^2 from the form gap 4. Thus 0<=alpha<1 is safely
inside the coercive range. Complete-space elliptic regularity for the
conjugated one-form operator, whose geometric coefficients are bounded,
gives the needed weighted H1-to-H3 inverse. R^dagger maps weighted H2
to H1 and F^dagger maps H3 to H2. Their weight commutators have bounded
zeroth-order coefficients. Consequently P_c is bounded on the actual X.

It commutes with x heat multipliers. Since J=exp(a D_x^2)K is conserved,
the PT12 construction P_c exp(-a D_x^2)J_n converges to K in the same
Gaussian X norm and is exactly conserved. Accept this repair. It adds
controlled noncompact y,z tails, not a new physical preparation; it
does not preserve the original cap gap term by term. A theorem using
that gap, the same-c factorization, or stronger boundary jets must not
silently transfer those properties to these approximants.

## 6. What remains after the new source norm

PD1--PD4 refute a theorem with basic E input plus x derivatives or a
Gaussian x multiplier alone. They do **not** refute the parent's
Gaussian-Y2 input theorem: Y2 has additional geometric radial derivatives.
In the packet test those derivatives grow with the radial frequency.
The limit lambda to infinity used here does not keep that stronger
initial norm bounded. No contrary inference is made.

Likewise a generic z^2 example does not prove that actual initial U or
V has a z^2 coefficient. P vanishes in the initial strip, and the bulk
source begins at a different power. A tangential fast A coefficient
may remain; its correlated normal components and time jets must be
computed using the original cap inverse. Euclidean preparation's
lower-end coefficient away from the strip is not its value at the cut.

The exact near-boundary radial operator explains the next compatibility
test. For the homogeneous equation and a frame power z^s c(T,x),

```text
(D I+C)(z^s c)=[C-s(s-2)I] z^s c
                        +z^(s+2)(partial_T^2-partial_x^2)c,
z(B_T partial_T+B_x partial_x)(z^s c)
                  =z^(s+1)(B_T partial_T+B_x partial_x)c. (PD7)
```

In particular z^2 a in the tangential block forces mixed descendants
at order z^3, where C_V-3=0. The resonant radial identity is

```text
(D+3)(z^3 log(z) v)=-4 z^3 v
                 +z^5 log(z)(partial_T^2-partial_x^2)v. (PD8)
```

It reproduces the mixed logarithm in old T5. At this order the scalar
T_b/U diagonal coefficient is C_scalar-3=1. A sourced Euclidean z^3
particular there is allowed; it need not be a homogeneous scalar
Frobenius branch. The homogeneous cap shares its initial jets, so
continuation requires a corner-domain argument, not coefficientwise
replacement by the sourced mean for all T. These observations identify
which original coefficients a proposed adapted norm must include.

A purely formal radial twist is insufficient: with
S=diag(2,2,3,3,1+sqrt(5),1+sqrt(5)) and measure z^-1 dx dz,

```text
D_S=partial_z-S/z,
D_S^dagger=-partial_z+(I-S)/z,
D_S^dagger D_S=-partial_z^2+z^-1 partial_z+C/z^2.         (PD9)
```

This cancels each diagonal fast jet and supplies its scalar form.
However the full equation still contains B_T partial_T/z and
B_x partial_x/z. A positive estimate for the diagonal twists does not
control these coupled terms automatically. The outgoing radial
counterexample is one direct way to see the danger.

The concrete remaining obligation is thus an estimate for the original
source-range map into TD7 or TD8 that controls these radial jets and
couplings, while using the now-proved Gaussian tangential margin.
Possible input may be an adapted radial graph norm with the actual
Frobenius coefficients, or the full constrained source-range identity;
neither has been proved here. No general full-tensor propagation theorem
with those properties is asserted.

## 7. Primary theorem applicability and completion

[Warnick, equation (2.4) and Theorem 2.3](https://api.repository.cam.ac.uk/server/api/core/bitstreams/49f3976b-736e-46fe-bf65-657d13d0a2ba/content)
requires tangential first-order coefficients K^alpha=O(r^-2) in the
scalar-system representation, with r=1/z. The present frame equations
before division by z^2 have coefficients z B_T and z B_x, of order
r^-1. Thus this theorem cannot be imported directly: an actual bounded
change of domain/unknown would have to remove the discrepancy. Merely
calling the operator normally hyperbolic does not check this hypothesis.

Bounded decision: accept the original Gaussian-source and conserved
approximation results; reject a universal basic-energy theorem repaired
only by tangential regularity; leave Gaussian-Y2/radially adapted
propagation on the actual range open. The earlier trace L6 result is
unchanged. No actual-source divergence, completed physical cut, or new
physics is inferred.

No agents, new scripts, numerical campaigns or frozen edits. The small
exact radial transport checks were performed in memory. A further
scalar residual simplification was inspected but is not used for an
unproved stronger counterexample. The 10:55:54--10:58:39 drafting interval
exceeded the two-minute quota-check cadence; it is recorded explicitly.
Final recorded live guard at 11:04:48 UTC reported 66% weekly remaining,
above the 35% stop threshold. The accepted parent hash was unchanged at
the final receipt. Action-review hash acceptance is limited to its
section 4/PT11--PT12 as read, not later revisions or unreviewed sections.



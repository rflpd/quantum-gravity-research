# Causal York Projector and Finite-Window Constraint Terms

Completed bounded internal analytic review, 2026-10-04. This is an AI
challenge, not external peer review or a novelty claim. Only this new
document was written. No parent numerics, H2 quadrature, or new literature
search was performed.

## Decision

The proposed York coefficients and the scalar Einstein residual
`E_X(P_C J)=H_X C_3 sigma/4` are correct under a common causal inverse
prescription. The identity term of the projector cancels in its causal
difference; the scalar/vector inverse contributions do not generally
cancel for a windowed TT source. Taking a product of Pauli-Jordan
functions instead of the difference of inverse products would be wrong.

There is also an explicit conditional initial-contact result. At a
time-symmetric initial slice, the isolated lower-window contribution
has normal projections

```text
(P_C J)_nn|lower=-T_nn,       (P_C J)_ni|lower=-T_ni,
P_C=P_ret-P_adv.                                              (1)
```

The minus sign is fixed by the positive scalar Green-function convention
and the lower endpoint. An advanced-oriented fold uses the opposite
causal sign for an observation earlier than its vertices. Thus window
differentiation can supply the necessary local initial normal source
block in a projector-resolvent construction. It is not legitimate to
identify this block with the *whole* initial response: upper-endpoint,
spatial-boundary, contour, and field-domain terms remain.

This mechanism is absent from a literal sum of homogeneous physical
Einstein modes. It therefore qualifies a possible constrained-kernel
completion; it does not remove the earlier homogeneous-mode obstruction
while retaining all of that interpretation's assumptions. The complete
kernel in (4.28)-(4.38) is not identified here.

## Primary Domain and Conventions

The archived
[hep-th/9902042v1](../data/derived/holographic-bulk-inverse-v1/hep-th-9902042v1.txt),
equations (5.1)-(5.7), decomposes an arbitrary tensor into TT, transverse
vector, scalar traceless Hessian, and trace pieces. It fixes its Euclidean
inverse operators by fastest boundary falloff and absence of normalizable
zero modes. In (5.7), the transverse vector inverse has a different mass
from the photon inverse. Equations (5.8)-(5.13) distinguish Landau gauge
from deleting the trace sector of every off-shell metric.

Fastest Euclidean falloff does not, by itself, specify a Lorentzian
retarded, advanced, Feynman, or state covariance inverse. Below the causal
operators are explicitly defined with common reflecting normalizable
AdS boundary conditions and retarded or advanced support. The identities
are first on smooth compact tests in this domain. Extension to the actual
finite contours requires the boundary terms displayed below, not an
assertion that the tests are compact TT tensors.

Use unit-radius AdS3, `Ric=-2g`, and

```text
S_ab= nabla_a nabla_b-g_ab Box/3,
H_ab= nabla_a nabla_b-g_ab,
E[h]=delta(G_ab-g_ab),
G_mu^s=(-Box+mu)^(-1)_s,       s=ret or adv,
R_mu^s=(Box-mu)^(-1)_s=-G_mu^s,
C_mu=G_mu^ret-G_mu^adv.                                      (2)
```

Here `mu` denotes mass squared, not mass. In particular `G_3` is the
spacetime AdS3 scalar inverse. The convention gives positive Cauchy
normal derivative for `C_mu`, and is the one obtained from `i Disc` of
the positive Euclidean scalar Green function. Thus
`C_3=-(R_3^ret-R_3^adv)`. Scalar smearing uses invariant spacetime
volume. Tensor contractions and derivatives include their Lorentzian
index conversions; they are not scalar derivatives of individual
Euclidean tensor components.

## York Formula for a Tracefree Windowed Source

Let `J_ab` be tracefree and define

```text
v_b=nabla^a J_ab,       sigma=nabla^b v_b,
P_T^s v=v+grad G_0^s div v,
Q^s=(-Box+2)^(-1)_(vector,s) P_T^s,
A^s=-Q^s v,
B^s=(3/2) R_3^s R_0^s sigma
   =(R_3^s-R_0^s) sigma/2
   =(G_0^s-G_3^s) sigma/2,
P^s J=J-2nabla_(a A^s_b)-S_ab B^s.                           (3)
```

Symmetrization has weight `1/2`. This is (5.3)-(5.7) in operator
notation, with primed derivatives integrated against the source. It is
not obtained by assigning a TT propagator directly to `J`.
For a transverse vector `A` and a scalar `B`, the curvature identities

```text
div(2nabla_(a A_b))=(Box-2)A,
div(S B)=(2/3)grad(Box-3)B                                   (4)
```

show that (3) is tracefree and divergence free: its vector subtraction
removes `P_T v` and its scalar subtraction removes the longitudinal
remainder. These equalities require inverse equations with their delta
normalizations, not just separated homogeneous equations.

The resolvent identity in (3) is valid for *the same* prescription and
boundary domain in both factors. In particular,

```text
G_3^ret G_0^ret-G_3^adv G_0^adv=(C_0-C_3)/3.                 (5)
```

It is not `C_3 C_0`. Expanding the left side gives, for example,
`G_3^ret C_0+C_3 G_0^adv`, with its mixed inverse factors still present.
Different homogeneous additions or different boundary conditions would
invalidate the simple partial-fraction substitution until matched.

For `T_ab=H_ab[q]`, `(Box-3)q=0` makes `T` TT. Multiplication by a
smooth scalar window `w` gives the exact formulas

```text
J_ab=w T_ab,
v_b=(nabla^a w) T_ab,
sigma=(nabla^a nabla^b w) T_ab.                               (6)
```

All derivatives of `T` that would appear in these expressions cancel
by conservation, but products of endpoint distributions with `T` must
still be interpreted distributionally. For a time window
`w=Theta(t-t_0)-Theta(t-t_1)`, on a static slicing with lapse `N`,

```text
v_b=-delta_Sigma0 T_nb+delta_Sigma1 T_nb,
delta_Sigma=delta(t-t_i)/N,       n future pointing.           (7)
```

Thus a finite window is not in the conserved TT test domain. Spatial
cutoffs add their own face sources to (6). Smooth cutoffs followed by
distributional limits keep their joint edge terms; declaring the
unwindowed tensor TT does not delete these sources.

## Causal Difference Is Not an Identity Projector

Subtracting the two versions of (3), including their identical local
identity/trace-delta pieces, gives

```text
P_C J=(P^ret-P^adv)J
     =2nabla_(a (Q_C v)_b)+S_ab (C_3-C_0) sigma/2,
Q_C=Q^ret-Q^adv.                                             (8)
```

In particular `P_C J=0` for a compact conserved tracefree test with no
source-boundary terms, whereas `P^ret J=P^adv J=J` on that test. Calling
`P_C` a causal projector is shorthand for a difference of projector
kernels, not for an idempotent identity on physical TT states.

The distinction between inverse contacts and a Pauli-Jordan difference
is essential:

```text
(-Box+mu) G_mu^ret=(-Box+mu) G_mu^adv=delta,
(-Box+mu) C_mu=0.                                            (9)
```

The bulk delta cancels in (9), but the equal-time normal derivative of
`C_mu` is the spatial delta. The latter is the source of the endpoint
calculation below. Restoring a retarded inverse by a time step function
creates the appropriate delta again. Derivatives of that step function
must be retained. In a differentiated projector formula, simply
multiplying its causal difference by `Theta(t_X-t_Y)` and ignoring the
resulting contacts is not a derivation of its retarded inverse.

A sharp window is not holomorphic. Analytically continue the Green
kernels with a specified prescription first, then act on the windowed
distribution. One cannot continue a Euclidean compact step window as
though it were a holomorphic source or multiply discontinuities of
resolvents in place of (5).

## Einstein Residual and the Trace Control

On the Einstein background,

```text
E[2nabla_(a V_b)]=0,
E[g f]=(g Box f-nabla nabla f-2g f)/2.
```

Consequently the vector term in (8) is killed by `E_X`. Since
`Box C_0=0` and `Box C_3=3C_3`, the scalar term gives

```text
E_X(P_C J)=H_X [C_3 sigma]/4.                                (10)
```

This verifies both the sign and the factor in the proposed diagnostic.
It is an identity in the specified causal inverse domain; on a separated
timelike patch it also follows directly from the continued kernels
without an equal-time extension.

If a TT inverse `U^s` is constructed with this same prescription so that
`(-Box-2)U^s=P^s`, then its difference obeys

```text
E_X U_C=P_C/2,
E_X E_Y U_C=H_X H_Y C_3/8.                                  (11)
```

The second formula uses the primed-leg form of (8). It is not the
equation for a sum of homogeneous Einstein modes. Under the common
distributional extension assumed here, the trace completion of the
archived Landau inverse has

```text
G_Landau,C=U_C-g_X g_Y C_3/2,
E_X E_Y[-g_X g_Y C_3/2]=-H_X H_Y C_3/8.                       (12)
```

This reproduces the single/double-Einstein distinction in the
[covariance review](holographic_bulk_covariance_review_20261004.md).
The cancellation is not a proof of positivity, a physical-state cut,
or a complete sourced Ward identity in one leg. The separated Euclidean
calculation alone did not fix the contact extension; (11)-(12) require
the explicitly shared causal domain above.

## Conditional Lower-Endpoint Contact

The following is a local Cauchy calculation, not a fit to a bulk
convolution. Take Gaussian normal time `s` at the time-symmetric initial
slice, with future normal `n=partial_s` and `g_ss=-1`. Work away from
coordinate horizons, or use regular coordinates there. Let the lower
part of (7) be `v_b^0=-delta(s) T_nb`. Its divergence is

```text
sigma_0=T_nn delta'(s)-D^i T_ni delta(s).                     (13)
```

All coefficients in (13) are initial values. This form includes the
derivative-of-coefficient contribution that would be missed by replacing
`T(s)delta'(s)` with `T(0)delta'(s)` without its compensating delta.
The background extrinsic curvature is zero here.

For the scalar fundamental solutions normalized by (2),

```text
C_mu|equal time=0,
n_X.grad C_mu|equal time=delta_Sigma,
partial_s^3(C_0-C_mu)|equal time=mu delta_Sigma.               (14)
```

Lower derivatives of the difference vanish at equal time. The last
identity follows by differentiating the scalar wave equation; curvature
terms cancel between the two masses. Define
`f_mu=(C_0-C_mu) sigma_0`. Equations (13)-(14) then imply

```text
f_mu|Sigma=0,    nabla f_mu|Sigma=0,
nabla_a nabla_b f_mu|Sigma=mu n_a n_b T_nn.                   (15)
```

To retain the vector contribution, rather than assuming it harmless
before the Einstein operator is applied, let
`V_C` be the causal difference of the vector inverse `(-Box+2)^(-1)`.
The gradient intertwiner is

```text
(-Box+2)_vector grad=grad(-Box+4)_scalar,
Q_C v=V_C v+grad (C_0-C_4) div(v)/4.                         (16)
```

This follows from (3) by the same-domain resolvent identity. `C_4` here
is an auxiliary longitudinal scalar inverse, not a new physical mode.
For `W_b=V_C v_b^0`, the vector Cauchy jump gives

```text
W_b|Sigma=0,     nabla_a W_b|Sigma=n_a T_nb,
Q_C v^0=W+grad f_4/4,
(B^ret-B^adv)|lower=f_3/2.                                   (17)
```

Substitution into (8) fixes the full local lower-endpoint tensor:

```text
(P_C J)_ab|lower,Sigma
 =2 n_(a T_b)n+(n_a n_b-g_ab) T_nn/2,
(P_C J)_nn|lower=-T_nn,
(P_C J)_ni|lower=-T_ni,
(P_C J)_ij|lower=-gamma_ij T_nn/2.                           (18)
```

Here `T_bn=n^c T_bc`, and `i,j` are tangent indices. The trace of the
first line is zero, as required. The vector piece is essential to
(18), although it was killed by the *spacetime* Einstein operator in
(10). Dropping it prematurely would miss the momentum block.

Equation (18) uses the full equal-time traces of the causal differences,
not a convention for `Theta(0)` in an isolated retarded term. It follows
from the specified fundamental-solution normalization. Initial-surface
jets and ordinary spacetime delta sources are distinct objects.

For the actual free probe, restore
`tau_ab=kappa H_ab[q]/(16pi)`, `kappa=3/sqrt(2)` from the
[unprojected review](holographic_bulk_unprojected_cut_review_20261004.md).
With the inverse normalization in (11),
`E[16piG U_C J]=8piG P_C J`. Thus its isolated lower endpoint has
normal source `-8piG tau_nmu`. An observation before the vertex has
`U_C=-U_adv`; the positively normalized advanced response
`-16piG U_C J` has the required `+8piG tau_nmu` lower block.
This states the required advanced orientation. It does not silently
choose the vertex, Wick, or symplectic sign in the paper by fitting a
desired metric.

The value of the *whole* initial fold is not (18): the upper term in
(7), spatial-regulator terms, and possible AdS boundary data propagate
to the observation through the same scalar/vector inverses. They can
add to or cancel the displayed local contribution. The result is a
concrete initial-contact mechanism conditional on this inverse domain,
not a proof that a full physical constraint response has been recovered.

### Independent Scalar Endpoint Current

There is a direct check of the scalar part which does not use the vector
decomposition. Write the tracefree conserved source here as `tau_ab`,
let `J=1_[0,a] tau`, and put `w=C_3 div div J`. On a finite slab the
same distributional integrations by parts used below give

```text
w(X)=B_0(X)-B_a(X)+B_spatial(X),
B_t(X)=integral_Sigma_t
 [-tau_nn(Y) n_Y.grad C_3(X,Y)
                +tau_ni(Y) D_Y^i C_3(X,Y)] dSigma_Y.         (18a)
```

The directed measure on the lower time face is `+n_a dSigma` and on
the upper face `-n_a dSigma`, with `n` future pointing in both cases.
Decomposing `n_a tau^ab=-tau_nn n^b+tau_n^b,tangent` proves the signs
in (18a). `B_spatial` is the remaining directed boundary current, not
an implicit zero. On a full slice it may be removed only after checking
the common inverse boundary conditions and the source falloffs. A
source-free initial collar is available for the actual smooth probe;
it is not a license to remove all later contour boundary contributions.

At a common static, time-symmetric slice, the invariant Cauchy data are

```text
C_3|equal time=0,
n_X.grad C_3|equal time=+delta_Sigma,
n_Y.grad C_3|equal time=-delta_Sigma,
(n_X.grad)(n_Y.grad) C_3|equal time=0.

B_0|Sigma_0=tau_nn,
n_X.grad B_0|Sigma_0=-D^i tau_ni,                             (18b)
```

where the last line assumes no spatial integration-by-parts boundary
term. The mixed normal derivative vanishes for this static,
time-symmetric setting, not for an arbitrary evolving foliation. The
normal in the `Y` argument and the `Sigma_0` measure are held fixed when
differentiating in `X`; no derivative of that normal is being omitted.
The derivative of the spatial delta in the second term of (18a)
produces the intrinsic divergence in (18b).

For `g=-N^2 dT^2+gamma_ij dy^i dy^j`, this means
`n=N^-1 partial_T`, `dSigma=sqrt(gamma)d^2y`, and
`partial_TX C_3|=N_X delta_Sigma`. Thus no extra lapse or slice-density
factor belongs in (18b). In coordinate components
`tau_nn=tau_TT/N^2`, `tau_ni=tau_Ti/N`; the last expression in (18b)
is `-D^i(tau_Ti/N)`, not generally `-(D^i tau_Ti)/N`.

For smooth data in a common Cauchy domain, `B_a` tends to `B_0` as
`a->0+`, including the relevant distributional Cauchy traces. Accordingly
the upper term cancels the lower term for a shrinking window. This
follows from Cauchy evolution of the smooth data (or smooth-window
limits), not from assigning `Theta(0)=1/2`. It is a direct countercheck
against treating the lower contact as the entire finite-window answer.
The scalar formula (18b) alone identifies neither a metric nor a spatial
H2 inverse; the vector information in (16)-(18) is a separate conditional
calculation, and the complete fold still needs all terms of (18a).

## Exact Finite Face Identity for the Proposed Test

Let `D` be a finite Lorentzian box whose points are strictly timelike
separated from `X`, away from null and reflected/caustic singularities.
Take the actual smooth unprojected `T=H[q]` on this box and define
`J=1_D T` as a distribution, including every face. Then

```text
H_X [C_3 sigma]/4
 =H_X integral_D T^ab(Y) H_Y,ab C_3(X,Y) dV_Y /4
 =H_X integral_boundaryD dSigma_a
                         T^ab(Y) nabla_Y,b C_3(X,Y) /4.       (19)
```

The first equality is two distributional integrations by parts on
`sigma=div div(1_D T)`; the second uses `div T=0` and `tr T=0`.
It does not set `sigma` to zero. The same boundary expression has
coefficient `1/8` when testing the double-Einstein quantity in (11).
Observation derivatives may pass through these finite integrals because
the separated kernel is smooth on the closed box.

For the positive scalar Euclidean inverse
`G_3(d)=exp(-2d)/(4pi sinh d)`, on the first timelike branch with the
observation earlier than the source,

```text
C_3(X,Y)=-(2Z^2-1)/(2pi sqrt(1-Z^2)),     Z=cos(theta),
0<theta<pi.                                                  (20)
```

The sign reverses with time ordering. This follows by subtracting the
two `d=+/- i theta` banks with the convention (2); it is not an inverse
delta normalization inferred from a separated evaluation.

In the original Rindler coordinates
`g=-(rho^2-1)dT^2+drho^2/(rho^2-1)+rho^2 dY^2`,
`dV=rho dT drho dY`. The directed coordinate face measures in (19)
are `dSigma_T=+/-rho drho dY`, `dSigma_rho=+/-rho dT dY`,
and `dSigma_Y=+/-rho dT drho`, with plus at the upper coordinate
face. Raising the stress time index already supplies its metric sign.
Using an outward unit *covector* on a timelike-normal face also requires
its Lorentzian orientation factor; omitting that factor would reverse
the time-face contribution.

Thus the proposed small box around `(rho,Y)=(1.95,.5)`, with
`T in [.06,.12]`, is a valid type of test once its strict timelike
separation is verified. It tests an actual-source separated projector
residual and all six finite faces. It does not test the equal-time
contact (18), since the box stays away from the initial slice, and
does not identify the full fold. No such numerical test was run here.

## Full Advanced Window: Unestablished Extension

No full-advanced-window identity or additional kernel no-go is established
in this review. The isolated contact (18) already supplies the required
advanced-oriented *normal Einstein source*. Applying another Einstein
operator and requiring a full spacetime source identity is a stronger
field-domain assumption, not the initial-constraint criterion.

The actual advanced scalar, unlike an unrestricted global commutator,
vanishes beyond `max_support atanh(s/b)=atanh(13/17)` in right-wedge
time. This is useful for placing an upper face outside support, but
the original insertion-dependent time windows and the conformal source
boundary still require a common distributional prescription. During the
probe the scalar has a nonnormalizable boundary source, with the formal
local expansion

```text
q_A=A/z+z Box_boundary A/4+O(z^3 log z),
H_zz[q_A]=O(z log z), H_zmu[q_A]=O(1), H_munu[q_A]=O(z^-1).
```

Its use under a causal kernel requires differentiated remainder bounds
in finite smooth test norms. Pointwise `C_3~z^3` is insufficient at a
boundary null front. One useful local check is that the first-branch
profile `k(v)=-(2v^2-1)/(2pi sqrt(1-v^2))` on `|v|<1` has zeroth
and first moments zero, and second moment `-1/8`. These cancellations
can control a scalar null-front distributional limit; they do not alone
specify the full scalar/vector/contact continuation on the actual
boundary-sourced history, which is outside the compact Euclidean test
domain. The required common cutoff, source-boundary, and Cauchy-trace
matching is left open rather than inferred from the finite separated
test or from these local estimates.

For clarity, the proposed stronger diagnostic has the following strictly
conditional algebra. **If** the correctly prescribed full scalar window
were proved to equal `B_0`, write `rho_0=tau_nn|Sigma`. Then (10) would
give, with `L_Sigma=Delta_H2-2`,

```text
[E(P_C J)]_nn=L_Sigma rho_0/4,
[E(P_C J-tau)]_nn=(Delta_H2-4)rho_0/4,
[E(P_C J+tau)]_nn=Delta_H2 rho_0/4.                           (22)
```

Both alternatives must be kept until the action, vertex, and causal
signs are matched; no coefficient is chosen by fitting. For nonzero
normalizable `H^1` data the respective quadratic forms are
`-integral(|D rho_0|^2+4rho_0^2)` and `-integral|D rho_0|^2`.
But using (22) to exclude an identification would additionally require
that the proposed physical dictionary imposes `P_C J=+/-tau` as a full
spacetime source equation. It does not follow merely from equality of
the metric's initial data or its normal constraints. In particular a
nonzero expression in (22) does not undo the successful normal-contact
match (18). The hypothesis and off-slice dictionary are not settled here;
this remains a possible future diagnostic, not a paper/kernel no-go.

## Prepared Leg and Finite Source Boundaries

There is also an exact finite identity for pairing a York correction
with the prepared TT tensor. Put `F_ab=H_ab[F]`. Where this tensor is
smooth, tracefree, and conserved, (3) implies

```text
integral_D F^ab (J-P^s J)_ab dV
 =integral_boundaryD dSigma_a F^ab (2A_b^s+nabla_b B^s).

integral_D F^ab (P_C J)_ab dV
 =-integral_boundaryD dSigma_a F^ab
            [2(A_b^ret-A_b^adv)+nabla_b(B^ret-B^adv)].        (21)
```

These are finite identities, not statements that the corrections drop
out. On the actual prepared leg, the RT value is positive in the probe
half-space frame, with `u_RT=sqrt(2) cosh Y`, not the unshifted-radius
substitution `R=|sinh Y|`. Its required scalar Poisson completion was
derived in the
[kernel constraint review](holographic_bulk_kernel_constraint_review_20261004.md).
The causal probe's zero RT jets cannot be assigned to `F`. Positivity of
that scalar edge value alone also does not determine the sign or value
of the tensor boundary current (21); its components must be retained.

No spatial H2 Green function was used in (3)-(21). Its elliptic operator
`Delta_H2-2` and boundary data are not the spacetime scalar inverse
`(-Box+3)^(-1)` or its discontinuity. The initial scalar ADM result is
a necessary normal-data check, not a substitute for these causal kernels.

There is a further source-window qualification for the actual contour.
For an unsmeared boundary insertion the upper limit in (4.36) is that
insertion's time. Smearing the boundary probe generally gives a
superposition of different upper windows, not one common sharp window
times the already smeared commutator. Equations (6)-(21) can be applied
insertion by insertion, or to a correctly derived combined source.
The common lower endpoint then contains the actual smeared initial
stress used in (18). One must not delete the upper-source terms by
replacing an advanced leg with a globally homogeneous commutator after
the probe time, or interchange the upper boundary and conformal-boundary
limits without proof.

## Exact Missing Gate

The primary
[2512.11754v2](../data/derived/holographic-model-audit-v1/2512.11754v2.txt)
equation (4.28) defines a causal discontinuity and identifies it with a
Fock-space commutator. Equation (4.29) declares TT gauge; (4.31)-(4.33)
then use homogeneous Einstein modes and their gravitational symplectic
completeness. Neither TT indices nor absence of a spacelike cut equates
that physical-mode construction with the causal York inverse domain
specified in (2)-(3).

Appendix E genuinely includes an interaction vertex on the real-time
fold and distinguishes causal from Euclidean Wightman contributions.
It does not explicitly derive the scalar/vector endpoint completion
(18) or its boundary current (21). A pure homogeneous-mode covariance
has zero initial Einstein constraints after any well-defined fixed-mode
fold; the mechanism above instead uses a nonzero projector discontinuity.
Those are different kernel/domain statements, not different numerical
representations of an already proved common object.

The smallest remaining field-identification gate is therefore:

1. Specify the actual causal continuation and operator domain of the
   paper's `G_C`, including its scalar/vector/contact sectors and the
   normalization linking its vertex to `E[h]=8piG tau`.
2. Derive its full initial normal Ward identity for the correctly
   windowed actual source. Separate the calculable lower term (18)
   from the upper, spatial, and conformal-boundary terms; do not infer
   their vanishing from the lower contact.
3. Match the resulting finite identity, including (21), to the prepared
   Euclidean leg and the gravitational cutting form before removing
   contour cutoffs.

The York algebra, the finite scalar-Einstein face identity, and the
conditional lower Cauchy block are established here. The complete
kernel/cut identification, positivity on the physical quotient, original
contour common limit, modular integral, and any selected-diagram or
entropy value remain unresolved. No further task is started.

## Implementation Evidence and Closeout

The frozen
[finite-face report](../data/derived/holographic-bulk-causal-projector-v1/report.json)
records a passing result. The parent reports eight gates, replay, and
four tests passing, with bulk/face relative error `2.906e-12`, source
refinement `3.789e-12`, and grid refinement `7.941e-11`; dropping the
spatial faces changes the result by `42.418%`. This supports the finite
separated identity (19), not its extension to the initial contact.

The separate
[contact report](../data/derived/holographic-bulk-projector-contact-v1/report.json)
and the parent's three reported passing tests check scalar oscillator
jets, the AdS covector intertwiner, the full contact tensor with
negative controls, and actual-probe normal stresses at three points.
They support the isolated scalar/vector Cauchy mechanism (14)-(18).
They do not remove the upper term in (18a) or identify the full-window
metric operator. These reports were inspected read-only; none of the
parent's calculations or tests was rerun here.

The bounded closeout is therefore the common-domain York identities,
all pieces of the conditional lower contact, and the finite-face/source
boundary identities. The stronger full-window diagnostic (22) is
explicitly unestablished and is not part of this closeout's conclusions.

## Read-Only Provenance

Inspected inputs and SHA-256 digests:

```text
data/derived/holographic-bulk-inverse-v1/hep-th-9902042v1.txt
4692cfce252e0cfe204851f2d507a6cc38ac22c1280d1fcc3ae43420412d65de
data/derived/holographic-model-audit-v1/2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
docs/holographic_bulk_covariance_review_20261004.md
c3ea12f7f083cb5744f345b6ac02d21da1e62806d100b2f61b0fd5a9bac8f235
docs/holographic_bulk_unprojected_cut_review_20261004.md
cfefeda2739fde5b0df482befadfa96f2c807c3f291155a9974e053294bd5fe0
docs/holographic_bulk_kernel_constraint_review_20261004.md
380cb55e13e4ce4e731e888e5c67c4622065f72e068afed029ad6c0332279fc4
data/derived/holographic-bulk-causal-projector-v1/report.json
8112a38c28eea4c8df79c9b3fd5081ca6023bf9abbbe26ee30dcdc299a84c2ed
data/derived/holographic-bulk-projector-contact-v1/report.json
3e81006585e1ebeb9c63b51cc05ad3725dc2cda4d22b7a2ec239707a35169405
```

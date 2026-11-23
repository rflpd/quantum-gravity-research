# Leading Matter Entropy Shape: Independent Review

October 4, 2026. Bounded internal AI analytic review, not external peer
review. The earlier gauge-source review and all parent computations are
read-only. This document and the explicitly authorized primary-source
archive listed below are the only new artifacts of this review.

## Decision and Qualification

The proposed radius-family first-law control is correct. Its measure,
stress-coordinate conversion, shape profile and signs agree, and the
actual normalizable, Euclidean-gapped preparation produces no extra
asymptotic anchoring term. This establishes an independent integrated
entropy derivative, not an arbitrary-profile theorem.

For arbitrary smooth compact normal profiles, the canonical minimal
scalar prescription gives the following qualified derivation:

```text
delta s_p(Y) = -2pi integral_0^infinity dp delta<T_pp>
             = k F_p(0,0,Y)/(8G),
delta s_m(Y) = -2pi integral_0^infinity dm delta<T_mm>
             = k F_m(0,0,Y)/(8G),       k=-3G/sqrt(2).             (1)
```

No QES equation is used to set this coefficient. Below, canonical Wick
contraction fixes the stress, a model-specific fixed-background map
reduces the modular-shape question to a flat Dirichlet scalar, and a
local Wick estimate addresses the half-sided cutoff term in Ref. [30].
The estimate applies to the canonical continuum/point-split prescription;
it is NOT a proof for arbitrary brick-wall boundary conditions. Transfer
to a different entropy regulator requires matching its cut-local terms
or proving the uniform bound specified below. That is the precise
remaining regulator gate, not a demonstrated failure of (1).

In particular, replacing minimal stress by improved stress without its
cut term gives exactly one third of (1). The effective conformal mass
does not authorize this replacement. A free horizon-algebra argument
is not needed here and its null-zero-mode/completeness issues are not
claimed solved. The result is leading in the preparation and at order
G^0 in matter entropy, not the full order-G entropy calculation.

## State, Density and Order

Use unit-radius AdS3, the AdS vacuum, standard Delta=3/2 reflecting
boundary conditions, and the minimally coupled real scalar with
m^2=-3/4. The angularly uniform actual source is the smooth compact
preparation in the [source protocol](holographic_bulk_source_compact_protocol_20261001.md).
It has a strictly positive Euclidean preparation gap. Ket and reflected
bra are both included. Vacuum subtraction and vacuum normal ordering
are held fixed. No order-G primary mixing or interacting state map is
being inferred.

Write delta for the first preparation variation, suppressing its small
parameter. On the unperturbed bifurcation geodesic define the density by

```text
delta_shape(delta S_bulk)
    = integral_X dY [delta s_p(Y) delta X^p(Y)
                     +delta s_m(Y) delta X^m(Y)].               (2)
```

Here p=x+t and m=x-t are regular right-wedge null coordinates,
g_pm=1/2 at X, and xi=2pi(p partial_p-m partial_m). Both affine
parameters increase away from X along their respective future/past
horizons. Tangential displacement is reparametrization, not a third
independent entropy gradient. The actual reflected preparation has
delta s_p=delta s_m, but the two-sign derivation does not assume it.

For every fixed region, the vacuum first law is
delta S=delta<K_vac>. The vacuum-subtracted relative entropy has no
linear state variation. To differentiate this statement in shape one
needs a common cut prescription and a differentiable family of local
algebras/states. The source gap gives smooth state-dependent two-point
jets at the cut; it does not, by itself, specify entropy counterterms.

## Canonical Stress Without a QES Input

The [Fock protocol](holographic_bulk_fock_constraint_protocol_20261004.md)
fixes the pair normalization, including the ordered-pair and bra factors.
Equivalently its free bulk-to-boundary generating function gives

```text
delta W(X,X') = -1/(sqrt(2) pi)
     integral d^2b J(b) u(X|b)^(3/2) u(X'|b)^(3/2),
F(X) = integral d^2b J(b) u(X|b)^3,
delta<:phi^2:>(X) = -F(X)/(sqrt(2) pi).                         (3)
```

Branches are continued from the gapped Euclidean preparation, with the
reflected terms paired. Formula (3) is a vacuum-to-pair Wick identity,
not a prescription defining stress through a metric Hessian. In
particular the minimal null stress is obtained by differentiating each
factor once. On m=0 the actual ball-to-Rindler kernel is

```text
u = a/(A+pB),        a=tan(pi/8),
A = cosh(Y)(a^2+b_x^2+b_tau^2)-2a sinh(Y)b_x,
B = (b_x^2+b_tau^2-a^2)/2 - i a b_tau.                         (4)
```

Consequently, for each source point,
`(partial_p u^(3/2))^2=(3/16) partial_p^2(u^3)`. Thus

```text
delta<T_pp> = -3 F_pp/(16sqrt(2)pi) = k F_pp/(16piG).          (5)
```

The past calculation is its reflected counterpart. The affine null
component has neither a metric-proportional mass term nor a connection
correction to F_pp. This establishes the stress coefficient directly
from the free pair and agrees with, rather than assumes, the frozen
Hessian stress representation.

Here is a uniform endpoint improvement over a merely fixed-Y argument.
Compact support and |b_tau|>=delta>0 imply, for positive constants
depending on that support and on fixed a,

```text
c cosh(Y) <= A <= C cosh(Y),    |B|<=C,    |Im B|>=a delta,
|A+pB| >= c' (A+p),                         p>=0.              (6)
```

For the last inequality divide by A and minimize
`|1+uB|/(1+u)` on the compactified u>=0 and compact allowed B set.
There is no zero, including at u=infinity. Differentiating (4) under
the finite L1 source integral therefore gives

```text
|partial_p^j F| <= C_j ||J||_1 (cosh(Y)+p)^(-3-j), j=0,1,2,
integral_0^infinity |delta<T_pp>| dp <= C cosh(Y)^(-4).        (7)
```

The same bounds hold on the past horizon. They prove the vanishing
endpoint F_p(infinity), absolute flux convergence, and transverse
integrability even with a cosh(Y) weight. No source singularity is
crossed. This is a fixed actual-source statement, not a simultaneous
source-gap-to-zero limit.

## What Ref. [30] Does and Does Not Supply

The primary text is [1605.08072v1](../data/derived/holographic-bulk-entropy-shape-review-v1/1605.08072v1.txt),
Faulkner, Leigh, Parrikar and Wang. Its (14) contains a half-sided
modular-operator variation plus a pullback commutator. Its (70)-(74)
explain cancellation against the state pullback in the physical
fixed-state expectation. Section 4, near (78)-(80), proposes a covariant
AdS extension for the FULL modular Hamiltonian, motivated by the AdS
boost Killing field. It is not a separate proof of the half-sided
entropy statement needed here. Appendix A, (104)-(109), explicitly
retains the possibility of a half-sided cutoff contribution.

For orientation, Ref. [30] uses x^+=t+x=p and x^-=t-x=-m. Its
future term is `-2pi integral zeta^+ T_++`; its past term is
`+2pi integral zeta^- T_--`. Since zeta^-=-delta X^m, the physical
shape coefficients in our convention have MINUS signs on both horizons.
There is no factor of two from the use of g_pm=1/2. A spatial inward
translation has delta X^p=delta X^m>0, which is a useful sign check.

One must vary both the pulled-back density matrix and the pulled-back
modular operator. Their algebra-pullback commutators cancel by the
stress Ward identity. An extension of the shape vector can be supported
near the cut, disjoint from the gapped Euclidean insertions and the
physical AdS boundary. This works insertion by insertion in (3), then
under the compact source integral. Freezing the pulled-back state while
discarding the operator commutator would not be the fixed physical
state calculation. Complete null energy vanishing on vacuum-to-pair
matrix elements also does not determine either half separately.

## Fixed-Background Flat Reduction and Its Cut Gate

First apply an AdS isometry taking the ball wedge to a Poincare wedge.
Denote the resulting coordinates by (t,x,z), z>0. On this FIXED metric,

```text
g=z^(-2) eta,        phi_AdS=z^(1/2) phi_flat.                  (8)
```

The minimal equation with m^2=-3/4 becomes the massless flat equation.
Its standard Delta=3/2 boundary condition becomes Dirichlet at z=0.
The Klein-Gordon symplectic form is preserved, and the AdS vacuum
two-point function becomes the flat Dirichlet image two-point function.
This identifies fixed-background free field algebras and their state,
not their responses to arbitrary metric variations. The wedge vacuum
has boost modular flow by Euclidean angular quantization; the wall
preserves those boosts.

Use first a compact transverse profile with support z in [z0,z1],
z0>0. The deformation extension vanishes near the reflecting wall.
The flat modular-response contour and Ward argument then have no
physical-wall stress flux or variation of a wall source. The wall image
part of the propagator is smooth in a neighborhood of this cut support.
Any vacuum normalization or local state-independent subtraction drops
out of the linear state variation.

There is a particularly useful local check on the dangerous term (104).
Let epsilon be the entangling-cut excision scale. For the canonical
flat massless stress, every field in T is differentiated. Wick's
theorem for the pair tangent (3) says the state-dependent connected
T-T singularity has one differentiated vacuum contraction and one
differentiated smooth delta W. Thus on a compact cut neighborhood

```text
|delta <T(x) T(y)>_connected| <= C |x-y|^(-3)+C,
C controlled by the local C^2 seminorm of delta W.             (9)
```

Double singular contractions are vacuum terms and disappear in this
state variation. There is no undifferentiated phi^2 term with a more
singular coefficient in this canonical Wick contraction. This is a
stronger input than merely saying the state is Hadamard.

Move the undeformed half modular integral to the opposite Euclidean
ray, keeping its anchor. Its boost weight is proportional to the
distance rho from the cut. With u the transverse separation, the
potential near-cut contribution is bounded by a constant times

```text
epsilon integral_0^L d rho rho integral_(-L)^L du
             [(epsilon+rho)^2+u^2]^(-3/2)
 <= 2 epsilon integral_0^L rho/(epsilon+rho)^2 d rho
 = O(epsilon log(1/epsilon)) -> 0.                             (10)
```

Smooth separated pieces vanish at least as epsilon. The compact
preparation gap bounds the derivatives entering C; the physical-wall
image is nonsingular here. This estimate permits arbitrary compact
profile functions and their fixed smooth extensions, not merely an
isometry-generated profile.

The precise qualification is important. Equations (9)-(10) use the
canonical continuum two-point function and a geometric point-splitting
or contour excision, with no additional cut interaction. They do not
prove uniform convergence of a different theory with a reflecting
BRICK WALL placed at distance epsilon from the entangling surface.
For that implementation one must bound its regulated state-dependent
T-T kernel by (9), including boundary layers, or compute its remaining
cut term. Ref. [30] expressly warns about this distinction. A prescription
adding a finite phi^2 surface operator is not covered by (10).

Under the canonical continuum prescription, (10) removes the specific
half-sided obstruction in the modular Ward derivation. Combining that
derivation, the pullback cancellation and the first law gives the flat
canonical half-horizon formula. This is the stated arbitrary-compact-
profile justification; it is conditional on using that prescription,
not on generalized extremality or an assumed horizon Markov algebra.

The density conversion back to AdS is worth making explicit. On the
future horizon let P=t+x, z=e^Y, p=P/z; z is constant on each generator.
At X, dY=dz/z and a normal displacement obeys delta P=z delta p.
Then

```text
T_AdS,pp = z^3 T_flat,PP,       dp=dP/z,
delta s_AdS,p = z^2 delta s_flat,P.                            (11)
```

These factors exactly convert the flat formula to the first line of
(1). The past factors are identical. This use of (8) concerns the
same canonical free algebra. It does not replace the actual minimal
gravitational stress by a conformally improved one.

## Explicit Improvement Falsifier

At fixed AdS curvature the conformal scalar with xi=1/8 and zero bare
mass has the same wave equation, but a different metric stress. For
this comparison, with vacuum subtraction understood,

```text
T_conf - T_min = xi (g Box - nabla nabla - 2g) :phi^2:,
T_conf,pp = T_min,pp - xi partial_p^2 :phi^2:.                  (12)
```

Using (3) and (5) gives exactly

```text
delta<T_conf,pp> = -F_pp/(16sqrt(2)pi)
                 = delta<T_min,pp>/3.                         (13)
```

For the same canonical null generator, integration by parts gives

```text
K_can = 2pi integral_cut^infinity dp (p-cut) T_conf,pp
           + 2pi xi :phi^2:(cut),
partial_cut delta<K_can>
      = -2pi integral_cut^infinity dp delta<T_conf,pp>
           + 2pi xi partial_cut delta<:phi^2:>
      = -2pi integral_cut^infinity dp delta<T_min,pp>.           (14)
```

The endpoint assumptions follow here from (7) and (3). The first
contribution in the second line is one third of (1); the displayed
contact contributes the remaining two thirds, with the PLUS sign
shown. This is an identity between representations of the same
canonical modular generator, not an instruction to add a nonminimal
Wald term to the minimal action.

The primary [Herzog-Nishioka paper](https://arxiv.org/abs/1610.02261)
identifies this general need to fix scalar modular boundary terms.
Our numerical factors and signs in (12)-(14) follow from the local
identities above, not from transferring a conformal-stress formula.
A finite alternative definition
`S_new=S_can+alpha integral_X delta<:phi^2:>` changes the normal
gradient by `alpha partial_normal delta<:phi^2:>` at this geodesic.
This is a concrete counterexample to a regulator-independent assertion
based only on the mass and source gap. It is not an ambiguity to be
silently inserted into an already fixed minimal canonical prescription.

## Independent Radius-Family First Law

Return to the ORIGINAL Poincare coordinates of the ball with radius a,
and hold the prepared global state fixed as a varies. At t_P=0,
rho^2=x^2+z^2, the wedge Killing field has
xi^t=pi(a^2-rho^2)/a. The slice measure and normal give

```text
delta<K(a)> = integral_(rho<a,z>0) dx dz/z
                    [pi(a^2-rho^2)/a] delta<T_tt^P>,
d_a delta S(a) = pi integral_(rho<a,z>0) dx dz/z
                       [1+rho^2/a^2] delta<T_tt^P>.            (15)
```

The moving-circle contribution vanishes because xi^t=0 there. No
derivative of the state is taken. An isometry which fixes the reference
domain instead must transform the state as well; dropping that change
would be a different calculation.

The global-to-Poincare conversion is also correct. At t_P=0,

```text
partial_tP T = 2/(1+rho^2),
partial_tP R = partial_tP Phi = 0,
R^2 = [(1-rho^2)^2+4x^2]/(4z^2),
delta<T_tt^P> = [2/(1+rho^2)]^2 delta<T_TT^global>(R).          (16)
```

There is no missing time-space component in (16); its coordinate
Jacobian entries vanish on this slice. Rotational invariance removes
the remaining Phi dependence of the actual expectation.

Parametrize X by x=a tanh(Y), z=a sech(Y). The positive spatial
normal of the reference right wedge points INTO the half-disk.
Increasing a displaces the circle in the opposite direction, so

```text
delta X^p=delta X^m=-cosh(Y) delta a/a,
d_a delta S(a)=-1/a integral dY cosh(Y)(delta s_p+delta s_m).   (17)
```

This verifies the parent's sign, normalization and use of the fixed
state. The profile is not compact in Y; it must not be inserted into a
compact-profile theorem without an endpoint argument. Equation (7)
provides precisely the required integrable majorant for the flux side.
On the spatial side a normalizable Delta=3/2 pair has
delta<T_tt^P>=O(z), uniformly on compact x intervals and for a near
the fixed positive value. Hence T_tt^P/z is bounded at z=0. First
work at z>=epsilon, differentiate, and then remove epsilon. The omitted
strip is O(epsilon). There is no finite state-dependent anchoring term.
This reasoning excludes nonnormalizable boundary sources at real time,
alternate boundary conditions, and a source gap collapsing in the limit.

The radius control by itself fixes only the weighted moment (17).
Infinitely many local functions have the same moment; agreement cannot
replace the compact-profile Ward analysis or settle every cut scheme.

## Relation to the Second Charge, Not a Cancellation

After the independent entropy step, combine (1) with the fixed vector
V=-(k/2)grad F. At X its normal components are V^p=-k F_m and
V^m=-k F_p. Therefore

```text
(V^p delta s_p+V^m delta s_m)dY
       = -k^2 F_p F_m dY/(4G)
       = chi_V(Lie_xi(h+Lie_V g))|X.                           (18)
```

The last equality uses the increasing-Y orientation and the fixed-vector
EH convention of the frozen
[gauge-source review](holographic_bulk_gauge_source_review_20261004.md).
It is an equality of densities in that convention. It neither changes
the sign of an inner boundary nor removes the other charge and the
two stress contractions in the finite gauge transformation. A complete
entropy expansion must still track mixed-variation factors, metric
dependence, the actual generalized surface, and all boundary terms.
This review does not claim a selected-diagram cancellation or solve the
printed (3.42)-(3.43) sign issue.

Nor does it compute the second shape variation of area. In particular
no gradient-only normal Jacobi operator has been assumed: ambient AdS
curvature and the HW coordinate pullback must be retained in a future
complete shape ledger. The leading state derivative calculated here
does not settle that separate question.

## Fixed-Factorization Cocycle Obstruction

There is a distinct, precise limitation on transferring this result to
the matter form. The archived paper's (3.26)-(3.28) proposes an infinite
complementary cocycle limit, described as a purification with the
actual right restriction and the vacuum left restriction. At a fixed
factorization H=H_L tensor H_R, any pure vector satisfies

```text
spec_nonzero(rho_L)=spec_nonzero(rho_R).
```

A unitary acting only on H_L leaves rho_R fixed and conjugates rho_L,
so it cannot change either nonzero spectrum. A pure candidate with
rho_R=rho_R(actual) and rho_L=rho_L(vacuum) can therefore exist only
if the actual right density matrix is isospectral to the vacuum right
density matrix. This condition is also sufficient at the level of
Schmidt purifications, with the usual matching of supports.

At a finite regulator with finite entropies, nonzero
`S(rho_R(actual))-S(rho_R(vacuum))` immediately excludes it. The
reported nonzero linear entropy coefficient
`delta S(a)=-0.0006034558634651201` applies this test to sufficiently
fine regulators IF their first-law coefficient converges to the
canonical value in (15). The continuum number alone is not a proof
about every possible finite regulator. At such a fixed regulator,
isospectrality would force this coefficient to vanish.

The obstruction also rules out a norm limit of these pure vectors,
or a trace-norm limit of their rank-one density matrices, with the
stated marginal properties. Partial trace is trace-norm continuous,
and nonzero eigenvalue lists are continuous in trace norm. In infinite
dimensional type-I systems the spectral statement remains the safe
one; entropy continuity is not automatic and is not needed for it.

This does NOT refute a weak local-algebra or type-III construction.
There need be no left/right density matrices or Schmidt decomposition
there, and entropy can escape the observables controlled by a weak
limit. The paper already phrases its relaxation condition (3.25) in
terms of local expectation values. That is weaker than norm convergence
of a purification. A weak limit can also fail to remain a pure normal
state in the chosen representation.

The smallest missing condition for using this construction in the
matter two-form is a specified topology and order of the regulator,
large-cocycle-time and state/shape derivative limits. In particular,
local convergence of observables does not justify taking the Berry
connection limit in (3.29), differentiating it, or discarding a term
supported at the original entangling surface. No new cocycle or finite
Schmidt computation is undertaken here.

## Evidence and Remaining Scope

The parent [entropy-shape report](../data/derived/holographic-bulk-entropy-shape-v1/report.json)
was read, not rerun. It records twelve passing gates. In particular its
canonical spatial first-law derivative is -0.002007248086001023 and
its integrated horizon answer is -0.0020072480859990266. It also
records the agreement of integrated V delta s/G with the earlier
nonzero second charge. These are independent numerical checks of the
normalization and the integrated consequence, not premises of (3)-(18)
and not a numerical test of all local profiles.

The separate [refinement protocol](holographic_bulk_entropy_shape_refinement_20261004.md)
was also read. It correctly separates cutoff from quadrature changes
and tests the improvement contact with independent canonical modes.
The parent's subsequently reported six passing supplement gates are
not a substitute for the regulator and local-profile qualifications;
this review does not rerun them.

Verified identities: the canonical pair null-stress coefficient; both
horizon signs; the uniform actual-source endpoint majorants; the
minimal/improved one-third falsifier and correcting contact; the
radius-family measure, Jacobian and anchoring limit; and (18) subject
to the explicitly stated entropy prescription.

Assumptions kept visible: the canonical free local algebra and vacuum;
minimal metric coupling; standard reflecting quantization; smooth
continuum source with fixed positive preparation gap; and the ordinary
canonical continuum cut prescription with no extra scalar cut coupling.
Within it, (9)-(10) supply the local half-sided UV estimate needed by
the modular Ward derivation. For a different regulated implementation,
uniform control of its cut boundary layer remains to be proved or its
finite contact matched. Nothing here proves a regulator-independent
half-sided theorem for general interacting curved-space QFT.

Not done: a horizon-algebra completeness/zero-mode theorem; all-order
matter entropy; the original six-dimensional common-limit diagram;
full SK identification; a complete HW/QES transformation; or the full
order-G entropy cancellation. No subsequent computation is initiated.

## Primary Archive and Read-Only Hashes

Ref. [30] was downloaded from `https://arxiv.org/pdf/1605.08072v1`
on 2026-10-04 UTC and extracted with `pdftotext -layout`. The version
is explicit; it is not an unversioned later replacement. Provenance
for the authorized new archive is recorded here rather than in a
separate new receipt file.

```text
data/raw/holographic-bulk-entropy-shape-review-v1/1605.08072v1.pdf
602b4de74c84ccc05adba8fdd9f99680cbadd5ddcac606f424a295bb3ae5e243
data/derived/holographic-bulk-entropy-shape-review-v1/1605.08072v1.txt
3c6915d3431035165c3d07eda7c7a06af672efb565f43d10a5a7452fafd7d4e4
data/derived/holographic-model-audit-v1/2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
docs/holographic_bulk_gauge_source_review_20261004.md
34c5ff5e6376dd4c51f10196e24c3bcc483a78f91c7ae867cdda9705e139797f
docs/holographic_bulk_metric_boundary_review_20261004.md
359f01791fa8ed074a48408e2851a945b1f0d6a50c90f94cf25f0c3f0af0f487
docs/holographic_bulk_fock_constraint_protocol_20261004.md
311f43f81213706395e3b4ac6454d96b74e2cb55893edc6e4e58d4a7984a6d9e
data/derived/holographic-bulk-entropy-shape-v1/report.json
31bb79fc58ec087c6696a00ef56349939cac8e8bfc902de46aaadca3a8131257
```

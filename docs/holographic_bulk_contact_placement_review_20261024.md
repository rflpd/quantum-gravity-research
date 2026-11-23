# Contact placement on the selected modular contour

2026-10-24. Bounded independent analytic sidecar. Only this file is owned
and written. No agents, numerical production, historical edits or handoff
edits. This review concerns placement and domains, not a new source-action
identity or a second derivation of the preparation variation.

**Finding.** The full double-Einstein contact has no support on the open
selected E/L product, with both points separated from the contour joins
and the Euclidean tip. Its restriction to the *closed* region is not fixed
by multiplying it by two sharp characteristic functions. The coefficient
`2 kappa` fixes the unsplit local Ward identity; it does not fix an
individual lower-join contribution. Below, (8)-(9) give the explicit
oriented face functional needed once the continued fields and their jets
are specified.

The parent's new radial representative is importantly different. Its
Poincare-plane contact is radially nonlocal. For an initial observation
inside the interval wedge it samples both modular angle zero and angle
pi. Equation (16) below isolates the latter, ordinary-cap contribution
with the original mean source. This confirms the geometric statement in
the candidate's last section, but **does not yet assign that Euclidean
initial contribution to a physical E/L diagram**. In particular, neither
`delta(tau_P-i t_P)` nor a half-delta at the lower join is a justified
continuation rule.

## 1. Inputs, notation and scope

Primary local text: [Bhattacharya--Parrikar, 2512.11754v2](../data/derived/holographic-citation-followup-v1/2512.11754v2.txt).
The relevant passages are:

- (4.25)-(4.30), extracted lines1443-1552: stress/composite legs, causal
  convention, and the selected E/L placement;
- section4.3, (4.39)-(4.44), lines1651-1778: regular/excess regions and
  contour deformation;
- Appendix E, lines2424-2465: causal mixed leg and cancellation of its
  Euclidean *interaction* vertices;
- Appendix F, (F.1)-(F.6), lines2469-2530: the exchanged E/L placement
  and both-fold placement. The end of section4.3 points to Appendix F;
  Appendix E is the separate time-fold explanation;
- (4.68) and the paragraph following (4.73): the sourced gravitational
  current has a matter-volume term as well as the surface term.

The full-kernel identity being placed is the
[AdS3 sewing review](holographic_bulk_ads3_sewing_review_20261024.md), (3),(11):

```
C_E := E_X E_Y D_E = 2 kappa E_X delta_sym(X,Y),
kappa=8 pi G.                                                (1)
```

This is an identity of distributions on smooth compact interior tensor
tests. It is an identity for **two Einstein derivatives of the inverse**,
not a decomposition `D_E = D_separated + C_E`. Inserting `C_E` as an extra
graviton propagator in (4.30) would change the calculation and its units.
Source contractions or integration by parts that expose (1) must retain
their transferred operators and faces.

Other checked local inputs are the [selected-source gate](holographic_bulk_crossed_metric_modular_gate_20261024.md),
[physical-action review](holographic_bulk_physical_action_review_20261004.md),
[normal-operator construction](holographic_bulk_interior_normal_results_20261015.md),
[free scalar continuation](holographic_bulk_scalar_spectral_argument_20261024.md),
and [original modular-source dictionary](holographic_bulk_modular_source_results_20261009.md).
The new [radial-contact candidate](holographic_bulk_radial_contact_candidate_20261024.md)
is reviewed here only for its geometric placement. Its action, admissible
Lorentzian inverse, source sign and ordering-polynomial algebra are the
parent's/other reviewer's tasks. The [accepted radial form](holographic_bulk_radial_symmetric_form_20261024.md)
is an equivalence on its conserved-source domain, not on arbitrary
region-windowed tensors.

First keep a finite spatial domain, separated from conformal infinity and
the Euclidean fixed locus/RT geodesic, with smooth spatial test cutoffs.
Keep a positive common point/coincidence regulator for the actual scalar
and metric source contractions. Statements below about sharp time windows
are weak distributional statements against smooth tests, not assertions
that products of two singular boundary values already exist. Removing the
spatial/horizon cutoffs and taking the actual modular integral are separate
requirements. Pairings for analytic continuation are bilinear; real-test
formulae extend complex linearly, without inserting complex conjugation
into a holomorphic contour manipulation.

## 2. Exact support before continuation

For alpha>1 set `beta=2 pi alpha`, `b0=2 pi`. The contour is initially the
Euclidean circle, with `0` identified with `beta`. Define

```
R=(0,b0),       X=(b0,beta),
J_A={b0},      J_B={0=beta}.                                 (2)
```

Here X denotes the **excess time region**, not a bulk point. Spatial
arguments in the following table must also coincide for the contact (1).

| Paper placement | Region product | Support of (1) on compact tests in that open product |
| --- | --- | --- |
| T1 | R x R | bulk diagonal within R |
| T2, selected mean attachment | R x X | empty |
| T3, exchanged mean attachment | X x R | empty |
| T4 | X x X | bulk diagonal within X |

Proof: `E` is a local differential operator, so applying it to the delta
does not enlarge its support. Compact tests in disjoint open regions
have no intersection with the diagonal. This remains true for every
derivative of the delta. On closures, the mixed products can meet the
diagonal at **both** `J_A` and `J_B`, not just the drawn split at `2 pi`.
Their radial and other spatial coordinates must still agree. The two
joins become the two banks of the initial Lorentzian slice as alpha tends
to one; this does not identify their orderings before the limit.

This does not say that the original `D_E` is zero in R x X. Its
nonlocal/separated part is precisely what is deformed in (4.42)-(4.44).
It also does not establish that the contact in T4 vanishes when the
undeformed excess region shrinks: the contour is first deformed, and
distributional endpoint terms need not be controlled by the length of
the discarded segment. The small-segment arguments in section4.3 and
Appendix F do not evaluate such endpoint extensions of (1).

At the Euclidean fixed locus, angular coordinates degenerate: distinct
angle labels can represent the same spacetime point. The table is an
interior angular-chart result. It excludes a tip-supported term neither
by fiat nor by proof. A common smooth chart and the retained horizon
regulator are needed there; an angular delta formula divided by a
vanishing lapse is not an acceptable tip extension.

## 3. Why the sharp region pieces do not define a lower-join number

Take smooth periodic functions `r_epsilon+e_epsilon=1` approaching the
two characteristic functions in (2). For smooth tensor tests A,B the
well-defined region terms of the local identity are

```
C_ij(epsilon;A,B)
 = 2 kappa <r_i A, E(r_j B)>,    (r_R,r_X)=(r_epsilon,e_epsilon),
sum_ij C_ij = 2 kappa <A,E B>.                               (3)
```

The sum is independent of this partition. Individual limits need not
exist, and their finite assignments are not specified by (1). The
problem is differentiation of the windows, not the assigned value of a
Heaviside function at one point.

An elementary local calculation demonstrates the issue without positing
a gravitational counterexample. For the principal operator `-d_u^2`,
tests constant near a join, and `r=F(u/epsilon)`, `e=1-r`, the contributions
from that transition are proportional to

```
(1/epsilon) integral (F')^2 du  *  [[+1,-1],[-1,+1]].          (4)
```

For example, `integral r (-e'') = integral r r'' = -integral (r')^2`.
All transition terms sum to zero, whereas separate pieces depend on F
and diverge. In (1) the appropriate tensor principal symbol and `2 kappa`
multiply such terms. Equation (4) is a proof that a derivative contact
cannot in general be split by sharp windows without a prescription; it
is not a claim that these divergences survive for the actual contracted
source or the complete gravity-plus-source action.

Equivalently, one may redistribute a join-supported functional between
T1/T2 or T3/T4 without changing their sum or any open-region restriction.
The original regulated action and contour gluing must decide that
redistribution. There is no invariant rule giving T2 one half of (1).

## 4. Oriented continuation and the exact single-window face term

For a continued contour whose branches are E, forward `+`, and returning
`-`, contour locality means equality of **contour points**, not equality
of the real coordinate labels on two different sheets. In branch
coordinates with measures `dmu_a=j_a(t,q) dt d q`, define the delta by

```
sum_b integral dmu_b(Y) delta_C^{ab}(X,Y) f_b(Y)=f_a(X).
```

Away from joins, `delta_C^{ab}=delta_ab delta(t-t')delta(q-q')/j_b`.
In Euclidean-time convention `tau=i t`, a forward/returning integral
written with t increasing from0 to s has factors `+i/-i`, respectively,
in j (as well as its volume density). Thus the return delta has the
opposite oriented normalization. A convention that moves those factors
into the action has to move them in the inverse identity too. Wick
rotation of tensor time indices remains necessary.

An off-diagonal branch kernel is not assigned an instantaneous
`delta(t-t')` merely because its coordinates coincide. The contour delta
vanishes on E/+ and +/- open products; diagonal branch ordering, its
derivatives and the gluing supply contact equations. This is a statement
about a local action inverse on a specified contour, **not** a completed
construction of that inverse from (1).

For both signs of s define an oriented fold window

```
w_s(t)=Theta(t)-Theta(t-s),
integral w_s f dt = integral_0^s f dt,
w_s'=delta_0-delta_s,     w_s''=delta'_0-delta'_s.            (5)
```

Thus the initial and terminal faces have opposite signs, also when s<0.
For the Euclidean circle the corresponding identity is

```
partial_tau 1_R=delta_{J_B}-delta_{J_A},
partial_tau 1_X=delta_{J_A}-delta_{J_B}.                     (6)
```

For an explicit weak face formula, use a local coordinate t normal to a
face and absorb the tensor pairing and volume density into the operator
`L=mu E`. Write it in left-coefficient form

```
L=P2 partial_t^2+P1 partial_t+P0.                            (7)
```

P2 is an algebraic matrix; P1 can include tangential derivatives; P0
contains no time derivative. All are smooth on this regulated chart.
For a smooth B, a scalar window commutes with their tangential actions,
and

```
[L,w_s]B = P2(w_s'' B+2w_s' partial_t B)+w_s' P1 B.          (8)
```

In a fixed component basis and coordinate tangential measure, testing
(8) against A gives exactly

```
<A,[L,w_s]B> = J_0(A,B)-J_s(A,B),

J_t(A,B)=integral d q [
 A . P2 partial_t B - (partial_t A) . P2 B
 + A . (P1-partial_t P2) B ]_t.                             (9)
```

The identity follows from `<delta'_t,F>=-F'(t)`; it includes the derivative
of P2 and therefore the density/coordinate dependence. With spatial
faces, the tangential integrations by parts also have their own boundary
terms. For formally self-adjoint L, (9) is the integrated Green current
in this convention: the bulk Green identity gives `J_s-J_0`, whereas
commuting the window gives `J_0-J_s`. This fixes the lower/upper signs
without choosing a half-delta. For `L=-partial_t^2`, it reduces to
`J=A'B-A B'`, an immediate sign check.

Equations (8)-(9), multiplied by `2 kappa` when applying (1), fix the
single-window local contact action **conditional on A,B and their
continued Cauchy jets**. They do not make a second discontinuous window
a valid test, or turn J into the selected entropy diagram. At the
initial join the Euclidean and Lorentzian normal derivatives are related
by `partial_t=i partial_tau` plus the tensor index map. At the upper turn
the external Q insertion can change the gluing. These data, constraints,
and any explicit source variation determine which J enters the mixed
physical leg. The number `2 kappa` alone cannot supply them.

Appendix E's Euclidean-vertex cancellation applies to its interaction
contribution with independent free metric/matter algebras. As the prior
physical-action review already established, it is not an evaluation of
an initial constrained/dressed mixed bracket. No existing accepted York
Cauchy result is reopened here.

## 5. Applying the support test to the actual mean sources

Keep the attachment b,b at the first vertex and c,c at the second. In
the bulk-only notation these are `K_b=sqrt(2) S(L_b,L_b)` and
`K_c=sqrt(2) S(L_c,L_c)`, with the commutator/discontinuity applied to the
*composite* second leg. The physical insertion completion includes the
already derived normal/preparation variation. It is not the crossed
tensor `S(L_b,L_c)`.
The candidate's full source convention `Kfull_b=-T_bb` is retained below;
no new variation is added to it.

For orientation, the already established canonical interaction piece is
`D_EL,int=-(1/4) integral_E integral_0^s K_bulk,E,b D_W K_bulk,C,c`.
The coefficient includes the canonical half vertices and the paper's
`i Disc` convention. Completing the metric-dependent insertion requires
placing its source terms on the same contour. The Euclidean identity
for Kfull alone does not prove that replacing the two bulk legs by full
source legs leaves this individual region-labelled contribution
unchanged. Equation (16) below uses the full b source as prescribed by
the candidate, without asserting that unproved replacement.

For purposes of (3),(8), these are first regulated and multiplied by
smooth compact test cutoffs. The unregulated causal leg need not be a
smooth test. Its light-cone distributions must be paired before a
coincidence/face limit; separated-point scalar values do not define that
product. Distinct external labels b and c do not make the two bulk stress
supports disjoint. Their propagated scalar legs extend beyond the
preparation caps, including to the initial slice.

There is a useful stronger statement for the **explicit preparation
variation itself**. In the original Poincare coordinates (y,x,z), its
metric support for a ket lies at `y<=-d`, `0<z<R`, with
`d=GAP/2>0`; the bra has `y>=d`. This follows from the retained
`f_b=chi_- H_ell`, and from the normal-coordinate tails

```
xi^z(z)=(z/2) integral_0^z Hzz(r)/r dr,
xi^i(z)=integral_0^z [Hzi(r)-(z^2-r^2)partial_i Hzz(r)/(4r)] dr.
```

A metric variation at r can affect an operator point at z only for
`0<r<=z<=R`, at the same (y,x) before the original heat/cap smearing.
It is not a metric insertion just at z=R or just at the boundary. Heat
smearing has spatial tails, and its cap mask, not a point label, supplies
the Euclidean-time gap.

For the interval [-a,a] the Euclidean modular angle, oriented with
positive y, can be written

```
tau_R(y,x,z)=arg[ a^2-x^2-y^2-z^2 + 2 i a y ] mod 2 pi.      (10)
```

One direct check uses the Euclidean rotation generator

```
K_E^y=(a^2+y^2-x^2-z^2)/(2a),
K_E^x=y x/a,   K_E^z=y z/a:     K_E(tau_R)=1.
```

On `|y|>=d`, the angular distance from the zero/2pi join is at least
`2 arctan(d/a)`. Indeed, at fixed |y| the smallest distance occurs at
x=z=0, where the complex number in (10) is `(a+i y)^2`; increasing
x^2+z^2 moves the phase towards pi. Therefore the original unflowed
explicit cap/preparation vertex has no support at that lower join,
including along its radial dressing tails. This does **not** set
`K_b` or the full metric response to zero there: their propagating bulk
stress is nonzero away from the preparation support. It also does not
settle the continued c insertion or the real-time constraint bracket.

## 6. Challenge of the new radial-contact candidate

The [candidate](holographic_bulk_radial_contact_candidate_20261024.md), (2),
has the source-equivalent radial kernel

```
D_rad,ij,kl(z,X;r,Y)
 = -2 kappa P_ij,kl delta^2(X-Y)/max(z,r)^2.                 (11)
```

The indices i,j run over the two Euclidean Poincare boundary directions;
they are not two Lorentzian spatial indices. This kernel is **not** (1):
its support imposes y_X=y_Y and x_X=x_Y, but allows z_X different from
z_Y. Its derivatives and the ordering polynomial in candidate (4) are
also supported at equal Poincare boundary coordinates, not necessarily
at equal modular angle.

In fact, along a fixed (y,x) radial line,

```
partial_z tau_R = 4 a y z /
 [(a^2-x^2-y^2-z^2)^2+4a^2 y^2].                            (12)
```

For nonzero y this is generally nonzero: even in the entirely Euclidean
interior the radial kernel couples different modular angles. Thus the
open-region table for the *bulk-diagonal* contact cannot be applied to
this kernel.

Now fix Y=(0,x,z) on the initial right-wedge slice,

```
|x|<a,   0<z<r_*(x),      r_*(x)=sqrt(a^2-x^2).             (13)
```

The restriction of (11) with only Y fixed is well defined on smooth
Euclidean X tests: it is `delta(y_X)delta(x_X-x)` with r_X still free.
Do not additionally restrict X to y_X=0 before testing it. Formula (10)
then proves

```
0<r_X<r_*:     tau_R(X)=0 mod 2 pi,
r_X>r_*:       tau_R(X)=pi,
r_X=r_*:       Euclidean fixed locus; angle undefined.       (14)
```

In an angular chart away from r_*, the conversion of `delta(y_X)` has
the absolute Jacobian `|K_E^y|^-1=2a/|a^2-x^2-r_X^2|` at either zero
of y_X. The zero-angle term is a distribution on the *circle*, not two
independent deltas at 0 and2pi. Converting to coordinate charts on the
cut circle requires the endpoint prescription of sections3-4. The
pi-angle term is interior to the regular Euclidean cap. Full transformed
tensor components and the spatial measure must also be carried along;
the Jacobian is not a standalone horizon formula. It is singular at
r_*, exactly where the angular chart ceases to be valid.

This **accepts the parent's geometric claim**, with a specific consequence:
a kernel point at the lower join Y can couple to a point in the *middle
of the Euclidean cap*, at angle pi. This is not a coincidence of both
vertices at the identified join, and not a violation of the locality
statement for (1).

For the candidate source `A_b=(Kfull_b)_ij` and its pairing measure
`dr d^2X r A_ij h_ij`, equation (11) gives its proposed Euclidean
half-source response

```
C_rad,b(z,x)=-kappa integral_0^infinity dr
                   r P(A_b(r,x,0))/max(z,r)^2.              (15)
```

For Y in (13), its exact geometric split is

```
C_rad,b = C_0,b + C_pi,b,
C_0,b = -kappa [z^-2 integral_0^z dr r P(A_b)
                       + integral_z^{r_*} dr P(A_b)/r],
C_pi,b = -kappa integral_{r_*}^infinity dr P(A_b(r,x,0))/r.   (16)
```

The cap-pi part is independent of the observation z in these Poincare
tangential components for fixed x and z<r_*. The original source tail
makes it convergent for fixed |x|<a; this is not a uniform estimate as
x approaches an interval endpoint. No new source, crossed attachment or
numerical approximation has entered. The explicit preparation stress
vanishes at y=0, but its presence in the *full conserved source* and
boundary completion cannot be dropped when using this representative.
The nonzero support of A_b there is the propagated scalar stress, not a
violation of the cap gap. No value or noncancellation of (16) is claimed.

The source moments entering the candidate's ordering term similarly
integrate over all r. Its delta derivatives require the appropriate
Poincare-time source jets and the full transformed distributions, not
just the two values in (14). This review does not duplicate the separate
check of candidate (5)-(7). Splitting a moment into two radial regions
and differentiating after an unqualified horizon limit can lose the
face terms; the common smooth-coordinate prescription must precede it.

**What (16) establishes:** an initial Euclidean cap response from the
actual b,b leg that would be lost by restricting all radial integrals
to the entanglement wedge. The potential partner remains the c,c causal
leg, not a b,c stress.

**What it does not establish:** an E/L Wightman kernel, its SK branch
weights, a contribution with a known sign to the lower gravitational
current, or the selected entropy coefficient. For Y at strictly real
modular time, `delta(y_X-i t_P(Y))` is not a distribution on the original
real Euclidean cap. A delta has no pointwise holomorphic continuation;
one needs the continued ordered inverse/constraint action. At finite
alpha the corresponding inverse and dressing on the replica geometry,
or an equivalent direct SK construction, must also be specified. The
alpha=1 Poincare formula alone does not provide that construction.

## 7. Modular transport and the conserved-source quotient

The metric-dependent radial operator has to be transported as an entire
observable. At initial Poincare time zero its points follow the bulk
interval Killing flow (where the chart is nonsingular)

```
r2=x^2+z^2,
D_s=(a^2+r2)+(a^2-r2)cosh(s),
t_s=a(a^2-r2)sinh(s)/D_s,
x_s=2a^2 x/D_s,    z_s=2a^2 z/D_s.                         (17)
```

The derivative at s=0 is
`K^t=(a^2-x^2-z^2)/(2a)`, `K^x=K^z=0`, and the complete vector field
has `K^x=-tx/a`, `K^z=-tz/a`. Thus points on a radial segment have
different Poincare-time velocities. The segment can cross the RT locus;
outside it the initial time velocity reverses. R=0.4 and a=tan(pi/8) do
not keep every radial segment with boundary label |x|<a inside the wedge;
the spatial Gaussian adds further tails. One cannot silently declare
the regulated operator to belong to the wedge algebra just from its
boundary center. The appropriate modular action on the full regulated
insertion needs specification; (17) is its geometric-flow check, not
proof that a half-sided modular Hamiltonian acts that way outside its
algebra. At D_s=0 another Poincare chart is needed.

For `phi=sqrt(z)psi`, the transported radial scalar part is
`-N integral w'(z) sqrt(z_s/z) psi(t_s,z_s,x_s) dz`, on its admitted
test domain. This follows by pulling back phi and retaining the original
z integration; resetting a constant-width regulator in the new chart
defines another operator. The original heat/cap/reflection factors and
the metric-dependent embedding must be transported too. This supports
the geometric caution in the [modular-transport proposal](holographic_bulk_scalar_modular_transport_next_20261024.md);
it does not establish its full source-integrated continuation.

There is a second, independent placement obligation for the new
representative. Its known equivalence is on **conserved complete
sources**. Region restriction usually destroys conservation:

```
nabla_a(w T^{ab})=(partial_a w)T^{ab}.                      (18)
```

For a change of metric representative by `2 nabla_(a v_b)`, integration
against such a source produces

```
<w T, L_v g> = -2 integral (partial_a w) T^{ab} v_b dV
                + outer spatial/conformal boundary terms. (19)
```

For the fold, (5) fixes both opposite time-face signs. A kernel
equivalence invisible on globally conserved sources can therefore
change a region-labelled diagram by these faces. The parent's FG
domain-restoring conversion is specifically outside the class one may
discard at every wedge boundary. Consequently one cannot apply the
source-saturated identity separately to T1,T2,T3,T4 without the
window/constraint/gauge boundary completion. This is a precise reason
why accepting (16) is not yet accepting a physical selected E/L term.

## 8. Precise unresolved datum and disposition

The next needed object is one common **continued region-and-join
prescription**, not another contact coefficient. In either a finite-alpha
construction or a direct SK action it must specify:

1. The branch-resolved inverse (including the radial constraint and
   derivative-ordering pieces) and its smooth corner/gluing prescription,
   with tensor Wick rotations and oriented normal momenta.
2. The original full b,b and c,c insertions on that contour, including
   the transported radial/heat/cap support. The original c Euclidean
   label remains in the modular weight; it is not a second imaginary
   shift of a supposedly pointlike real-time insertion.
3. The extension from conserved full sources to region-windowed sources,
   or the compensating face functional (19), together with initial
   constrained/dressed Cauchy data. Once these are given, (8)-(9) test
   the lower and upper face signs and jets without a guessed half-delta.
4. The matching limit at the Euclidean fixed locus, spatial faces and
   conformal boundary. The source-contracted current must retain the
   stress-volume term in (4.68), not just the horizon delta coefficient.

The exact new placement result is (14)-(16): a radial-plane contact has
an ordinary-cap pi component in the initial Euclidean b-leg. The exact
local-contact conclusion is (2)-(9): no open E/L support, two identified
initial banks, and an explicitly oriented but data-dependent face
functional. The two conclusions concern different distributions and
must not be conflated.

The candidate's last section is therefore accepted as a **Euclidean
geometric support warning and initial-leg decomposition**, qualified by
the horizon chart and conserved-source domain above. It does not by
itself support a completed selected E/L placement. Neither the local
contact nor the radial term demonstrates failure of the published
diagram. No full physical covariance, selected volume-and-surface
equality, new matter term, novelty or full-goal completion is claimed.

## Verification record

Read-only local verification found all 11 linked local inputs present.
An exact SymPy calculation, with real symbols a,x,y,z,s, gave zero for
each of these five residuals:

```
K_E(arg(A+i B))-1,                    A=a^2-x^2-y^2-z^2, B=2ay;
partial_z arg(A+i B)-4ayz/(A^2+B^2);
partial_s t_s-(a^2-t_s^2-x_s^2-z_s^2)/(2a);
partial_s x_s+t_s x_s/a;
partial_s z_s+t_s z_s/a.
```

For reproducibility, derivatives of arg were evaluated algebraically as
`(A partial_v B-B partial_v A)/(A^2+B^2)`, and the flow was exactly (17).
This checks coordinate geometry only, not a physical contour covariance
or a numerical source integral. The face identity follows directly from
the delta-derivative test rule stated above. No numerical campaign ran.

Input SHA256 at review:

```
radial_contact_candidate_20261024.md
d7e55c07bf51309d877104dfd0e1483a29d8be9a0cc15905dd3888356d97db09
ads3_sewing_review_20261024.md
9008f2fb617af76e99f80e384393e7c0deb9355e98b749fff2869d777c310a44
data/derived/holographic-citation-followup-v1/2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
```

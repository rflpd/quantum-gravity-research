# Original finite-source modular assignment: independent review

2026-10-25. Bounded continuation of the accepted coefficient-domain review.
Only this file is written. No agents, production integration, free-current
rechecks, or changes to the original source or frozen records.

**Accept the new same-source angular-kernel construction at its stated
fixed-background scalar/finite-transfer scope.** Its chart, source density,
ordered transfer insertion, action-source minus sign, and cosh modular
derivative are correct. An additional exact construction below connects it
to the old sinh-kernel dictionary: use the **midpoint of the two actual
endpoint angles**, and keep their relative angle inside a two-field
operator. This gives an explicit next source kernel for the selected
cap/fold calculation. It does not identify a scalar reduced density matrix
with the interacting gravitational or boundary density matrix.

An angle-pi point in the Euclidean chart is not an algebraic obstruction.
The obstruction is to collapsing this ordered two-point expansion to one
source-center angle, or applying the full Killing flow to an unprocessed
global insertion as though it were the one-sided modular action. Neither
the original source nor its complementary angular contributions should be
discarded to repair that mistake.

## 1. Inputs and conventions which are retained

The direct candidate is
[the source-kernel proposal](holographic_bulk_modular_source_kernel_20261025.md),
lines 8–138. The primary is the saved
[2512.11754v2 text](../data/derived/holographic-citation-followup-v1/2512.11754v2.txt):
sections 4.2–4.4, lines 1250–2099, and appendices E/F, lines 2423–2532.
Its setup, lines 1105–1237, supplies the reduced-density and modular
conventions needed to interpret those sections.

Use the actual interval `a=tan(pi/8)`, not a newly unit-sized interval.
The [original source dictionary](holographic_bulk_modular_source_results_20261009.md),
lines 17–45 and 49–79, already fixes:

```text
I_E(lambda)=I_E(0)+lambda integral db J(b) Q_b,
Q_b=(O_w(f_b)^2-C0_bb)/sqrt(2),
delta rho has the MINUS source-insertion sign,
S^(2)=d_lambda^2 S|0, not the coefficient of lambda^2.
```

The original ket centers and reflected bra, center weights, compact w,
heat width, cap mask, and the fixed background C0 are unchanged. In
particular `f_b=chi_- H_ell(.-b)` for a ket, with its original reflection
for a bra. Each occurrence of `s_b(X1)s_b(X2)` below has the SAME b;
the original J(b) is integrated only after that product is formed.
There is no freely chosen two-point source and no new physical bilocal
deformation. The two metric vertices of the selected mean graph still
have attachments b,b and c,c, respectively, not b,c at each vertex.
This is the distinction in the
[Gaussian-ledger review, lines 123–164](holographic_bulk_regulated_gaussian_ledger_review_20261024.md)
and [scalar spectral review, lines 178–200](holographic_bulk_scalar_spectral_review_20261024.md).

Below H means the unit-rapidity generator `K_R,0/(2pi)`. The symbol
`rho0=exp(-2pi H)/Z` denotes a faithful finite regulated scalar transfer
realization when matrix formulas are used. This finite-algebra derivation
does not assert that the existing radial/heat regulators themselves make
a continuum subregion algebra a finite tensor factor. In the full
gravitational calculation the corresponding cut kernel, constraints and
edge data must be supplied; they are not consequences of these matrices.

## 2. What the paper's selected placement actually assumes

Equations (4.9)–(4.13) use a single local double-trace insertion with one
Euclidean angle and a one-sided `K_R`. Section 4.2 then selects the
mean s-channel placement with a full Euclidean metric vertex and an
oriented real-fold metric vertex, (4.30), and cuts its graviton line on
the initial slice, (4.33)–(4.38). Section 4.3 obtains this placement from
T2, the regular/excess split (4.41)–(4.44). The cancellation of T3 and
the separate T4 placement are stated in appendix F. They are not a
license to omit source legs or contact vertices of an extended operator.

The source presently used is a square of an already smeared linear
observable. At finite regulators its two scalar endpoints have separate
angular coordinates. The paper's single external branch point must
therefore be replaced by the actual two-endpoint ordered insertion
before its contour argument can be applied. The old point-primary source
weight is an accepted calculation in its scope; it is not the finite-w,
finite-heat source kernel by itself.

Likewise the restriction of the cut from all Sigma to the right homology
surface in section 4.4, lines 1843–1869, uses locality/causal support of
the insertion and a gap in its commutator support. A spread-out,
imaginary-time-prepared operator does not inherit the same single-point
causal cone or the claimed positive `s_*(sigma)` merely from its center.
Any such restriction for its completed physical metric bracket has to
follow from the resulting algebra/constraints, not from that point label.

## 3. Full versus one-sided modular flow: the precise distinction

In a regulated factorized matter realization write

```text
K_full=K_R-K_complement,
delta_R A=i[K_R,A]/(2pi),
delta_full A=i[K_full,A]/(2pi),
delta_R A-delta_full A=i[K_complement,A]/(2pi).       (A1)
```

For A in the right algebra the last term vanishes. For a global smeared
operator it need not. At the free-field initial slice the geometrical
full generator has `K^t=(a^2-x^2-z^2)/(2a)`. In the right disk it agrees
with the one-sided action, whereas on an independent complementary local
field the latter is zero and the full generator has the opposite time
orientation. For a distributionally tested linear scalar smear
`O=integral dnu(z,x) phi(0,z,x)` this gives the concrete missing term

```text
(delta_R-delta_full)O
 =-integral_(x^2+z^2>a^2) dnu(z,x)
                  (a^2-x^2-z^2)/(2a) partial_t phi(0,z,x).
(delta_R-delta_full)Q={O,(delta_R-delta_full)O}/sqrt(2). (A2)
```

This is a weak equal-time diagnostic, not a replacement for the capped
source by a single-time state. The temporal-domain warning in the
spectral review, lines 202–219, still applies. It also does not claim
strict subregion factorization for gravitationally dressed bulk fields.
Already in the leading scalar algebra it disproves the unrestricted
substitution of full flow for one-sided flow.

Equivalently, if `O=O_R+O_complement`, one-sided evolution preserves all
terms of `O^2`, including `2 O_R O_complement`; it evolves the right
factor and leaves the complementary factor unchanged. Dropping the
complement or flowing it geometrically changes this operator. The
actual Euclidean preparation is instead processed by taking the cut
density kernel first. Euclidean points at angle pi then appear as
angular transfer insertions, not as a discarded Lorentzian factor.
This resolves the apparent conflict between (A1) and the construction
below. No assertion that angle-pi support invalidates angular quantization
is made.

## 4. Explicit pushforward of the original source, with both angles

Use r>1, u real, 0<=theta<2pi and

```text
b_r=sqrt(r^2-1), D=r cosh(u)+b_r cos(theta),
z=a/D, x=a r sinh(u)/D, y=a b_r sin(theta)/D,
ds^2=(r^2-1)dtheta^2+dr^2/(r^2-1)+r^2 du^2,
dvol=r dr du dtheta.                                      (A3)
```

The last line is a positive integration measure. With the ordered
coordinate volume `dz wedge dx wedge dy`, the determinant for
`(r,u,theta)` is `-r z^3`, not `+r z^3`; oriented contour/surface forms
must account for this. It does not change the positive source-density
formula. One checks exactly

```text
a^2-x^2-y^2-z^2+2iay=(2a^2 b_r/D) exp(i theta).
```

Thus angle pi describes the Poincare initial complement while angle zero
describes the right initial disk. The origin of the polar chart, r=1,
is RT; it is not a separate regular angular slice. This agrees with the
[contact-placement review, lines 306–328 and 359–384](holographic_bulk_contact_placement_review_20261024.md).

Set `tau_w=-w'`, avoiding confusion with the angular coordinate. The
Dirichlet lower endpoint and compact upper support give

```text
O_b=N integral dz dx dy tau_w(z) f_b(x,y) phi(z,x,y)/sqrt(z)
   =integral dvol s_b phi,
s_b=N z^(5/2) tau_w(z) f_b(x,y),  N=sqrt(2pi),
dnu_b(theta,r,u)=r s_b(z(theta,r,u),x(...),y(...)) dtheta dr du.
                                                               (A4)
```

The same integration by parts preserves the full normal covariance
contact; see the Gaussian-ledger review, lines 55–86. The exact expansion
of this one Q_b is

```text
Q_b=(integral dnu_b(1)dnu_b(2) phi_1 phi_2-C0_bb)/sqrt(2). (A5)
```

No primary conformal weight is assigned to the finite collar in (A4).
Its entire density is pushed forward. The old source-center measure
and its Jacobian, when changed separately, must not be inserted a
second time into s_b.

In particular, even at fixed original x,y,

```text
partial_z theta=4ayz/[(a^2-x^2-y^2-z^2)^2+4a^2 y^2].       (A6)
```

It is nonzero for generic nonzero y,z. The two finite radial integrations
alone therefore prevent a single-angle assignment; the heat kernel
adds independent endpoint variation. The cap gap |y|>=d retains the
known angular distance at least `2 arctan(d/a)` from the zero join.
There is no need to evaluate the smooth cap mask at a complex argument.
Transform the real Euclidean insertion first and then evolve its transfer
operator. Neither a new constant-width Rindler smear nor a wedge truncation
is used.

## 5. Transfer kernel, action tangent, and a faithful modular window

Let q_i=(r_i,u_i), theta_> >= theta_< with the endpoint labels permuted
together, and `Phi_E(theta,q)=exp(theta H) Phi(q) exp(-theta H)`.
The angular path integral with these two insertions has cut kernel

```text
T_12=Z^-1 exp[-(2pi-theta_>)H] Phi(q_>)
           exp[-(theta_>-theta_<)H] Phi(q_<) exp[-theta_< H]
    =rho0 Phi_E(theta_>,q_>) Phi_E(theta_<,q_<).
A_b=(integral dnu_b(1)dnu_b(2) T_12-C0_bb rho0)/sqrt(2).
X_b=A_b-rho0 Tr A_b,
X_J=integral db J(b) X_b,
delta rho_R=-X_J.                                         (A7)
```

Both angular orderings occur in the full double integral. There is no
additional factor two when using max/min; a restriction to one ordered
triangle would require its own compensating factor. Equal-angle
distributions and the fixed covariance contact keep their original
prescription. At the original free background `Tr A_b=0`; centering
must nevertheless stay explicit at the next metric order. It is
normalization of the density tangent, not replacement of C0 by C_g.

This proves the candidate's (1), including its minus sign. It follows
by inserting (A5) in the same Euclidean cut path integral. The scalar
formula does not require every original Euclidean point to lie in the
Lorentzian right wedge. It does require the declared scalar transfer
realization and its usual local angular gluing. The source itself is
still extended in angular time.

For faithful finite rho0 define

```text
L_rho[X]=integral_0^infinity dv (rho+v)^-1 X (rho+v)^-1,
a_b=rho0^-1/2 X_b rho0^-1/2,
alpha_s(B)=exp(isH) B exp(-isH),
g(s)=1/[4 cosh^2(s/2)].
delta K_R=+integral db J(b) integral_R ds g(s) alpha_s(a_b),
S''=Tr X_J L_rho0[X_J].                                   (A8)
```

Indeed `delta K=-L_rho[delta rho]`. In a rho eigenbasis the multiplier
on `rho^-1/2 X rho^-1/2` is
`(log p_i-log p_j)/(2 sinh((log p_i-log p_j)/2))`, with limit one.
This accepts candidate (2). The sign is also fixed in the commuting
case: `delta K=+rho^-1 X_J`. All formulas concern S'', not S''/2.

The symmetrized insertion in (A8) is explicitly

```text
rho0^-1/2 T_12 rho0^-1/2
 =Phi_E(theta_>-pi,q_>) Phi_E(theta_<-pi,q_<).              (A9)
```

Real modular evolution adds is to BOTH Euclidean arguments, retaining
their difference. The source/heat/cap density in (A4) remains integrated
on its original real variables.

There is a useful additional exact form, which connects directly to the
older source dictionary without recomputing its point-primary weight.
Define

```text
bar_theta=(theta_>+theta_<)/2,
Delta=theta_>-theta_<,
B_12=Phi_E(Delta/2,q_>) Phi_E(-Delta/2,q_<),
Q_12=B_12/sqrt(2),
W_theta(s)=1/[4 sinh^2((s+i theta)/2)].                    (A10)
```

Q_12 is notation for an integrand of (A5), not a separately sourced
operator or a new reference prescription. Fixed-reference/centering
identity terms are kept outside this notation. Equation (A9) is
`exp[(bar_theta-pi)H] B_12 exp[-(bar_theta-pi)H]`.
Using the Fourier convention `integral ds exp(i omega s)`,

```text
g_hat(omega)=pi omega/sinh(pi omega),
W_hat_theta(omega)=-2pi omega exp(omega theta)/expm1(2pi omega),
-W_hat_theta=exp[(theta-pi)omega] g_hat,
g_hat(0)=1, W_hat_theta(0)=-1.
```

The W transform is already recorded in the source dictionary, lines
110–115; `g=-W_pi` gives the displayed cosh transform from that same
identity. Thus, as a finite matrix identity,

```text
delta K_R=-integral db J(b) integral dnu_b(1)dnu_b(2)
                 integral_R ds W_bar_theta(s) alpha_s(Q_12)
                 + fixed-reference/normalization identity terms. (A11)
```

This is a faithful same-source modular window. Crucially the angle is
the midpoint of the actual endpoints, not the center angle theta(b).
The relative angle survives inside Q_12. A simple sinh kernel therefore
does not itself require coincident endpoints: what requires a separate
local limit is replacing Q_12 by the paper's local double trace. Read
the candidate's lines 126–131 with that distinction. Equations (A8) and
(A11) are equivalent here; no finite-flow assertion for the continuum
gravitational algebra is inferred from this finite identity.

For the full reflected source, the dagger of an ordered ket insertion
is its reflected bra insertion: theta_i maps to 2pi-theta_i and the
order reverses. Consequently A_J and its centered tangent are Hermitian
for the original reflected real source, although an individual A_b or
Q_12 need not be. A term-by-term real projection would change the source.

## 6. The next actual source kernel and the cap/fold residual

The next missing scalar input is now specified **at a common finite
spectral/angular regulator**. For each c endpoint pair in (A10), keep
its fixed internal Euclidean order and form

```text
K_C,12^ab(Y;s)=i <[T_m^ab(Y),alpha_s(Q_12)]>_0.
mathcal J_C,c^ab(Y;s)=integral dnu_c(1)dnu_c(2)
                                  W_bar_theta(s) K_C,12^ab(Y;s). (A12)
```

This is not obtained by putting the old center source J_R into a new
point kernel. In Lorentzian modular coordinates the endpoint times
inside Q_12 are `s-i Delta/2` and `s+i Delta/2`, respectively. The
ordering is still the original theta_>,theta_< ordering, not an
independent real-time time ordering.

At finite scalar mode cutoff this is an explicit Gaussian Wick expression. Put
`W_i,+ = <phi(Y) Phi_E(theta_i-bar_theta+is,q_i)>` and
`W_i,- = <Phi_E(theta_i-bar_theta+is,q_i) phi(Y)>`, with the common
ordered regulator on every contraction. An i0 prescription alone does
not establish these shifted contractions as continuum distributions;
the qualification and combined spectral calculation in section 9 apply.
Then

```text
K_C,12 = i sqrt(2) [S(W_>,+,W_<,+)-S(W_>,-,W_<,-)],
S_ab(F,G)=partial_(a F partial_b)G
                 -g_ab[(grad F).(grad G)+m^2 FG]/2.         (A13)
```

The scalar contractions run to the two endpoints of the SAME c source.
This is the mean c,c attachment, not the crossed b,c stress. It is a
difference of two Wick boundary values, not a product of commutators.
The coefficient agrees with the earlier source-vertex review, lines
416–427. Internal scalar self-contractions and the fixed reference do
not contribute to this connected stress commutator, but their prescribed
contact/normalization terms are not deleted from the state functional.

For one b insertion, one c endpoint pair, and a fixed real s, use the
initial right homology slice r and its canonical ordered EH current.
The cap interaction plus its already-included direct source variation is

```text
K_E,b^full=K_bulk,E,b-P_bb=-T_bb,
M_0(sigma;b)=+(1/2) integral_E dX K_E,b^full(X) D_W(X,sigma),
R_0(sigma;12,s)=-(1/2) integral_0^s d lambda integral dq N sqrt(gamma)
                         C_h(sigma,Y) K_C,12(Y;s),
D_0(b;12,s)=-(1/4) integral_E dX integral_0^s dY
                              K_E,b^full(X) D_W(X,Y) K_C,12(Y;s).
                                                               (A14)
```

Here lambda is unit-rapidity fold time, not the preparation coupling;
in the Rindler chart `N sqrt(gamma)=r`. The fold integral is oriented
also for s<0. `C_h=i<[h,h]>` and `D_W` keep their actual external order.
The displayed cap-first Wightman order is the bra ordering used in
primary (4.33). Its reflected/other external ordering uses the appropriate
continued bank throughout; it is not obtained by silently commuting the
two arguments of a Wightman kernel. In particular D_W(X,sigma) below
means a field of sigma with the cap slot X kept first.
The canonical half vertices and sign are those already fixed in the
[physical-action review, lines 86–107 and 109–160](holographic_bulk_physical_action_review_20261004.md).
No extra identical-scalar, reflected-cap, or current-normalization factor
is introduced. M_0 already contains the cap P term; it must not receive
another dressing correction for that same variation.

Equation (A14) specifies the real-fold INTERACTION contribution for the
reduced two-field insertion. It is conditional on a common physical
metric contour kernel; it does not assert that the scalar transfer
construction has supplied that kernel. In particular Q_12 has internal
preparation segments even at fold time zero. Its metric variation and
the constrained cut algebra can contribute to R beyond R_0. Appendix E's
four-term cancellation, primary lines 2426–2463, establishes its bare
interaction composition, not the vanishing of those initial terms.

For clarity the exact finite residual accounting can be written without
rederiving a known inverse contact. Define the tested sewing defect

```text
E_r(X,Y)=D_W(X,Y)
       -Omega_P,r(D_W(X,.),C_h(.,Y)).
M_phys=M_0+m, R_phys=R_0+r_add, D_EL=D_0+d_add.
D_EL-Omega_P,r(M_phys,R_phys)
 =-(1/4) integral_E integral_fold K_E,b^full E_r K_C,12
   +d_add-Omega_P,r(m,R_0)-Omega_P,r(M_0,r_add)
         -Omega_P,r(m,r_add).                             (A15)
```

All branch windows and measures in (A14) also occur in (A15); the
indices of E_r are the corresponding two stress slots. The extra terms
are not presumed zero or estimated from a free-mode norm. In a contour
implementation they are fixed by differentiating the same insertion
and gluing, rather than fitted to make (A15) vanish.

Concretely, for scalar Gaussian contour matrix G_C=mathsf K_C^-1 and
transported endpoint rows ell_1[h],ell_2[h], the needed vertex derivative
inside each ordered source term is

```text
V_alpha=(1/sqrt(2))[
 (partial_alpha ell_1)G_C ell_2^T
 +ell_1 G_C(partial_alpha ell_2)^T
 -ell_1 G_C(partial_alpha mathsf K_C)G_C ell_2^T].           (A16)
```

Integrate this with the original same-c endpoint densities, varying the
full density/embedding when it is included in ell. The contour matrix
contains the angular transfer segments, Wick factors and cut gluing;
it is not an independently time-ordered plane inverse. Include the
normalization of the reduced insertion as in (A7). The source-dependent
mean metric contraction is selected by its actual E/fold branch windows
from `V_b D_C V_c`; the ordered mixed leg uses its corresponding two
commutator orderings. This gives a constructive specification of d_add,
m and r_add once that cut prescription is implemented. It does not
replace those terms by an unspecified local endpoint constant.

The first two terms of (A16) carry both geodesic-source variations. Their
normal/shift tails are fixed in the
[interior-normal result, lines 18–60](holographic_bulk_interior_normal_results_20261015.md).
The source-vertex review, lines 429–452, proves the corresponding
same-source Gaussian derivative. A fixed C0 has zero local metric
derivative. Background coordinates (A3) alone do not vary that geodesic
operator correctly. If a full contour vertex already includes these
terms, adding P or an explicit delta Q again would double count them.

Finally, in the sinh representation the selected contribution to the
entropy Hessian uses

```text
-integral db dc J(b)J(c) integral dnu_c(1)dnu_c(2)
                   integral ds W_bar_theta(s) [selected b;12,s term].
                                                               (A17)
```

The outer minus follows from `-Tr(delta rho delta K)` and the two action
signs in (A7),(A11). Both centers retain their original reflected sums.
There is no extra 1/sqrt(2) in (A17), since Q_b and Q_12 already contain
it. This is the explicit replacement for a source-center-only modular
weight in the actual mean cap/fold residual. A scalar/free transfer
representation alone does not establish that its order-G projection
equals the full boundary entropy's selected term.

## 7. Gauge, window and ordered-contact terms which survive this construction

Changing coordinates in (A4) does not authorize changing the metric
representative on a windowed source without its faces. For conserved
complete T and any smooth window w,

```text
nabla_a(w T^ab)=(partial_a w)T^ab,
(1/2)<w T,Lie_v g>
 =-integral dvol (partial_a w)T^ab v_b
                         +outer-boundary terms.           (A18)
```

The accepted free boundary-mode transport has a compensator
`Lie_K h_chi[f]=h_chi[k f'-k'f]+Lie_vK g`. Its explicit v_K is not zero
at RT. With `E^(1)[M]=kappa tau_M`, the current convention remains

```text
Omega_P,r(M,Lie_v g)
 =-integral_(boundary r, induced) chi_v(M)
  -integral_r v_b tau_M^ab epsilon_a.                     (A19)
```

For `boundary r=B-X` and positive cross-section X, this is
`-Q_B+Q_X-volume`, or `+Q_X-volume` when the outer charge vanishes.
Do not reverse the RT term alone. The second-leg conversion in (A15)
uses (A19); a first-leg conversion uses antisymmetry, and changing both
legs also retains their cross term. Source embedding/normal-coordinate
variation accompanies the conversion. See the
[accepted modular review, lines 275–328](holographic_bulk_boundary_mode_modular_review_20261024.md).
This source volume is precisely the obligation left open after primary
(4.68)–(4.73), lines 2035–2099. A completed Poincare bank coefficient
does not eliminate it.

At finite smooth window regulator the oriented fold satisfies

```text
w_s(t)=Theta(t)-Theta(t-s),
w_s'=delta_0-delta_s, w_s''=delta'_0-delta'_s.
[L,w_s]B=P2(w_s''B+2w_s' partial_t B)+w_s'P1 B,
L=P2 partial_t^2+P1 partial_t+P0.                          (A20)
```

Its weak face functional is J_0-J_s, with
`J_t=integral[A P2 B' - A' P2 B + A(P1-partial_t P2)B]_t`.
It must use the actual continued jets and oriented tensor/density maps;
there is no guessed half-delta. These are the existing
[contact-placement identities, lines 165–252](holographic_bulk_contact_placement_review_20261024.md),
not a newly computed inverse contact. A delta on the contour is diagonal
in open branch labels; equal coordinate labels on different branches do
not produce a contact. The derivative-ordering and radial-constraint
pieces must be continued with the source windows before taking join
limits. In particular the angle-pi cap part of the radial response,
that review's lines 392–426, remains in the full Euclidean b leg.

For the two-endpoint c insertion, source/ordering contacts also occur at
the actual endpoint segments and their ordered limits. They are not all
contacts at the single center angle or at the real fold turn s. The
fact that the original explicit preparation has a gap at the lower join
does not null its propagated bulk stress or the constrained mixed
bracket. Retaining (A16),(A18)–(A20) is essential to assigning those terms
once and only once in (A15).

## 8. Bounded disposition and verification

The parent's source-kernel candidate is accepted with the qualifications
already stated in its lines 96–100 and 133–138. No factor or sign change
to its (1) or (2) is needed. Its positive dvol is correct; if that density
is used as an oriented form, the coordinate-order sign in (A3) must be
supplied. The useful extension is (A10)–(A13),(A17): the original sinh
weight survives with the endpoint MIDPOINT angle and an operator
retaining their relative imaginary-time separation.

The smallest same-source next construction is therefore the regulated
ordered transfer/resolvent (A7)–(A8), with (A12),(A16) used only as
same-cutoff decompositions before insertion in (A15). Keep that regulator
through the endpoint and modular/fold integrations and required contact
sum; section 9 specifies why their individual continuum limits are not
being asserted. The already completed initial/occupied
Poincare-bank J and B calculations remain valid inputs to the Euclidean
leg; they are not this modular endpoint integral. No re-run of them is
required by this review.

The exact remaining obstruction is the identification/completion of the
interacting gravitational cut kernel and the physical initial bracket
for this transported, reduced insertion. The scalar transfer proof does
not supply them. It also does not bound the continuum modular-log
quadratic form `Tr X L_rho[X]` or its metric/source trace limits merely
from the accepted one-graviton coefficient generator-domain bound.
These are specific missing uses of (A7),(A16),(A19), not an objection to
the angular representation or a new global finite-flow research program.
No numerical value, nonzero residual, cancellation, or full physical
entropy match is claimed.

Exact in-memory checks verified the chart angle, all three Euclidean
rotation components, and the signed determinant by rational polynomial
reduction. A preliminary generic trigonometric simplification was stopped
without a result; the bounded rational checks finished in under a second.
The first determinant expectation used +r and failed; the corrected
ordered determinant is -r, while the positive volume density used in the
candidate and (A4) is r. Separate exact algebra checked the symmetrized
logarithm multiplier, the midpoint sinh/cosh multiplier identity and
both zero-frequency limits. No source integration or free-mode/current
calculation was performed and no script or data artifact was created.

The checked polynomial relations were `b_r^2=r^2-1`,
`cos(theta)^2+sin(theta)^2=1`, and `cosh(u)^2-sinh(u)^2=1`.
The Jacobian used rows `(z,x,y)` and columns `(r,u,theta)`. Thus the
orientation check is reproducible without any choice of a current norm.

Selected input SHA256 at read:

```text
modular_source_kernel_20261025.md
98ef6b781ecbd23f3e4d223f827fb8cba05a25adc98837a2cb9cef7791f8cac0
primary 2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
halfcap_source_argument_20261025.md
7e63283e33919302db15677af350c474e15b43e22c40cc20b1374e56436f2402
source_vertex_review_20261024.md
dfebd02b870ecf93adecaa7bbadae43897b89cc97b1013c47f1d91cde6c13691
contact_placement_review_20261024.md
7950f7419c06cae13aa41287f444a3fbc6221a63cfc3404a89ee925f1c49e524
boundary_mode_modular_review_20261024.md
1e73bbec4ee949dc058be6710400747bfbb90d4f9cf4631731e628457208329f
modular_source_results_20261009.md
d3e0cb558bc95a44c92d27fedf8c3acf5566143f65926ba8743accf12c44fae0
```

## 9. Targeted domain qualification and the actual fold multiplier

Added 2026-10-25 after the parent's targeted challenge. Equations
(A7)–(A17) retain their accepted finite-transfer signs and factors.
**A12–A13 do not assert that a separate fixed-s, fixed-Delta continuum
commutator exists as an ordinary distribution.** All their factors must
first use the same finite regulator, retained through the original
endpoint/source integration, the modular/fold integrals, and the required
ordered-contact completion. No new physical UV prescription or source is
introduced by this qualification.

### 9.1 The shifted contraction has a real spectral obstruction

Set beta=2pi and consider one thermal oscillator of frequency p>0,
`n_p=(exp(beta p)-1)^-1`. With the same Euclidean convention as (A9),

```text
<phi(0) Phi_E(delta)>
 =[(1+n_p)exp(p delta)+n_p exp(-p delta)]/(2p).        (B1)
```

For delta>0 the first term grows exponentially with p. In this ordering
the ordinary thermal convergence strip is `-beta<delta<0`, not the
positive interval. The positive-angle factor in (A13) is outside that
strip. A small imaginary real-time displacement does not suppress a
fixed positive delta uniformly as the mode cutoff is removed. A
different analytic continuation, when available, is not automatically
the original Wightman boundary value or its convergent spectral pairing.

This issue also survives in a generic quadratic commutator, rather than
being just a defect of an isolated Wick factor. The two-frequency
`++` term of the difference in (A13) contains
`(1+n_p+n_q)exp[delta(p-q)]`, where delta=Delta/2. Taking p large at fixed
q permits exponential growth. There is no general termwise cancellation
of this factor at fixed s. Smooth spatial tests can have only
super-polynomial, rather than exponential, spectral decay. No suitable
modular-energy exponential bound for the original pushed-forward
radial/heat/cap source was established by calling it smooth or by using
a common i0. This is a failure of the proposed inference, not a proof
that the fully assembled original-source observable diverges.

### 9.2 Exact combined transfer exponents and their precise limitation

For H eigenvalues h_i,h_j,h_k the ordered transfer kernel is

```text
(T_12)_ij=Z^-1 sum_k (Phi_>)_ik (Phi_<)_kj
 exp[-(beta-theta_>)h_i-Delta h_k-theta_< h_j].       (B2)
```

Every angular length multiplying an energy in (B2) is nonnegative.
In contrast the midpoint product B_12, before its modular integral, has
the coefficient

```text
exp[Delta(h_i+h_j-2h_k)/2].                         (B3)
```

For this paragraph define `P_theta(omega)=-W_hat_theta(omega)`, so P is
the positive modular-log multiplier, not the signed W transform:

```text
P_theta(omega)=beta omega exp(theta omega)/expm1(beta omega),
P_theta(0)=1,
omega=h_i-h_j, m=min(h_i,h_j).
```

Multiplying (B3) by P at theta=bar_theta gives the exact coefficient

```text
beta |omega|/[1-exp(-beta |omega|)]
 * exp[-gamma_sign |omega|+Delta(m-h_k)],
gamma_+=beta-theta_>,   gamma_-=theta_<.             (B4)
```

At omega=0 the prefactor tends to one and the coefficient is
`exp[Delta(h_i-h_k)]`. Equation (B4) also follows by applying the
divided-logarithm derivative in (A8) directly to (B2); thus it does not
require defining either out-of-strip Wightman factor separately.

For the original cap endpoints the angular gap is
`theta_g=2 atan(d/a)>0`, with d the original Poincare cap gap. Hence
the two separate inequalities are

```text
theta_< >= theta_g,       beta-theta_> >= theta_g.
```

The damping in **transferred energy** is therefore at least
`exp(-theta_g |omega|)`, up to the displayed polynomial prefactor.
This verifies the parent's proposed damping-margin identity. It does
not bound the common-energy factor `exp[Delta(m-h_k)]`, the spectral
multiplicities, or all matrix elements of the fields. In particular the
zero-transfer case shows why this is not an operator-norm or general
gravitational trace bound. Retain the ordered transfer/resolvent when
those stronger estimates are unavailable.

There is a stronger useful check for a *fully W-integrated thermal
stress commutator at a fixed observation time*, before adding a fold
window. Suppress the spatial wave functions, the scalar factors 1/(2p),
1/(2q), and the stress derivatives. Let epsilon_1,epsilon_2 be its two
frequency signs, `omega=epsilon_1 p+epsilon_2 q`, and let c be the
thermal coefficient of the Wightman difference. Direct Gaussian algebra
gives the table

| signs | c | P_bar_theta(omega) c exp[delta(epsilon_1 p-epsilon_2 q)] |
| --- | --- | --- |
| ++ | 1+n_p+n_q | beta(p+q) exp[-(beta-theta_>)p-(beta-theta_<)q]/D_pq |
| -- | -(1+n_p+n_q) | -beta(p+q) exp[-theta_> p-theta_< q]/D_pq |
| +- | n_q-n_p | beta(p-q) exp[-(beta-theta_>)p-theta_< q]/D_pq |
| -+ | n_p-n_q | beta(q-p) exp[-theta_> p-(beta-theta_<)q]/D_pq |

Here `D_pq=(1-exp(-beta p))(1-exp(-beta q))`. The mixed-sign rows vanish
continuously at p=q. The actual integral with W, rather than -W, has
the opposite overall sign; the table does not change the signs of
(A11),(A14),(A17). All four exponents have rates at least theta_g in
each high frequency. This explicitly exhibits the thermal cancellation
missed by multiplying the separate out-of-strip bounds. It establishes
the combined UV exponent, subject to the remaining spatial/source
pairing. It is not an IR estimate, a complete trace estimate, or a bound
on an individual fold diagram.

### 9.3 Accept the parent's oriented fold kernel, including its signs

The new [fold-spectral proposal](holographic_bulk_modular_fold_spectral_20261025.md),
lines 8–64, uses `F_theta=W_hat_theta=-P_theta`. With its declared
unit-rapidity phases the actual time integral is

```text
L_theta(nu,omega)
 =integral_R ds W_theta(s) integral_0^s dlambda
                  exp[i omega s+i(nu-omega)lambda]
 =[F_theta(nu)-F_theta(omega)]/[i(nu-omega)],
L_theta(omega,omega)=F'_theta(omega)/i,
L_theta(0,0)=i(theta-pi).                              (B5)
```

**Accept (B5).** The inner integral is
`[exp(i nu s)-exp(i omega s)]/[i(nu-omega)]` for both signs of s;
replacing it by an unoriented positive fold would be wrong. The diagonal
is its continuous limit, not a pole. The zero-frequency sign follows
from `F_theta(omega)=-1+(pi-theta)omega+O(omega^2)`.
For fixed real nu,omega the inner integral is bounded by |s| and W has
exponential real-time tails, which suffices for this fixed-frequency
calculation. No exchange with an unregulated field spectral integral
follows from it.

The factor in D_0 remains -1/4. The outer entropy minus in (A17) makes
the W-integrated bare interaction coefficient +1/4, multiplying L_theta
with the remaining metric/scalar/source factors. There is no extra i,
reflection factor, or change of current normalization.

The proposal's lines 66–88 correctly identify the crucial limitation:
at fixed finite nu and large |omega|,

```text
L_theta(nu,omega)
 =F_theta(nu)/[i(nu-omega)]
       +O((1+|omega|) exp[-c|omega|]/|nu-omega|),
c=min(theta,beta-theta)>0.                              (B6)
```

Thus the actual oriented fold gives inverse-frequency suppression in
this limit, not the standalone modular-log exponential. Multiplying a
bare coefficient with the growth in (B1)/(B3) by (B6) need not yield an
ordinary continuum integral. The thermal cancellation table above used
the FULL W Fourier transform of the commutator at fixed observation;
it must not be applied to the selected D_0 after its lambda window has
changed that transform to a divided difference. The other factors and
the same-source endpoint integrations could still improve convergence;
this kernel asymptotic alone neither proves divergence nor proves a
cancellation in the actual selected term.

### 9.4 Final qualification and bounded checks

The smallest faithful reference remains (A7) followed by the resolvent
in (A8), keeping fixed C0 and the reflected source normalization. At a
common finite cutoff, (A11)–(A17) and (B5) are valid decompositions of
that construction. Complete the same-source endpoint integrations and
the modular/fold integrations with their source variations, constraints
and ordered contacts at that cutoff. Only then establish a limit for
the intended source-contracted object. A separate continuum limit for
K_C,12, for mathcal J_C,c at fixed s, or for the bare D_0 is not supplied
here. The RT/source-volume ledger in section 7 is unchanged. The
accepted Poincare coefficient-domain proof does not imply any of these
newly distinguished limits.

Exact in-memory algebra checked the ordered-transfer/divided-log
exponents, both signs of the transferred-energy margin, all four
thermal numerator cancellations, the fold phase primitive, its
coincident-frequency limit, and the sign of L_theta(0,0). These are
bounded symbolic checks, not a spectral campaign or new UV scheme.
A generic symbolic-limit call encountered a SymPy RecursionError;
the diagonal and zero-frequency checks were instead completed directly
from exact Taylor coefficients. No formula or sign changed. No other
file was written.

Fold-spectral input SHA256 at read:
`d9fe3baa6c5deb76308aabfccbb693033f06a1daec8c5d712a1de9c341f6b43a`.

# Prepared Pairing and Finite Physical Cut Review

October 4, 2026. Independent internal analytic challenge, not external
review or a novelty assessment. Only this file is owned and written.
Evidence is local. October 9, 2026 supplement: the bounded review is
complete after inspection of both frozen pairing reports and a fresh
provenance check. The historical October 4 derivation is retained.
No settled kernel moments or parent numerical integrations were rerun.

## Decision

The proposed descendant route is valid with a precise limit order. The
complete bare Einstein pairing of the LIMITING initial Cauchy fields,
for this fixed smooth compact causal probe and reflection-even Euclidean
preparation, is zero. The finite subregion pairing need not vanish. The
charge on its conformal face is O(epsilon^6); the other complete-slice
faces vanish because the probe and its jets vanish there.

This does not establish a zero original exchange, a uniform limit of the
original regulated paired inverses, or a physical homogeneous-graviton
cut. The original finite identity has projector sources on BOTH legs.
Even with zero limiting initial pairing, the exchange can reside in the
projector defect and the remaining contour/surface terms. An exchanged
limit or an omitted source term would change the conclusion.

## Conventions and Source Dictionary

Use radius one, Ric=-2g, E[h]=delta(G-g), physical h=delta g, and
L=-Box-2. For TT h, E[h]=Lh/2. Fix the bare EH current by

```text
theta^a(h) = (nabla_b h^{ab}-nabla^a tr h)/(16piG),
omega_P(A,B) = delta_B theta(A)-delta_A theta(B),
d omega_P(A,B) = (A:E[B]-B:E[A]) epsilon/(16piG).
```

The potential here is a spacetime form; vary its volume form and raised
indices before imposing TT. Products are complex bilinear, without a
conjugation on either input. On a future-oriented slice,
epsilon_a|Sigma=-n_a dSigma. For a slab V from Sigma0 to Sigma1,
boundary(V)=Sigma1-Sigma0+B, with B containing EVERY other face.

Let E_cap and D be the original finite Euclidean cap and Lorentzian
vertex region. U_W(X,Y) has its first external insertion on the cap and
its second on the Lorentzian section, in the ordering of the selected
placement. U_C(Z,Y)=i Disc U(Z,Y) has observation Z first. Tensor Wick
rotation, cap banks, directed measures, and external smearing are fixed
before contraction. In particular cap d tau has no additional overall i.
Write P_W=L_Z U_W(X,Z) and P_C=L_Z U_C(Z,Y), with spectator indices
understood. These are continued projector distributions, not assumed
tensor deltas or zero. Their canonical boundary-value contacts are kept.

With Q=:OO:/sqrt(2), set alpha=3/(16pi sqrt(2)), k=16piG alpha=3G/sqrt(2).
For the frozen preparation F (already the SUM of ket and bra sources),
K_E=alpha H_E[F]. The actual combined causal source inside D is
J=alpha H[q_A], with its original lower time window implemented by D.
The two inverse-defined legs and selected cross placement are

```text
M(Z) = +16piG integral_Ecap U_W(X,Z):K_E(X),
R_f(Z) = -16piG integral_D U_C(Z,Y):J(Y),
D_EL = -8piG integral_Ecap integral_D K_E(X):U_W(X,Y):J(Y)
     = -1/2 integral_D M:J.                                 (1)
```

M is a mixed INSERTION. For preparation action +lambda integral j Q,
the corresponding leading connected state variation is h_prep=-M.
The minus is separate from the +1/2 Euclidean graviton vertex and the
-1/2 causal vertex. No extra factor of two is supplied by reflected
sources or identical scalar contractions. M and R_f are definitions with
this TT inverse; equating them to physical metric correlators requires
the operator/source map, including constraints, dressing and contacts.

The action fixes 32piG U as the Gaussian TT inverse normalization. It
does NOT establish U as the covariance of homogeneous physical Einstein
modes. The [action review](holographic_bulk_physical_action_review_20261004.md)
already distinguishes these claims.

## Finite Original Two-Leg Identity

For any TT A,B define

```text
j^a(A,B) = A^{bc} nabla^a B_bc-B^{bc} nabla^a A_bc,
S^{da}(A,B) = A^{df} B^a_f-B^{df} A^a_f = -S^{ad},
W^a(A,B) = 32piG omega_P^a(A,B) = 2 nabla_d S^{da}-j^a,
nabla_a W^a = A:(LB)-B:(LA).                                (2)
```

The full five-term P current reduces to this expression by TT alone,
without a homogeneous field equation. The double divergence of S is
zero by antisymmetry and the symmetric Ricci tensor. Removing its
improvement on a subregion changes the initial pairing by an edge term.

For the ORIGINAL fixed legs (1), their actual stresses are

```text
tau_M = E[M]/(8piG) = integral_Ecap P_W(X,Z):K_E(X),
tau_Rf = E[R_f]/(8piG) = -integral_D P_C(Z,Y):J(Y).

Omega1(M,R_f)-Omega0(M,R_f)+Phi_B(M,R_f)
 = 1/2 integral_V [M:tau_Rf-R_f:tau_M].                     (3)
```

This is the finite sourced symplectic identity, with both projector
sources, not a completeness ansatz. Phi_B is the flux of the same EH
current over all remaining faces. At fixed smooth separated regulators
it is ordinary Stokes; at causal boundary values it requires the same
smearing and distributional prescription in every term. A finite complex
time shift must continue the geometry consistently if used as a tensor
regulator. No product of unsmeared null distributions is defined here.

One useful uncontracted version exposes exactly the unsupported cut.
Define, for a fixed initial region Sigma,

```text
O_Sigma(U_W,U_C) = integral_Sigma W(U_W(X,.),U_C(.,Y)),
C_Sigma(X,Y) = U_W(X,Y)-O_Sigma(U_W,U_C).

C_0 = C_1 + integral_V [U_W:P_C-U_C:P_W]
            - integral_B W(U_W,U_C),
D_EL-Omega0(M,R_f) = -8piG integral_Ecap integral_D
                                 K_E:C_0:J.                 (4)
```

The last equality follows by bilinearity with the physical coefficients
in (1). It is not a claim that C_1 is zero: its terminal Cauchy/contact
normalization is a separate datum. Equation (4) computes the evolution
of the defect from BOTH projector sources and the lateral flux, once a
terminal datum is supplied. Defining a defect and then assuming its
terminal value away would merely reintroduce the unproved mode cut.
Equation (3) is its source-contracted form.

A moving advanced fold is a useful implementation device, but is not
R_f away from Sigma0. Define R_a by restricting Y^0>=Z^0 in (1), and
initially use the FULL Einstein operator to define delta_a=tau_Ra-J. Then

```text
D_EL = Omega0(M,R_f) + Omega0(M,R_a-R_f)
       - Omega1(M,R_a)-Phi_B(M,R_a)
       + 1/2 integral_D [M:delta_a-R_a:tau_M].                (5)
```

This follows directly from the sourced EH identity and retains the
initial endpoint mismatch. The following argument supplies the TT and
contact qualifications for the parent's proposed advanced-fold target.

### Advanced-Fold Target Confirmed

First take the canonical causal boundary values of U_C, with its
established vanishing equal-time value as a spatial distribution. Set
w(Z,Y)=Theta(Y^0-Z^0), U_adv=-w U_C, and P_adv=L_Z U_adv. Then

```text
P_adv = -w P_C+2 grad w.grad U_C+(Box w)U_C,
nabla_Z^a U_adv,ab = -(nabla_Z^a w) U_C,ab = 0,
tr_Z U_adv=0.                                              (5a)
```

The divergence contact vanishes because U_C|equal time=0, not because
the window is constant. In contrast the second-derivative contacts in
P_adv do NOT vanish: derivatives of delta times U_C retain its first
jet. They implement the actual equal-time projector, which has spatial
trace-free columns and zero temporal columns. P_adv is the FULL
distribution L(-w U_C), not merely -w P_C, a guessed identity source,
or an advanced branch value of a separated projector formula.

Now write A=M, S_E=K_E, and B=R_a=16piG integral_D U_adv J. At finite
spatial cutoffs, on the specified causal prescription, (5a) gives

```text
LA=16piG P_W S_E,  LB=16piG P_adv J,
div omega_P(A,B) = [A:(P_adv J)-B:(P_W S_E)]/2,

D_EL = Omega0(A,B)-Omega1(A,B)-Flux_side(A,B)
       +1/2 integral_D A:((P_adv-I)J)
       -1/2 integral_D B:(P_W S_E).                         (5b)
```

Thus the parent's proposed signs and factors are confirmed independently
by adding and subtracting J in the sourced Green identity. I denotes
identity on the declared tensor source space, with all contractions and
measures retained. The two volume terms have distinct origins and must
be evaluated separately before claiming a cancellation.

At Sigma0, the fixed-fold and advanced-fold values agree, and their
first observation derivatives differ only by the equal-time U_C contact,
which vanishes. Consequently Omega0(A,B)=Omega0(M,R_f) on these finite
spatial regions, after the causal boundary-value prescription. A top
slice STRICTLY later than every source point has a whole neighborhood
with B=0; both its value and first jet vanish, so Omega1=0. This uses a
finite compactly supported J, not an infinite modular source. Lateral
faces and both defects remain. At a nonzero imaginary regulator the
equal-time contact need not vanish: retain (5)'s endpoint mismatch and
the full Einstein residual if that prescription is used instead.

Replacing A by A_state=-A also replaces S_E by -S_E and D_EL by its
source-variation counterpart -D_EL. Every current and both volume terms
then reverse sign consistently. Changing only the symplectic sign while
leaving the insertion diagram unchanged would be inconsistent.

## Direct Original-Region Reduction

There is a more economical finite test for these particular sources,
which does not require a moving fold. Put

```text
A(Z)=integral_Ecap U_W(X,Z):H_E[F](X),  Q_A=L A,
c=q_A,  B=k H[c],  M=k A,  lambda0=k^2/(32piG)=9G/(64pi).
```

In the regulated bulk, L H[c]=H[c], so tau_B=alpha H[c]=J. Both A
and Q_A are TT. Hence exactly

```text
D_EL = -lambda0 integral_D A:H[c]
 = -lambda0 integral_boundary(D) A^{ab} partial_b c dSigma_a
 = -lambda0 integral_boundary(D)
                [W^a(A,H[c])+Q_A^{ab} partial_b c] dSigma_a
 = Omega0(M,B)-Omega1(M,B)-Phi_Bdy(M,B)
                -1/2 integral_D B:tau_M.                   (6)
```

Here Bdy labels spatial faces, not the field B. The last volume is
equivalently lambda0 integral_boundary(D) Q_A grad c with its minus
sign as displayed. The first equality fixes the unit-composite
coefficient. The second uses transversality, the third uses (2), and the
last uses E[B]=B/2. This is the already established original-region
Stokes identity with canonical factors exposed, not a new moment test.

At finite cap cutoffs retain EVERY cap face in both A and Q_A. In the
notation of the cap record, A=sum(spatial faces)+J_eta, and Q_A is the
same face expression with U replaced by P_W. There is no justified
homogeneous replacement Q_A=0.

To compare (6) with the original pairing, set r=R_f-B and subtract
Omega0(M,r). Thus the exact D_EL-Omega0(M,R_f) consists of the last
three terms of (6), minus Omega0(M,r). The second projector source has
not disappeared: Lr=L R_f-B, and (3) gives its separate finite Green
balance. Only the accepted local Cauchy limit sets r's initial jets to
zero. At finite cutoffs, even that replacement is not an identity.

The future boundary source of c is -pi j/(2z), although its initial
boundary data are normalizable. Therefore a vanishing initial charge
does not remove the z=epsilon face of the spacetime region in (6).

## Prepared Cauchy Data Actually Established

The [cap exhaustion proof](holographic_bulk_cap_exhaustion_review_20261004.md)
establishes A_eta=H[F]+J_eta after spatial exhaustion, at fixed positive
admissible eta, for compact interior observation sets. It retains the
full Wightman cap. Its constants are not uniform as eta tends to zero.
The [join review](holographic_bulk_join_review_20261004.md) supplies the
separate causal join and its local Cauchy contact calculation.

For the actual reflected sum, F(-t,z,x)=F(t,z,x), hence F_t|0=0, but
F_z and F_x need not vanish. The join contains temporal source columns,
schematically integral C_ab{}^{t d} partial_d F0. The complete causal
kernel has zero equal-time value and zero first observation jet in
those columns. Its nonzero spatial-column momentum projector must not
be inserted in their place. Accordingly

```text
(J_F,nabla_n J_F)|Sigma0 = (0,0),
(M,nabla_n M)|Sigma0 = k (H[F],nabla_n H[F])|Sigma0,
(h_prep,nabla_n h_prep)|Sigma0 = -k (H[F],nabla_n H[F])|Sigma0,
(R_f,nabla_n R_f)|Sigma0 = k (H[q_A],nabla_n H[q_A])|Sigma0.  (7)
```

These are local Cauchy statements in the declared ordered limits.
Reflection alone would only make spatial/time-time components even;
time-space components are odd and could have a linear term. It is the
temporal-column contact calculation that rules that term out. With
J_F|0=0, converting its ordinary first derivative to its covariant
normal derivative adds zero connection terms. The nonzero second jet
of J_F remains, so (7) does not assert M=kH[F] off the slice.

The even extension of F is already supplied by the analytic gapped
Euclidean preparation, including both sources. It is not an extra
image prescription or a new initial datum. At finite eta, F_t(+/-i eta)
is generally nonzero and must be kept until the prescribed join limit.
No claim here interchanges cap exhaustion, eta removal, observation
exhaustion, or a modular integral. A finite-eta pairing needs its actual
endpoint jets, not (7). These records identify the local bare inverse
insertion and the sign of its associated leading state variation; they
do not establish a fully dressed interacting state or its renormalized
entropy map.

## Exact Descendant Current and Boundary Estimate

For any two smooth scalar solutions (Box-3)f=(Box-3)q=0 on AdS3,
H[f] and H[q] are TT and Codazzi:
nabla_a H[f]_bc=nabla_b H[f]_ac. Consequently

```text
nabla_d S^{da}(H[f],H[q]) = j^a(H[f],H[q]),
omega_P^a(H[f],H[q]) = nabla_d S^{da}/(32piG),
chi_desc,c(A,B) = -epsilon_ab c S^{ab}(A,B)/(64piG),
omega_P(A,B)=d chi_desc(A,B)        (A=a H[f], B=b H[q]).    (8)
```

This works for DISTINCT scalars; q need not be a Killing derivative of
f. In the existing ward.ordered_currents, full, raw and improvement
exclude 1/(16piG), so full=raw/2=improvement/2 is exactly (8).
The surface module's S charge has this normalization but specializes
its second scalar to a boost derivative. That specialization must be
replaced for the actual distinct q_A.

Use Poincare coordinates (t,z,x), g=z^-2 diag(-1,1,1), volume
epsilon=z^-3 dt wedge dz wedge dx, and slice orientation dz wedge dx.
On t=0 the actual causal source and all its jets have support within
.4<=x<=3.6, 0<z<=1.3. Smooth flat source endpoints ensure no distributional
shell at this support's edge. Thus for a rectangle with x_-<.4,
x_+>3.6, and z_+>1.3, only its lower z=epsilon charge can survive.
The RT surface x=0 lies outside a whole neighborhood of the probe's
support. This is a statement about the probe, not a zero prepared RT
profile. The latter is generally nonzero.

The temporal source gap gives a stronger initial bound than the general
future-face source estimates. For |t|<t0<.7 and x on this fixed compact
interval, the future-root expression has R=s-t>=.7-t0 wherever the
source or its derivatives is nonzero. Differentiating its integral in
z^2, t and x is uniformly harmless there. The gapped Euclidean source
similarly has a uniformly nonzero denominator. Thus, in every needed
finite differentiated norm,

```text
F=z^3 f3(t,x)+O(z^5),   q_A=z^3 q3(t,x)+O(z^5),
H_zz[F]=8z f3+O(z^3),   H_tt[F]=4z f3+O(z^3),
H_xx[F]=-4z f3+O(z^3),  H_zmu[F]=4z^2 partial_mu f3+O(z^4),
H_tx[F]=z^3 partial_tx f3+O(z^5),                           (9)
```

and likewise for q_A; f3_t|0=0. These are uniform initial-collar
estimates, not estimates through the later boundary source support.
With S_0 formed from the unscaled H[F],H[q_A], direct index raising gives

```text
S_0^{tz}=48 z^9 (f3 q3_t-q3 f3_t)+O(z^11),
S_0^{tx}=O(z^10),
chi_x(aH[F],bH[q_A])=-ab z^-3 S_0^{tz}/(32piG)=O(z^6),
chi_z(aH[F],bH[q_A])=+ab z^-3 S_0^{tx}/(32piG)=O(z^7).
```

The current pullback is d chi=(partial_z chi_x-partial_x chi_z)
dz wedge dx=O(z^5) dz dx, absolutely integrable at z=0. The other
faces vanish exactly once outside probe support. The corners have the
same uniform bounds. Therefore

```text
Omega_Sigma_epsilon(aH[F],bH[q_A])
 = -integral_(x_-)^(x_+) chi_x(t=0,epsilon,x) dx
 = (3ab/(2piG)) epsilon^6 integral f3 q3_t dx+O(epsilon^8),
lim_(epsilon->0) Omega_Sigma_epsilon(aH[F],bH[q_A])=0.       (10)
```

For the mixed insertion/probe a=b=k the leading coefficient divided by
G is 27/(4pi). For the prepared STATE variation/probe a=-k,b=k, its
sign reverses. The coefficient integral can itself vanish; no nonzero
or monotone finite-epsilon signal is assumed. A proper subregion can
have nonzero side charges, so a nonzero finite-box result is compatible
with (10). This does not contradict the older pairing with Lie_xi F:
that second field reaches RT and does not obey this compact-support gate.

Equation (10) proves exhaustion of the LIMITING fields (7). On each
fixed epsilon rectangle, local smooth Cauchy convergence permits their
pairing. Exhausting that rectangle afterwards yields zero. Passing
instead directly to a complete-slice integral of the original finite
regulator kernels requires a uniform remainder estimate. Compact support
of the LIMITING probe is not compact support of its finite regulator
approximants. This missing estimate cannot be inferred from (9).

## Gauge Changes Retain Both Source Terms

For A'=A+Lie_V g, B'=B+Lie_W g, the fixed-vector EH identity gives

```text
Omega(A',B')-Omega(A,B)
 = -integral_boundary chi_W(A)+integral_boundary chi_V(B')
   -integral_Sigma W_b tau_A^{ab} epsilon_a
   +integral_Sigma V_b tau_B'^{ab} epsilon_a.                (11)
```

Take V=-a grad F/2, W=-b grad q_A/2. Then A'=-a Fg, B'=-b q_A g,
tau_A=aH[F]/(16piG), tau_B'=bH[q_A]/(16piG). The conformal current is
ab(F grad q_A-q_A grad F)/(16piG), generally nonzero. The source-volume
terms in (11) survive on the probe support even when the RT charges
vanish. Unlike the older boost pair, here all q_A jets vanish near RT,
so both distinct-leg RT charges vanish for an actual reason. Neither
that fact nor the zero original bare pairing licenses dropping the two
volume terms. Generalized-extremality/matter shape contributions remain
separate; no cancellation of the completed physical surface term follows.

### October 9 Scalar Source Check

The proposed scalar benchmark has the stated sign on this fixed-source
domain. Write a=G kappa_E, b=G kappa_R, and p=q_A,t|0. Since F_t|0=0,
the conformal current in (11), pulled back with epsilon_t=z^-3 dz dx,
gives

```text
I0=integral_Sigma F p/z dz dx,
Omega_conf/G = -kappa_E kappa_R I0/(16pi).                  (12)
```

For the spacetime scalar current v^a=F grad^a q_A-q_A grad^a F,
div v=0. On the lower time face its directed flux is +I0. The advanced
probe vanishes with its jets beyond its latest source time and near
the other outer faces of the supported future region. On the lower
radial face, F=z^3 f3(t,x)+O(z^5) is normalizable, while
q_A=A_boundary/z+O(z), A_boundary=-pi j/2. Thus

```text
-z^-1 (F partial_z q_A-q_A partial_z F)
   -> 4 A_boundary f3 = -2pi j f3,
I0 = 2pi integral_future_boundary j(t,x) f3(t,x) dt dx,
Omega_conf/G = +9/16 integral_future_boundary j f3          (13)
```

for kappa_E=-3/sqrt(2), kappa_R=+3/sqrt(2). Here f3 is the REAL-TIME
boundary coefficient of the continued prepared F on the source support,
not just its initial value. The compact source, its flat endpoints, and
the nonzero Euclidean preparation gap make F smooth on that finite
future region and supply differentiated boundary expansions there.
The prepared field need not decay on every outer face: the probe's
vanishing jets kill their scalar flux. Initially both fields are
normalizable, so I0 is absolutely integrable near z=0. These statements
justify the scalar Stokes limit without invoking a tensor-inverse
paired limit or an infinite modular source.

Both gauge-source terms in (11) reproduce exactly this change. Their
combined initial coordinate density, with F_t=0, is

```text
ab/(32piG) z [p(F_tt+2F_z/z+F/z^2)+F_z p_z+F_x p_x]
 = ab/(32piG) [partial_z(z p F_z)+partial_x(z p F_x)
                                      -2F p/z].           (14)
```

The equality uses F_tt=F_zz+F_xx-F_z/z-3F/z^2. The spatial divergence
has zero exhausted boundary integral: z p F_z=O(z^6) at the lower
face and p vanishes near the other faces. Both gauge charges in (11)
also vanish by these support and normalizable bounds. Consequently
the retained source volume equals -ab I0/(16piG), precisely (12),
while the original descendant pairing is zero. This is a generally
nonzero conformal/source benchmark, not a computed numerical value for
the actual source or a physical entropy contribution. Independent
in-memory symbolic checks on October 9 verified the radial coefficient
4 A_boundary f3, the spatial integration-by-parts identity (14), and
the coefficient 9/16. No additional numerical branch was run.

## Decisive Parent Tests

1. Compute the actual distinct-leg full five-term P integral and all
   four S charges on the same finite Poincare rectangle. Include a box
   cutting through probe support and a box containing all its spatial
   support. Require current/charge agreement with independent quadrature
   refinement, using a scale that remains meaningful near zero.
2. On the support-containing box, vary epsilon and test the derived
   O(epsilon^6) law and, where its coefficient is nonzero, the unfitted
   coefficient in (10). Independently control the high derivatives of
   the compact bump; coarse cancellation is not a physical zero.
3. Label whether inputs are actual regulated inverse fields or the
   limiting Cauchy representatives. A test using only H[F],H[q_A]
   certifies the finite descendant pairing, not the original finite
   two-inverse cut. Preserve both signs for insertion versus preparation.
4. For the ORIGINAL diagram evaluate (6) on common finite cap/fold
   regions, retaining cap joins and the Q_A grad q_A face. Compare the
   volume or original U-contracted face with the current PLUS projector
   contribution. Equation (3) independently checks both original leg
   sources. A synthetic oscillator or a descendant-only test cannot
   supply these missing terms.

Success on 1-3 establishes a useful zero initial bare pairing and a
nontrivial finite boundary control. A nonzero original exchange then
requires a nonzero net defect in (4)/(6); a zero original exchange needs
its own calculation. Neither outcome alone identifies the full physical
metric operator, integrates the modular range, or completes the
same-order entropy ledger.

In particular, this fixed compact j_P is not the final modular probe
built from the actual preparation. Its finite support, its positive
distance from RT, and the constants in (9)-(10) are not uniform
statements over that final probe or its modular translates. Integrating
an identically zero value on this restricted test family cannot replace
proving the extension to the different, generally noncompact modular
test space. The older nonzero boost/preparation charge is an explicit
reminder that changing that second leg changes the boundary problem.

## Independent Source and Algebra Checks

Read the archived primary 2512.11754v2 directly at (3.12)-(3.13) and
footnote 8, (4.25)-(4.38), and Appendix E. The wedge convention gives
1/(16piG) for the evaluated bilinear P current. The selected cap-to-fold
line is Wightman; Appendix E explicitly retains Euclidean vertices for
Wightman insertions. Its commutator cancellation does not remove this
cap. Equations (4.31)-(4.33) additionally assume homogeneous Einstein
modes and a completeness relation, which are not consequences of TT.
The printed raw-commutator versus i-commutator and half-vertex translation
issues remain as stated in the accepted action audit.

Read hep-th/9902042v1 directly at (5.1)-(5.13). Its covariant projector
contains scalar/vector inverses with fastest boundary conditions, and
the Landau propagator has a separate trace sector. Equation (5.13)
sources the spin-two inverse by P2, not an unrestricted identity. This
independently justifies retaining P_W and P_C in (3)-(4); it supplies
no homogeneous physical cut for the unchanged U.

Standalone in-memory SymPy, importing no parent module, checked the
full P current in all three components for the distinct exact solutions
f=z^3(1+t^2+x^2) and q=z^3(t+tx+t^3)+z^5 t/2. It verified TT,
full=raw/2=div(S)/2 and the charge pullback/sign in (8)-(10), including
the coefficient 48 in S^{tz}. These polynomial controls do not model
the actual compact source or establish its numerical pairing. An initial
structural zero comparison failed before algebraic expansion; expanding
the exactly cancelling traces fixed the check without changing a formula.
No numerical parent report is certified by these algebra checks.

Read-only SHA256 receipts at this audit:

```text
2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
hep-th-9902042v1.txt
4692cfce252e0cfe204851f2d507a6cc38ac22c1280d1fcc3ae43420412d65de
holographic_bulk_cap_exhaustion_review_20261004.md
1715e4f6ce224e56838ae5889bd3e3210dbbb9b76ddfff2f20359023d25482f9
holographic_bulk_join_review_20261004.md
186229604cd5963af5b107fa7fc9c4d8e0f020502ddf94c61b433d0da7b76124
holographic_bulk_physical_action_review_20261004.md
cd5994afec17fd4bbffc9494ba2bed3fa39b9c3adaa304855d4c008cc511c9b2
holographic_bulk_metric_boundary_results_20261004.md
87cb168ae44f099fc4f8cc1c89dfaabdfbd3c333fceea1770b6d67e85fb0cfd5
```

## Implementation Assessment

The [protocol](holographic_bulk_prepared_pairing_protocol_20261004.md),
[implementation](../scripts/holographic_bulk_prepared_pairing.py),
and [five focused tests](../tests/test_holographic_bulk_prepared_pairing.py)
were inspected read-only. The analytic-jet implementation differentiates
the actual sources, builds covariant derivatives of H through scalar
third order, and contracts the full five-term P tensor. It does not
define the volume integrand by differentiating the boundary flux. The
boundary uses the older probe Hessian helper, providing a separate jet
route. FACTOR=-4.5/(16pi), density=FACTOR*full/z^3 and
flux_i=FACTOR*S^{i0}/(2z^3) implement exactly the STATE-variation sign
and (8). No factor/sign discrepancy was found in this inspection.

The selected independent mpmath third derivatives compare direct
source functions against the analytic jets at fixed source quadrature.
Their largest saved relative difference is 8.44e-15. This checks local
derivatives, not continuum-source quadrature or spatial integration.
The parent reports all five focused tests passing; I did not rerun them.

The frozen [v1 report](../data/derived/holographic-bulk-prepared-pairing-v1/report.json)
was read directly and all ten provenance entries matched. It FAILS
three of seven gates: finite current/boundary agreement, spatial
refinement, and boundary refinement. At the finest original setting,
volume/G=0.034599232797878854 while boundary/G=0.0021403091297188094;
the normalized mismatch is 0.9381399829810669. The spatial refinement
metric is 5.2336 despite a source-refinement metric of 3.91e-9. Local
current/TT/Codazzi residuals at most 5.48e-12 do not repair this failure.
The report's nonzero-amplitude gate passing is not a qualified nonzero
finite integral when its integration gates fail.

All four original boundary spatial refinements fail 1e-5; the maximum
is 0.176457 at epsilon=.2. The epsilon=.2 source comparison also fails,
at 2.9530e-4. Large cancellations between the signed and absolute flux
integrals explain sensitivity but do not constitute an error estimate.
No decimal from this report is accepted here as the converged finite
pairing or proof of the zero limit.

The separate [refinement protocol](holographic_bulk_prepared_pairing_refinement_protocol_20261004.md),
[module](../scripts/holographic_bulk_prepared_pairing_refined.py), and
[tests](../tests/test_holographic_bulk_prepared_pairing_refined.py) were
also inspected. They preserve the original box, fields, normalization
and tolerances, subdivide spatial quadrature, retain independent volume
and face integrals, and pin the failed v1 report.

October 9 supplement: the frozen
[v2 report](../data/derived/holographic-bulk-prepared-pairing-v2/report.json)
was read directly. It passes FOUR of five gates, not all five. On the
unchanged box z in [.65,1.05], x in [1.8,2.2], its finest results are

```text
volume/G          = 0.0021569619550857702,
sum of faces/G    = 0.0021569619550843634,
relative mismatch = 6.522417957813483e-13,
quadrature change = 6.510106793387623e-9,
source change     = 8.056794665682096e-11.
```

I independently recomputed the mismatch and face sum from the saved
numbers. These controls pass the original 1e-6 thresholds and qualify
the nonzero finite-box bare STATE/probe pairing, with its declared
numerical refinement accuracy. They are not certified rounding-error
bounds. The 12-node-per-panel result still misses the identity threshold
at 8.55e-5 and remains recorded; the 20/32 comparison and source control
support the accepted finest result. The repair does not change the box
or physical integrands, and the original v1 failure remains a failure.

The v2 boundary quadrature gate FAILS at epsilon=.2 and .1, respectively
2.234034939781095e-3 and 1.225814847729418e-5 against 1e-5. The .05 and
.025 comparisons pass, at 3.6711e-6 and 2.7625e-8. All four boundary
source-refinement controls pass; their maximum is 1.6205e-7. Accordingly
the complete finite-epsilon boundary sequence is still unqualified.
Its two failed entries are not accepted through source stability,
decay trends, or the independent analytic zero theorem. No further
grid or tolerance change is proposed or performed in this review.

The omitted-improvement negative control was not separately recorded in
v1. On October 9 the parent reports applying the old ward.ordered_currents
to the new actual analytic jets at (z,x)=(.8,1.9),(1.,2.1). The temporal
full P values without canonical factors are -6.528759600191504 and
-.05455686405404201; using -raw/2 gives their positive counterparts,
with normalized discrepancies 2.0000000000000004 and 2.000000000000001.
These parent-run controls, not rerun here, agree with the independent
algebra full=raw/2. No frozen report was modified to insert them.

No original two-vertex diagram, advanced projector-defect integration,
or original finite-cut closure is implemented in these two pairing
modules. Equations (3)-(6), especially the confirmed advanced target
(5b), are explicit next computational targets. The initial zero in
(10) is an analytic result for the limiting Cauchy fields, distinct from
both the numerical boundary failures and that unevaluated original
diagram.

## Final Eligibility: October 9, 2026

Accepted for this bounded internal review: the original finite Green
identities (3)-(6), including the two advanced-fold defects and all
directed faces; the local prepared insertion/state Cauchy dictionary
(7) in its declared ordered prescription; the distinct-descendant
current (8); and the zero exhausted initial pairing (10) of the LIMITING
Cauchy representatives for this fixed compact probe. The v2 nonzero
finite-box pairing is numerically qualified at its prescribed thresholds.
Its coexistence with zero full-slice pairing is explained by its retained
finite-box side charges. The scalar/source relations (12)-(14) provide
an analytic consistency benchmark without a new numerical result.

Not accepted: a uniform limit of the ORIGINAL regulated paired inverses,
the complete finite-epsilon numerical boundary sequence, a numerical
evaluation of either projector-defect volume, a homogeneous physical
covariance identification for U, or a value for the original selected
diagram. The compact probe's zero does not extend to the actual final
modular probe, its smearing, or the completed physical entropy. Both
gauge-source contractions, the preparation sign, and the Wightman cap
remain essential. The finite original identity is derived, not yet
numerically closed. No local theorem has been upgraded to that global
claim.

Fresh read-only checks on October 9 matched all 16 provenance entries
across the two reports (14 unique paths), including the v1 hash pinned
by v2. Both report digests were computed directly:

```text
data/derived/holographic-bulk-prepared-pairing-v1/report.json
68dbc703368f964a161723a3f6061f88d474d4ecbfe5a12d36a53bba9d2c42dd
data/derived/holographic-bulk-prepared-pairing-v2/report.json
d0b8bd00c264f812441dc4e5314e2e1c1526058eeb097bdf70b3c695ba707278
```

Execution status at this review's completion: the parent reports that
v1 was fully replayed with its failures retained, and that the five
focused tests passed. The fresh October 9 v2 replay and 432-test bulk
regression are still parent-reported RUNNING; no pass is claimed here.
This reviewer performed provenance and saved-arithmetic checks, not a
numerical replay or suite execution. The parent will record terminal
run outcomes separately. The bounded analytic and implementation review
is complete; these pending execution receipts do not change the stated
mathematical scope or erase the frozen numerical failures.

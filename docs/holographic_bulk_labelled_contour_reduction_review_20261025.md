# Labelled regular/excess reduction of the original metric source

2026-10-25, interval 10. Completed bounded review; core saved early. Only this new
review is owned. No agents, numerical campaign, scalar-programme
extension, or edits to frozen reviews.

**Core finding.** The complete original Euclidean K_E is conserved
on the closed alpha=1 geometry. Its restriction to the REGULAR part
of an alpha>1 contour is not conserved as a distribution on the
whole contour: it has two oriented seam currents. The preparation
rows are separated from these seams, but the propagated bulk stress
is not. Its actual initial normal component is explicitly nonzero.
The seam currents cancel on a smooth matched closed-circle test;
they need not cancel on the two differently ordered banks of the
continued mixed propagator. This distinction, rather than a nonzero
Euclidean contact or on-shell mode counting, controls the reduction.

## 1. Fixed graph, source and continuation

Primary local input:
[2512.11754v2](../data/derived/holographic-citation-followup-v1/2512.11754v2.txt),
(4.27)--(4.44) and Appendix E. T2 in (4.41) has its FIRST metric
vertex in R=(0,2pi) and SECOND in X=(2pi,2pi alpha). Its continuation
is the E/L term (4.44). Appendix E cancels the Euclidean INTERACTION
vertices in its mixed commutator under its stated free-field
expansion; it does not differentiate the actual metric-dependent
normal/geodesic insertion or eliminate its constrained initial data.

Reuse [interval9 results](holographic_bulk_state_sewing_results_20261025.md)
and the accepted [replica review RS1--12](holographic_bulk_replica_right_sewing_review_20261025.md).
The source labels remain b,b on the Euclidean leg and c,c on the
continued leg, with both endpoint angles, fixed C0, original J and
the same reflected banks. K_E,b=K_bulk,b-P_bb includes preparation
once. No independent endpoint source or boundary point primary is
substituted. The fixed action factors are

```text
M0=+(1/2)D_W K_E,b,
R0=-(1/2)C_H(w_s K_C,12),
D0=-(1/4)<K_E,b,D_W w_s K_C,12>.                       (LC1)
```

Keep a common smooth spatial/tip/coincidence regulator before taking
contour limits. All transpose pairings are bilinear contour pairings.
Any finite regulator's Ward defect is retained as W2/W25 of the
[ordered Ward review](holographic_bulk_ordered_source_ward_review_20261025.md),
not declared zero merely because the unregulated action is covariant.

## 2. Full preparation support and closed-cap conservation

Use the original density and field

```text
s_b=N z^(5/2) tau(z) f_b(x,y), tau=-w', N=sqrt(2pi),
L_b=(-Box-3/4)^-1 s_b,
K_bulk,b,ab=sqrt(2) S_ab(L_b,L_b),
S_ab(f,g)=partial_(a f partial_b)g
             -g_ab[(grad f).(grad g)+m^2 f g]/2.         (LC2)
```

The geodesic metric row of Q_b reaches every 0<z<=r<=R at the
original endpoint's x,y. It is not an insertion only at r or at
the boundary. The retained cap mask gives |y|>=d=tanh(.25)/2,
and R=.4. In the original angular chart

```text
theta=arg[a^2-x^2-y^2-z^2+2iay] mod 2pi,
dist(theta,{0,2pi})>=delta_cap=2 atan(d/a),
a=tan(pi/8).                                          (LC3)
```

This holds for BOTH scalar endpoints and every metric point on
either dressing row. They also avoid the Euclidean tip, since
rho^2-1>=d^2/R^2. These are support statements for the explicit
preparation, not for K_bulk. Three-slot ordering contacts between
the two endpoints and the path can occur inside this support; the
cap does not make their angles mutually separated.

The complete Ward identity can be seen directly. On the declared
source domain,

```text
div K_bulk,b=-sqrt(2) s_b dL_b,
div P_bb=-sqrt(2) s_b dL_b,
div K_E,b=0.                                          (LC4)
```

The first line follows from div S(L,L)=(Box-m^2)L dL;
the second is the source's metric/geodesic variation. Equivalently,
the variation of the normalized original <Q_b> under a smooth proper
anchor-preserving diffeomorphism is zero, and
delta<Q_b>=<K_E,b,h>/2. Both source rows and the fixed reference
are needed for this identity. These equations are distributional on
the full geometry, not just off the support of the preparation.

Thus the answer for the FULL closed cap at alpha=1 is yes:
K_E is conserved. Neither the presence of two angles nor the normal
geodesic invalidates it. A finite truncation which fails the Ward
identity carries its explicit defect instead. Properness at the
physical outer boundary is also part of the identity; an asymptotic
charged transformation has its usual outer charge.

## 3. The regular cap has two explicit seam currents

Set beta=2pi alpha and use an increasing angular coordinate theta.
The period identifies J_B={0=beta}, while J_A={2pi}. Let r_alpha
be the regular-region indicator, initially replaced by smooth
windows, and let nu_E=N_E dtheta be the unit covector pointing in
the INCREASING angular direction at either face. Put
q_E^b=nu_E,a K_E^ab. The surface delta is normalized by induced
volume, so delta_Sigma=delta(theta-theta_face)/N_E. Then

```text
div(r_alpha K_E)^b
 =q_E^b|0 delta_(Sigma_0)-q_E^b|2pi delta_(Sigma_2pi)
                  +r_alpha div K_E,                   (LC5)
1/2 <r_alpha K_E,Lie_v g>
 = integral_(Sigma_2pi) dSigma q_E.v(2pi^-)
   -integral_(Sigma_0) dSigma q_E.v(0^+)
   +outward outer/tube flux -<r_alpha div K_E,v>.       (LC6)
```

The lower face has outward normal -nu_E and the upper +nu_E.
These signs follow by integration by parts and require no assigned
half-delta. The spatial faces in LC6 are retained on a regulated
chart. For a smooth ordinary Euclidean vector and a smooth full
cover they are removed only with their actual outer/tip conditions.

With an admissible transported source, the explicit preparation has
no support in a neighborhood of either seam for alpha sufficiently
close to one, at each common finite regulator. Hence P itself
contributes no direct seam trace there. K_E's seam trace equals
K_bulk's. This does not remove the preparation from LC4 or the
interior regular integral. Taking alpha->1 on a CLOSED periodic test
identifies q_E(2pi)=q_E(0) and v(2pi)=v(0), so the two currents cancel.
Keeping two open banks instead retains the difference in LC6.

The source and window must be transported together. In the parent's
replica isometry F_alpha, the original sheet and both paths are
transported; the finite Poincare profile is not rebuilt as a new
constant-angle row. On compact regulators its gap persists by
continuity. A simultaneous unregulated alpha/source limit would
require the corresponding uniform transport estimate and is not
assumed here.

## 4. The actual seam stress is nonzero, without a numerical test

The previously established image-kernel expansion, used here only
to test the actual seam source, gives at Euclidean observation y=0

```text
L_b(z,x,0)=z^(3/2) l_b(x)+O(z^(7/2)),
l_b(x)=N/(2pi) integral_0^R dr r tau(r) integral dx' dy'
          f_b(x',y')/[r^2+(x-x')^2+y'^2]^(3/2)>0.       (LC7)
```

The radial weight, cap-filtered Gaussian and its nonempty support
make the last inequality strict for the original real ket or bra.
The gap controls the expansion and its derivatives near this slice;
see [actual initial source bounds B1--B2](holographic_bulk_integrated_charge_bounds_20261025.md).
For |x|<a the initial regular seam is the interior disk, with
nu_E=z partial_y. Substitution into the MINIMAL stress, m^2=-3/4,
g_yy=z^-2, yields

```text
K_E,yy(z,x,0)=-3sqrt(2) z l_b(x)^2/4+O(z^3),
K_E(nu_E,nu_E)=-3sqrt(2) z^3 l_b(x)^2/4+O(z^5).         (LC8)
```

The coefficient follows from (partial_z L)^2+m^2 L^2/z^2
=(9/4-3/4)z l_b^2+O(z^3); the observation-y derivative squared
starts at z^3. P vanishes here by LC3. The reflected bra and original
positive center measure do not cancel this normal component. A
reflection-symmetric assembled source can cancel its odd momentum
components, not this even component. This is an actual-source
nonvanishing of the seam current, not a claim of a nonzero final
E/L remainder or of negative Lorentzian physical energy.

## 5. The continued cap test has two banks, not a periodic test

On a common finite contour, eliminate a longitudinal block only after
attaching the vertex labels. For any contribution whose Euclidean metric
slot is Lie_v g, LC6 gives its cap contraction exactly. After transporting
the two seam faces to the same initial geometry it becomes

```text
Gamma_cap[v]=integral_r dSigma q_E,b . (v_upper-v_lower)
                         +retained outer/tube flux.       (LC9)
```

This includes the canonical half vertex on the cap. The nonzero q_E,b
is LC2/LC8, evaluated with the same-b source, not a crossed Wick stress.
For a scalar Hessian metric H chi=nabla_a nabla_b chi, the corresponding
formula is

```text
<K_E,b,H chi>_cap
 =integral_r dSigma q_E,b .[(d chi)_upper-(d chi)_lower]
                         +retained outer/tube flux,       (LC10)
```

because Lie_(grad chi)g=2 H chi. Normal derivatives of chi are part
of this expression; agreement of scalar values alone is insufficient.
LC9--10 are explicit seam functionals for the pure-gradient parts
of a reduction, not a claim that every scalar/vector constrained
component is a pure gauge field.

If the test v is generated by the selected mixed propagator and the
fold source, its two values are the two ORIGINAL orderings. They
cannot be set equal using Euclidean periodicity before continuation.
For the convention W_lower=<V(0) V(t)> and
W_upper=<V(t) V(0)>, KMS identifies the two banks with these ordered
boundary values. Thus

```text
W_lower-W_upper=-i C_V,       C_V=i(W_lower-W_upper).       (LC11)
```

This fixes a possible conversion to causal notation; vector/scalar
operator inverses also retain their action normalization and Wick
index maps. In particular it does not substitute a scalar Wightman
function for the vector kernel. Keeping LC9 as the ordered bank
difference avoids any hidden convention for that normalization.

There is a source-labelled form for the gauge-coordinate square in
the admitted harmonic candidate. On the Euclidean contour set
J_E=r_alpha K_E,b, J_X=x_alpha K_c, d_E=div J_E,
d_X=div J_X, and V_X=A_v^-2 d_X, with ALL source rows assigned by
their metric insertion points. Its exact contribution is

```text
F_v=<J_E,2kappa R_g A_v^-2 R_g^dagger J_X>
   =8kappa <d_E,A_v^-2 d_X>
   =8kappa [integral_(Sigma_0) q_E(0).V_X(0)
             -integral_(Sigma_2pi) q_E(2pi).V_X(2pi)]
                +spatial-face/regulator terms.            (LC12)
```

Both minus factors in R_g^dagger=-2div account for +8kappa.
LC12 follows by substituting LC5, so it does not duplicate the
parent's reduction of the FOLD divergence. The T2 continuation acts
on this WHOLE expression, including V_X and the seam test. In the
LC1 convention its contribution to the selected amplitude is -1/4
of the continued F_v, with the original oriented measures and
discontinuity factors. The two cap-face coefficients are therefore
-2kappa and +2kappa before those prescribed continuation factors.

Here A_v^-2 is the matched full vector inverse square. On continuation
it is the mass derivative of the same inverse family; it is not the
square of a real-time commutator. The
[harmonic candidate](holographic_bulk_harmonic_resolvent_candidate_20261025.md)
fixes this normalization. At alpha=1 a COMPLETE closed-circle pairing
can kill this block by div K_E=0. LC12 identifies exactly what must
vanish, cancel or be reassigned before extending that statement to
the selected open cap/fold contraction. LC8 shows that it cannot be
proved by setting the original cap's seam density to zero.

Nor does LC12 prove a nonzero final answer: its continued V_X may
annihilate the actual q_E, or cancel against the other induced source
and action-face terms. The assertion to test is that actual paired
functional, not a standalone nonzero Euclidean contact.

## 6. What the finite two-angle insertion changes in the strip argument

The cap endpoint and row support in LC3 is inside the regular cap
for alpha sufficiently close to one. On that support r_alpha=1 and
dr_alpha=0. Consequently the cap's windowed geodesic Ward variation
has NO additional direct row/seam contact there: the interface tensor
2v_(a partial_b)r_alpha vanishes along those paths. Internal endpoint
Ward terms are already canceled by P in LC4. This is a genuine
support zero for the unflowed cap preparation, not for its stress.

The SECOND insertion is different. For a generic original pair
d=(theta_>-theta_<)/2>0. Its two endpoints, and the intervening
metric rows, cannot all lie inside an interval of length
2pi(alpha-1) as alpha tends to one with d held fixed. A source-center
label in the excess strip does not imply that geometric containment.
The paper's single moving branch-cut argument (4.42)--(4.44) must
therefore be implemented on the actual ordered insertion; it cannot
be copied with theta replaced by its midpoint while deleting the
relative angles. This observation does not prove T2 zero.

The finite operator derivative is already explicit in the
[internal preparation identity](holographic_bulk_internal_preparation_derivative_20261025.md):

```text
Q0=A_d B_-d/sqrt(2),
Q1_internal=([I_d(V),A_d] B_-d
                         +A_d[I_-d(V),B_-d])/sqrt(2),
I_a(V)=integral_0^a du exp(u H0)V exp(-u H0),
delta alpha_s(Q)=alpha_s(Q1_internal+Q1_rows)
       +i integral_0^s dlambda [alpha_lambda(V),alpha_s(Q0)]. (LC13)
```

Thus the actual contour has the real trunk 0->is, the two oriented
imaginary branches is->is+d and is->is-d, and both ordered geodesic
rows. Negative lengths are oriented integrals. The imaginary terms
are not vertices in the open real trunk. They retain their original
preparation/vertex labels, even when a subsequent contour deformation
represents them as join terms. They must not be appended to D0 and
simply renamed an E/L interaction. Conversely, their existence is
not a license to remove the trunk's lower face.

For a matched interior gauge variation the terminal trunk charge
cancels against these internal branches and both rows. The exact
remaining initial charge, with the future Lorentzian normal n, is

```text
Gamma_root,12[v]=-integral_r dSigma v_b q_12^b,
q_12^b=n_a K_C,12^ab|0,
K_C,12,ab=i sqrt(2)[S_ab(W_>,+,W_<,+)
                            -S_ab(W_>,-,W_<,-)].          (LC14)
```

The W's are the four original scalar two-point functions with the
displayed endpoint order, as defined in W12 of the Ward review.
Both endpoint densities have the SAME c. Lateral, finite-regulator
and unequal-generator terms remain exactly those of W10/W17/W25;
LC14 is not a declaration that they vanish. No second P belongs on
the already completed cap leg. Appendix E's interaction cancellation
does not cancel LC13's source derivative or LC14's constrained root.

## 7. Instantaneous constraint blocks do not remove the kinetic seam

The separately derived
[canonical reduction CR5--CR8](holographic_bulk_canonical_constraint_reduction_review_20261025.md)
supplies instantaneous scalar/vector saddle blocks and their induced
source contraction. For a block genuinely local in the ORIGINAL
contour time, a kernel delta_C(theta-theta') and finitely many of
its derivatives have zero restriction to compactly supported tests
in the OPEN product R x X. This remains true with a spatially
nonlocal inverse. It is a support fact on open sets only.

It says nothing about identified joins, source derivatives, or the
effective charged source after eliminating the constrained variables.
Moreover, CR5 is written in a Poincare-time chart with lapse 1/z.
At t=0 the original unit-rapidity modular lapse is

```text
N_mod=(a^2-x^2-z^2)/(2az)=sqrt(rho^2-1),
                         x^2+z^2<a^2.                   (LC15)
```

This is the lapse for K=xi/(2pi). The physical modular lapse is
N_xi=2pi N_mod=(pi/a)(a^2-x^2-z^2)/z. Both satisfy the corresponding
linear static Killing-lapse identity Hess_gamma N=N gamma and
vanish at RT. Generalizing the constrained action to that lapse is
the canonical review's work; it is not inferred from the old time delta.
Poincare time locality is not modular time locality. Applying the
open-product support statement to a transformed Poincare constraint
kernel first requires the full change of slicing, gauge, canonical
variables and domain. Merely replacing its delta argument, or its
lapse, is not such a transformation. The initial canonical data and
surface bilinear below are meaningful in their declared common
slice without assuming that entire positive-time identification.

There is a specific derivative term that survives even when the
direct eliminated inverse is local in the appropriate time. Write

```text
B_Gamma(q,w)=integral_Gamma dlength m_i q^ij w_j,
w=G1 j,
S_kin,cross=-integral d lambda B_Gamma(qdot,w).          (LC16)
```

This is the q/v canonical boundary term of the actual reduction,
not an optional RT coupling. For the labelled fold w_L=lambda's
window times the original G1 j_12, denote the unwindowed vector by
w_hat_L. At a stationary regulated face, integration by parts gives

```text
-integral_0^s d lambda B_Gamma(qdot_E,w_hat_L)
 =+B_Gamma(q_E(0),w_hat_L(0))
  -B_Gamma(q_E(s),w_hat_L(s))
  +integral_0^s d lambda B_Gamma(q_E,d_lambda w_hat_L). (LC17)
```

This fixes the lower + and upper - signs, including negative s.
Equivalently the two terms come from
partial_lambda w_s=delta_0-delta_s. For a transported moving face,
the last integral also includes the derivative of its measure,
normal and trace map; it is the covariant derivative of B_Gamma,
not a discarded endpoint term. Source weights and action/Wick factors
are those already included in CR3 and LC1, not a fresh half vertex.

The initial canonical potential of LC16 is
Theta_cross=-B_Gamma(delta q,w). With the project's ordered current,

```text
Omega_cross(1,2)=-B_Gamma(q_1,w_2)+B_Gamma(q_2,w_1).     (LC18)
```

This agrees with CR10/Y8 and explains why LC17's action-root sign
does not equal the sign of a single entry in the antisymmetric
initial symplectic form. The cap contribution q_E here is its
CHARGED metric tensor, not the stress flux q_E^b in LC5--LC12;
the tensor versus vector slots keep them distinct.

For a free charged representative satisfying qdot=2Nt+Lie_beta gamma
and preserving its spatial TT gauge, CR8 combined with LC16 gives

```text
<Nt,Lw>-B_Gamma(qdot,w)
 =-(1/2)<Lie_beta gamma,Lw>
 =-<beta,j>-integral_Gamma dlength m_i beta_j(Lw)^ij.    (LC19)
```

The first equality uses <qdot,Lw>/2=B_Gamma(qdot,w), and the
second uses div Lw=-j. The original shift traction must accompany
this formula; its cancellation with the corresponding unreduced
action face is the canonical review's task. Dropping LC16 first
would lose precisely the root/terminal and effective shift-source
terms that LC17/LC19 exhibit. Neither zero constraint/constraint
initial symplectic pairing nor a local inverse delta proves they
vanish in the original labelled contraction.

The [actual initial York candidate](holographic_bulk_initial_york_source_pairing_20261025.md)
provides the explicit charged q_Y[I/GI] and the full-vector
w_R=G1(1_r j), with its retained RT contacts. Its Y8--Y9 supply
the explicit B_RT appearing in LC17--LC18 once leg labels match.
The accepted initial trace controls do not remove the finite
origin/terminal terms or the proper gauge change's sourced RT charge.
No independent initial constraint solver or numerical evaluation is
introduced by this review.
The displayed Poincare York modes are used only for INITIAL data.
Their Poincare qdot cannot replace the angular derivative in LC17.
Actual angular transport uses the previously fixed GI law and its
proper compensator, retaining the latter's RT charge and sourced
volume. Properness at AdS infinity alone does not remove that term.

## 8. Covariant auxiliary kernels and the scalar cap correction

The covariant scalar/vector blocks of the full harmonic inverse are
not the instantaneous saddle blocks of CR5. They contain spacetime
Green operators G_m=(-Box+m)^-1 and A_v^-2. They have nontrivial
continued kernels even though they are not additional positive-norm
graviton oscillators. One cannot apply the open-product delta support
statement to them. Their removal requires the combined constraint,
source and face identities, preserving TT projection as well.

For example, the harmonic scalar block has B=g-H G4 and
B^dagger J=tr J-G4 div div J. LC5 determines its ACTUAL cap row:

```text
B^dagger(r_alpha K_E,b)
 =r_alpha tr K_E,b
   -G4 div[q_E(0)delta_(Sigma_0)
                 -q_E(2pi)delta_(Sigma_2pi)]
   +transported spatial-face/Ward-defect terms.           (LC20)
```

The divergence acts on the normal, measure and tensor density as
well as the delta; normal derivative-delta contributions are included.
The added term is not supported only at the seam after G4 acts on it.
It is a definite CHANGE OF EFFECTIVE SOURCE for the scalar block.
The scalar contraction remains
-2kappa <B^dagger J_E,G3 B^dagger J_X> with the two original vertex
labels. The parent's fold calculation supplies its other row. The
trace r_alpha tr K_E includes P in the cap interior even though P
has zero trace on the seams. Dropping that interior preparation is
not justified by LC3.

In a fully closed alpha=1 Euclidean pairing the cap correction in
LC20 cancels between matched faces. In the selected continuation it
must instead be tested through the two inherited banks, as in LC10.
This is the concrete distinction between eliminating a covariant
auxiliary sector and simply replacing its source by the conserved
unwindowed trace. No sign or nonzero value of the physical residual
follows from the scalar block in isolation.

There is one useful exact support zero INSIDE the vector seam
formula, under its matched causal-family hypothesis. Let
C_v,mu=G_v,mu^R-G_v,mu^A and
C_v,2sq=-partial_mu C_v,mu|_(mu=2), with the SAME domain and
mass-independent canonical normalization. On a common smooth
interior Cauchy patch,

```text
C_v,mu|_(Sigma x Sigma)=0,
n.grad C_v,mu|_(Sigma x Sigma)=+Id delta_Sigma,
C_v,2sq|_(Sigma x Sigma)=0,
n.grad C_v,2sq|_(Sigma x Sigma)=0.                       (LC21)
```

The plus jump here is for the inverse of -Box_vector+mu. The
opposite-signed operator A=Box_vector-2 in W19 has the opposite
jump; neither normalization depends on the mass. The last two
equations follow by differentiating the first two with
respect to mass squared. Consequently the part of LC12's bank
discontinuity pairing q_E delta_(Sigma_0) with the PURE lower-root
q_12 delta_(Sigma_0) vanishes: its remaining kernel is C_v,2sq at
equal initial times. This statement uses the actual q_E and q_12
through their regulated pairings, not fictitious source-free data.

It does NOT remove the terminal, imaginary, lateral, ordered or
projection-defect parts of d_X; mixed normal derivatives of higher
order also are not covered by LC21. Nor does it remove the kinetic
boundary source LC17, or the lower-root constraint jet already fixed
by W19. A regulator which changes the canonical jump/domain with
mu retains the derivative of that change. RT/tip contributions not
represented by this smooth interior Cauchy kernel remain in LC12.
Thus LC21 is a precise restricted zero, not instantaneous E/L
vanishing for the gauge-changed candidate.

## 9. What the source-derived canonical mixed correlator supplies

RS9 of the replica review contains the complete source derivative,
including the conditional mean. It supplies both effective-source
changes and the source-dependent part of the observation after
constraints are eliminated. The distinction follows directly from
the SAME finite action, without introducing a new edge choice.
For metric blocks (q,z), an observation row h=ell_q q+ell_z z,
and linear bookkeeping source j=(j_q,j_z), integrating z gives

```text
z_mean=N^-1(j_z-B^T q),
j_eff=j_q-B N^-1 j_z,
h_eff=(ell_q-ell_z N^-1 B^T)q+ell_z N^-1 j_z,
log Z contains +(1/2)j_z^T N^-1 j_z.                   (LC22)
```

These are Gaussian bookkeeping identities for the metric sector;
the original quadratic matter stress and geodesic source rows are
inserted at the prescribed perturbative order. They do not claim
the interacting h phi phi theory is Gaussian. Differentiating before
or after this elimination yields the same RS9 mixed correlator.

The first part of h_eff changes the observation/source seen by the
charged propagator. Its derivative boundary contribution is exactly
of the LC16--LC19 form when the canonical block is used. The second
part is the constrained source-dependent metric insertion: its
commutator uses the original stress commutator LC14. It need not be
a free graviton commutator or a new on-shell oscillator. The final
quadratic term is the direct eliminated-sector contraction, with
its own original vertex labels and contour support.

Thus an omitted RS9 contribution cannot universally be called a
separate instantaneous E/L contact. It can be an effective source,
an effective observation/root datum, or the last term of LC22,
depending on which variables were eliminated. The original action
determines this decomposition. Adding all of these again to a
calculation that already uses the full source-saturated D_H and both
ordered rows would double count. Conversely replacing D_H by only
its charged mode covariance while keeping bare source/observation
rows omits the first two changes as well as the possible direct term.

To retain T2, attach the E and excess/fold metric-vertex labels
BEFORE the reduction, and extract that coefficient after every
source/observation derivative. Do not assign a label merely from
where an effective field is evaluated after a spatial inverse or
an integration by parts. A complete mixed correlator computed by
RS9 contains more than the selected open real-fold contribution;
LC13's internal imaginary terms retain their original placement.
No second copy of the already identified selected volume -D0 is
introduced by this construction.

## 10. Finite-word fidelity: a geometric T2 is not fixed by vertex labels alone

This qualification is essential to applying the preceding formulas.
Work first in a finite canonical realization, with H the SAME
Hamiltonian as in the original transfer insertion. For one original
endpoint pair, put A=Phi_>, B=Phi_< and keep its actual d>0:

```text
Q0=exp(dH) A exp(-2dH) B exp(dH)/sqrt(2),
Q_theta=exp(theta H)Q0 exp(-theta H)
                      =A_(theta+d) B_(theta-d)/sqrt(2). (LC23)
```

All source-density integrals and C0 are still those of the original
operator. The fixed reference commutes and has no effect on the
ordering comparison below. LC23 is an operator insertion with
specified order and winding, not a prescription to time order its
two points again after taking angles modulo beta.

To exhibit the distinction explicitly, take one cap-word factor O
at angle eta; the same argument applies successively to every factor
of the actual b,b cap word and to its metric rows. Suppress only the
common 1/sqrt(2) in this display. The ordered trace is

```text
F_ord=Z_beta^-1 Tr[exp(-beta H) A_(theta+d) B_(theta-d) O_eta]
 =Z_beta^-1 Tr[exp(-(beta-theta-d)H) A exp(-2dH) B
                       exp(-(theta-d-eta)H) O exp(-eta H)]. (LC24)
```

For theta in (2pi,beta), beta-2pi<d, the first propagation length
beta-theta-d is NEGATIVE. It must not be replaced by its magnitude
or omitted. Set a_theta=theta+d-beta and b_theta=theta-d. For
sufficiently small excess width, 0<a_theta<b_theta<beta. Cyclicity
and the finite KMS identity give exactly

```text
F_ord=Z_beta^-1 Tr[exp(-beta H) B_(b_theta) O_eta A_(a_theta)]. (LC25)
```

This is a cyclic movement of the WHOLE word, not an independent
wrapping of each insertion. Let F_geom instead denote ordinary
Euclidean time ordering of the wrapped points a_theta,b_theta,eta.
The difference is then explicit:

```text
eta<a_theta:
 F_ord-F_geom=<B_(b_theta) [O_eta,A_(a_theta)]>_beta,
a_theta<eta<b_theta:
 F_ord-F_geom=0,
eta>b_theta:
 F_ord-F_geom=<[B_(b_theta),O_eta] A_(a_theta)>_beta.      (LC26)
```

Endpoint coincidences retain their inherited ordering prescription.
For the full cap word, moving an endpoint past several factors gives
the corresponding sum of commutators, with the untouched factors
kept in order. Thus LC24--26 are a finite transfer-matrix derivation,
not a replacement of Q_b by a point primary. Unequal imaginary-time
scalar commutators are not identically zero in the free algebra, so
there is no general simplification setting these terms to zero.

There is an actual-support reason this matters. The original same-c
smearing allows finite separations d, including separations larger
than the cap-to-seam gap. The capped Gaussian has spatial tails and
the two original radial/heat endpoints are integrated independently
with the SAME center. Their angles are not forced to coincide.
The original reflected b cap has factors on both allowed angular
halves. Its support is not restricted to
(a_theta,b_theta) for every c pair. Therefore the middle line of
LC26 cannot be imposed throughout the actual source integral. A
small-d subset whose entire cap word lies between those angles
does admit that simple cyclic realization, but it is not the full
prepared operator. No assertion that the integrated commutator
corrections are nonzero is needed for this fidelity obstruction.

More explicitly, the one-bank angular support approaches an interval
of width pi-delta_cap, so the same-c pair permits d arbitrarily close
to (pi-delta_cap)/2. For the original a and d_cap, delta_cap<pi/3;
there are therefore pairs with d>delta_cap and b-bank factors near
delta_cap<a_theta as the excess shrinks. The Gaussian tails give
these open ordering domains nonzero source measure. They cannot be
discarded by replacing support with the central heat width.

An exact finite extension preserving the original operator is to
keep LC23--24, or the full original two-angle transfer matrix and
its inverse-density factors, with their order, sheet and winding
labels. Differentiating THAT word with H_e=H+eV generates the real
trunk and the oriented internal branches in LC13, plus its declared
rows. This follows by Duhamel differentiation of each exponential,
including negative lengths. There is no new source in this operation.
It is not the ordinary positive-Euclidean-circle word obtained by
individually folding the endpoints modulo beta.

Accordingly, preserving only the TWO METRIC-VERTEX labels R and X
does not prove that a naive geometric T2 equals LC13's real trunk,
or trunk plus internal terms. One must also carry the original
source word through the branch-sheet deformation. Its KMS moves
across other insertions generate exactly the terms in LC26. Their
metric derivatives also carry vertex labels; those derivatives
cannot be assigned to T2 by naming their eventual real-time support.
No such complete same-source identification has been proved here.
This is the precise remaining identification, not a new edge choice.

### What can legitimately tend to zero before continuation

At a fixed common regulator, suppose the NAIVE geometrically ordered
T2 integrand has an integrable bound uniform as alpha->1 on R x X.
For fixed d>0 its endpoints can lie outside X, so such a bound may
hold on separated patches. Then, simply from the excess length,

```text
|T2_geom(alpha)| <= C_reg,d (beta-2pi) -> 0.             (LC27)
```

This is a conditional PRE-CONTINUATION statement. It says nothing
about the ordered LC24 extension or about the order in which the
contours are deformed and alpha is taken to one. Coincidence of the
two metric vertices at identified joins, the tip, the d->0 part of
the actual endpoint integral, and removal of the regulator can all
invalidate the uniform bound. LC27 is not claimed for their full
combination without that estimate. Conversely a nonzero Duhamel
trunk does not refute LC27: it is a different ordered coefficient
until the missing word/contour identification has been established.

This diagnoses exactly the possible zero-limit mismatch raised by
the parent. No angular-local Rindler smearing, new state, or changed
source has been substituted. At continuum level the negative
Euclidean evolutions and their products require the original KMS/
analytic domains; finite cyclic identities alone do not prove those
limits or bound the separated terms.

## 11. Restricted scalar root zero and closeout

The suggested scalar analogue of LC21 is also valid on compact common
Cauchy tests for a fixed-geometry, fixed-domain mass family. Write
Q34=C3-C4 and Q344=C3-C4+partial_m C_m|4. The canonical initial
value and jump are mass independent. The next Cauchy jets through
order four depend at most linearly on the mass squared; the wave
equation recurrence establishes this without a mode computation.
The combination defining Q344 annihilates both the constant and
linear dependence. Hence

```text
Cauchy normal jets of Q34 through order 2 vanish,
Cauchy normal jets of Q344 through order 4 vanish.       (LC28)
```

For example, in a static normal principal form
C_m=t Id-t^3(L+m)/6+t^5(L+m)^2/120+...:
Q34 begins at t^3, while Q344 begins at t^5. The general recurrence
has the same mass-degree cancellation, including the lower-order
connection terms. The scalar cap-root/fold-root double-divergence
pair has at most two total normal derivatives of Q344 and is zero
on these tests. A varying domain or mass-dependent boundary jump
must be differentiated too. This result does not remove the
bulk-cap/root scalar pairing, volume, terminal or internal terms,
nor does it establish the source/replica identification in section 10.

**Final disposition.** LC4 answers the closed-cap conservation question;
LC5--12 give its labelled seam currents, with a proven nonzero ACTUAL
source normal component in LC8. LC20 gives the resulting scalar cap
effective source. LC17--19 retain the canonical kinetic root/terminal
and shift-source terms. LC21/LC28 prove only the stated compact
root-root zeros. LC22 distinguishes the effective source/observation
from the direct eliminated contraction, without adding either twice
to RS9.

LC23--27 expose an additional exact fidelity obligation: the original
two-angle operator word and an ordinary geometrically ordered thin-
excess T2 are not automatically the same replica insertion. Their
ordering corrections and labelled continuation remain uncomputed.
The auxiliary instantaneous-kernel argument cannot bypass this issue.
The original selected Res_EL and complete matter/current sum remain
uncomputed. No new campaign, source or scalar programme was started;
only this owned review was written.

# Extended phase-space transmission and the right edge state

2026-10-25, interval 9. The provisional core was saved early. Only this new
sidecar is written. The original real minimally coupled scalar
(m^2=-3/4), kappa=8piG, outer charged modes, source, regulators, and
EH/GHY/area--boost joint convention are retained.

This review distinguishes an artificial subdivision of one specified
global theory from its physical right observable algebra. The original
boundary-ball/replica prescription already selects the right restriction;
no new algebra or edge state is to be chosen. Full transmission and the
bulk dressed-observable identification must implement that prescription.
A Ward identity alone does not establish this bulk identification.

**Result.** E5--E13 construct the regulated moving-cut transmission
relation and its global reduction. Normal translations have the explicit
matter-flux obstruction E10 on one open side. The initial response needs
both derivatives in E17. A fixed-state canonical shear, E19--E21, changes
the right conditional state without being a central trace reweighting.
The completed [replica review](holographic_bulk_replica_right_sewing_review_20261025.md),
RS5--RS10, supplies a concrete prescription for the original right
sewing. The remaining task is its bulk realization and identification,
not a freedom to choose a different physical algebra. E19--E21 only
test what cannot be inferred from constraint projections alone.

## 1. Fixed canonical and surface data

On the initial slice use (gamma_ij,pi^ij;phi,pi_phi), with
pi^ij=sqrt(gamma)(K^ij-K gamma^ij)/(2kappa). The RT frame is the
existing future n, outward-from-r m, and Stokes tangent e of the
[join review](holographic_bulk_harmonic_join_review_20261025.md).
The complement has opposite outward m. The future joint is
S_J=integral A eta/kappa; after its GHY cancellation the corner
potential is eta delta A/kappa. This pair is counted once.

The actual right matter projection is j^R=1_r j. In the original
Hodge and RT tangent conventions,

```text
delta j^R=1_r delta j+j(m) delta_RT,
*d j^R=1_r *dj+j(e_RT) delta_RT.
```

These are fixed differentiation contacts, not adjustable edge momenta.
They are retained by the full-vector constraint particular in the
[actual constraint review](holographic_bulk_actual_constraint_trace_20261025.md).
That particular does not select the physical Poisson/TT/slicing or
edge data. The cap Einstein constraints are nonzero with their actual
matter attachments; replacing them by vacuum constraints would change
the preparation.

## 2. Core issue to resolve

A moving-cut construction must retain its embedding and normal-frame
data as well as the shared metric/scalar traces and outward momenta.
Normal translations must include the transported bulk symplectic flux;
one cannot obtain their Hamiltonians by declaring every surface charge
to be an integrable function of the area alone. Sewing must impose
matching and quotient diagonal gauge transformations, while preserving
the original physical outer charges. The remaining sections will give
the corresponding canonical construction, its reduction, and an explicit
test of whether it fixes the entire right sewing kernel I_Gamma.

## 3. Constraints and the minimal geometric extension

Work first at the existing finite regulator, with smooth canonical data
and the artificial seam inside it. For signature (-++), the constraints
in the fixed action convention are

```text
C_perp = (2kappa/sqrt(gamma))(pi_ij pi^ij-pi^2)
       -sqrt(gamma)(R_gamma+2)/(2kappa)
       +pi_phi^2/(2sqrt(gamma))
       +(sqrt(gamma)/2)(D_i phi D^i phi+m^2 phi^2),
C_i = -2 D_j pi^j_i+pi_phi D_i phi.                       (E1)
```

The gravitational perturbation is linear, but the matter stress and
its state/source variation are quadratic in the real scalar. Linearizing
both fields about phi=0 and throwing away that quadratic stress would
erase the actual problem. At the time-symmetric AdS slice the response
constraints read delta R_gamma=2kappa rho and
2D_j delta pi^j_i=sqrt(gamma) j_i, with the density convention of E1.
For the modular momentum attachment j is j^R. The nonzero cap density
and the parent's already allocated particular solutions are retained.

Use reference collars of the two regions. Their embeddings X_s, s=r,l,
include the location of Gamma and the first normal jet of the collar
map. At the surface this means

```text
X_s^a(u): two normal positions and one tangential label,
F_s^A_B(u): oriented conformal normal frame, det F_s=1,
q_s=(gamma_s,phi_s) and their full future Cauchy momenta,
q_Gamma,s and outward conormal momenta on the seam.         (E2)
```

Indices A,B=0,1 refer to the normal plane. First derivatives in u of X
fix its tangent; first normal derivatives fix F. Second normal jets
are not independent EH surface-charge data. The normal scale has zero
Komar moment map and can be fixed as a collar-coordinate convention.
The conjugate carrier variables are the three embedding momenta P_a
and normal-frame momenta. They are constrained by the bulk traces and
the action's face polarization, not extra propagating fields or
independent sources. Normal translations also transport seam field data;
their flux qualification below is part of E2. "Minimal" here concerns
the required jet order and transmitted data. F is a convenient carrier
for that data; not every component is an independent reduced oscillator.

There is a concrete check on reducing the normal jet prematurely.
Let the normal metric in collar coordinates be H_AB, and let
A be the positive length density. For xi^A=M^A_B y^B, xi|Gamma=0, the
project's Komar expression gives

```text
Q_xi|Gamma = tr(J M) du,
J^C_B = -[A sqrt(-det H)/(2kappa)] H^CA epsilon_AB,
tr J=0,       J^2=A^2 I/(4kappa^2).                       (E3)
```

Here epsilon_01=+1 and the orientation is that of the right region.
For H=diag(-1,1), J=A[[0,1],[1,0]]/(2kappa). A unit normal boost has
M=[[0,1],[1,0]], so Q=A/kappa, exactly J17 of the join review. But for
H=diag(-1,1)+h and fixed A,

```text
delta tr[J diag(1,-1)] = A h_01/kappa,
delta tr[J [[0,1],[-1,0]]] = -A(h_00+h_11)/(2kappa).       (E4)
```

The other two traceless normal jets therefore have nonzero COVARIANT
KOMAR variations even though their background charges vanish. E3 also
shows that their Casimir is already fixed by A. This is a test of the
raw covariant carrier, not permission to import its entire SL(2,R)
moment map unchanged into the prescribed ADM/GHY polarization.

In fact the fixed-face relation J10--J12 of the join review is
Omega_act=Omega_EH-cov-integral B_Sigma+Omega_J=Omega_ADM+Omega_J
(before adding the separately specified gauge-fixing sector). B_Sigma
contains the normal-metric block proportional to
h1_nm(h2_nn+h2_mm)-h2_nm(h1_nn+h1_mm). It is removed by that face
conversion. Therefore E4 is NOT evidence for two additional independent
physical shear oscillators in the minimal action corner. In its adapted
chart the independent corner pair is (A,eta); the remaining normal
metric and frame jets are shared bulk/embedding transmission data or
matched frame constraints. They must still be tracked when converting
the covariant charge to that chart. Neither dropping the jets before
conversion nor adding an independent SL(2,R) orbit after conversion
implements the fixed action.

This first-jet description is consistent with the surface-preserving
Diff(Gamma) and normal SL(2,R) structure in
[Donnelly--Freidel, sections 3.4--3.6](https://arxiv.org/pdf/1601.04744).
Equations E3--E4 here follow directly from the fixed Komar coefficient;
no quantum-group edge spectrum or pure-gravity factorization measure
is imported.

## 4. Symplectic potential, charges and the translation obstruction

Let Phi denote all metric and scalar fields. Define the field-space
one-form chi=delta X composed with X^-1. The extension is obtained by
varying the pulled-back fields, not by appending an arbitrary surface
oscillator:

```text
widehat_delta Phi = delta Phi+Lie_chi Phi,
Theta_s^ext = integral_(reference s)
                  theta_act[X_s^*Phi; delta(X_s^*Phi)].     (E5)
```

The notation theta_act includes the SAME GHY face conversion, corner
polarization and outer counterterms as the join review. For the bare
covariant bulk potential its useful expanded form is

```text
Theta_s^ext = integral_s (theta_tot+i_chi L_tot+C_chi)
                                      +integral_Gamma Q_chi,
C_chi=0 on the TOTAL gravity-plus-matter constraints.       (E6)
```

The improvements converting E6 to E5 are carried along once. In
particular the eta delta A/kappa term is not added to a potential
which already contains it. The identity behind E6 is
theta_tot(Lie_chi Phi)=i_chi L_tot+dQ_chi+C_chi. It also shows why a
moving normal embedding cannot be described just by Q_chi: the volume
transport i_chi L_tot matters. The construction by pullback is discussed
in [Speranza, equations 4.3--4.9](https://arxiv.org/pdf/1706.05061).

A spacetime gauge transformation acts by delta_xi Phi=Lie_xi Phi and
delta_xi X=-xi composed with X. Hence widehat_delta_xi Phi=0. Proper
diagonal diffeomorphisms are null directions of E5. A transformation
of one side's reference embedding/frame with the physical fields held
fixed is a different operation and can have a surface charge.

Use the ordered form Omega_P(delta1,delta2)=delta2 Theta(delta1)
-delta1 Theta(delta2). In an ordinary Darboux chart it is delta q wedge
delta p, with {q,p}=1. In the adapted boost chart put

```text
J_boost=A/kappa,        beta=-eta,
eta delta A/kappa = J_boost delta beta-delta(beta J_boost),
Omega_corner=delta beta wedge delta J_boost.               (E7)
```

Thus the charge lambda J_boost translates beta by lambda. E7 is only
a change of polarization of the fixed joint; it is not a second
area--boost term. If a covariant SL(2,R) carrier is used, its cotangent
brackets and E3 are reduced with the same face improvements and frame
constraints; they are not an extra block appended to E7. Tangential
labels carry the usual Diff(Gamma) action on densities.

The tangential and spatial-normal shift charges have particularly
simple ADM pieces. Set Pi^ij=pi^ij/sqrt(gamma). Integration by parts gives
the following for Y supported away from the physical outer face; its
outer charge is retained separately when that restriction is relaxed:

```text
integral_s (pi^ij Lie_Y gamma_ij+pi_phi Lie_Y phi)
 =integral_s Y^i C_i+integral_Gamma 2A m_i Pi^i_j Y^j,
P_e=2A Pi_me=A K_me/kappa,
P_m=2A Pi_mm=-A K_ee/kappa.                              (E8)
```

For the timelike Dirichlet seam, the Brown--York energy part of a
future-normal translation is P_n=-A k_m/kappa, where k_m is the
extrinsic curvature of Gamma in the initial slice. The actual
Hamiltonian variation also contains the lapse-gradient/boost piece
and work terms from varying the seam fields and its frame. At a
bifurcation-type jet N|Gamma=0, partial_m N=lambda, variation of the
bulk Hamiltonian constraint produces -lambda delta A/kappa; the
required differentiable surface term is +lambda A/kappa, agreeing
with E3. These are action-fixed coefficients, not independent choices
of P_n, P_m, P_e and J.

For arbitrary moving data, the accurate statement of the normal
translation charge is a one-form. With fixed spacetime xi, define

```text
alpha_xi(delta)=integral_Gamma
                 [delta Q_xi-i_xi theta_tot(delta)]_act,
(d_field alpha_xi)(delta1,delta2)
                 =integral_Gamma i_xi omega_P(delta1,delta2). (E9)
```

For a field-dependent adapted frame subtract Q_(delta xi) and use the
adjusted variation. The suffix act means the prescribed face/corner
improvements are included. If the right side of E9 is nonzero, an
integrable isolated-region H_xi has not been obtained by listing its
Komar or Brown--York part. The matching seam flux in E2 must remain.
This is the translation qualification in
[Speranza, equations 6.6 and 6.16--6.18](https://arxiv.org/pdf/1706.05061).
An extended-potential ambiguity is not silently used to override the
fixed variational principle; see also the distinction in
[Speranza 2022, section 4](https://arxiv.org/html/2202.00133v2#S4).

Here the obstruction is explicit even without a gravitational wave.
At an interior point of Gamma take orthonormal coordinates (T,R,u),
m=partial_R and epsilon=dT wedge dR wedge du. Choose real smooth
scalar Cauchy variations with compact support in a small seam collar:

```text
delta1 phi|T=0=f(u),       partial_T delta1 phi|T=0=0,
delta2 phi|T=0=0,          partial_T delta2 phi|T=0=g(u),
omega_P,matter|T=0=f(u)g(u) dR wedge du,
integral_Gamma i_m omega_P,matter=integral f g du.          (E10)
```

Radial cutoff factors equal one at R=0. The variations are legitimate
initial data for the SAME minimally coupled scalar; its mass does not
alter this symplectic calculation. At phi=0 their first-order metric
variation can be zero, so the area--boost block cannot cancel E10.
Choosing g=f nonzero gives a strictly nonzero curl of the putative
normal-translation charge. This rules out a closed autonomous surface
phase space made only of (A,eta) and freely postulated integrable
normal charges for transparent matter. The required completion is
the transmitted scalar/metric canonical trace and its flux, already
present in E2 and E5. It is not a new boundary condition setting the
actual cap stress to zero.

## 5. Sewing and the Dirac reduction

The transmission relation T is imposed before any right trace:

1. The physical embeddings agree, with identified tangential labels;
   normal frames are transported to a common frame, with opposite
   outward spatial normals. The induced A is shared.
2. Metric and scalar fields have common pulled-back seam values.
   Their outward conormal momenta sum to zero. This includes GHY
   metric momenta, scalar conormal flux and the corner contributions.
3. Both sides satisfy the total constraints E1, with the original
   source-induced attachments. Their future Cauchy momenta are the
   restrictions of ONE globally future momentum, not its negative
   on the left. Outward conormal balance and future Cauchy-momentum
   equality are different statements.
4. The action-polarized surface momenta and full frame geometry match
   with opposite outward orientations. E3 is used before the stated
   covariant-to-action conversion, not as an additional corner block.
   Ghost and gauge traces are also transmitted if the gauge-fixed
   path integral is used.

For example on the same future cap eta_l=-eta_r and A_l=A_r, so both
joint potentials and actions cancel at the internal seam. In a common
oriented charge chart the matching condition is mu_r+mu_l=0. Written
with positive A on both sides it is still A_r=A_l, not A_r+A_l=0.
The translation fluxes in E9 cancel on T because the transported
fields agree and the two interface orientations are opposite.

This produces an actual classical sewing identity:

```text
i_T^*(Theta_r^ext+Theta_l^ext)=Theta_Sigma^ext,
i_T^*(Omega_r^ext+Omega_l^ext)=Omega_Sigma,
(P_r^ext x P_l^ext)|T / G_Gamma,diag  ~=  P_Sigma.         (E11)
```

The last line includes the ordinary interior constraint reduction on
each side. To prove it, partition the bulk integral in E6: its two
pieces add to the global one; internal Q_chi terms have opposite
orientations. Matched GHY terms and E7 cancel. Conversely smooth
matched field/normal-derivative data concatenate to global data, and
two such representatives differ only by the matched diagonal gauge
transformation. This proves the local regulated presymplectic
identification. It neither requires an independently reflecting
finite seam nor imposes Dirichlet data and their momenta separately
on each side. The fixed outer charged modes are not in G_Gamma,diag:
all gauge parameters used in this quotient are proper at the physical
AdS boundary. The old charged boundary sector remains in P_Sigma.

The constrained quotient can be implemented as a Dirac reduction.
First impose E1 and a genuine bulk gauge fixing, then the matching and
frame constraints and their gauge conditions. In the finite-regulator
chart write all resulting second-class constraints as chi_alpha. For
observables F,G,

```text
{F,G}_D={F,G}-{F,chi_alpha}(C^-1)^alpha beta{chi_beta,G},
C_alpha beta={chi_alpha,chi_beta}.                       (E12)
```

There is an elementary check on the matching block that prevents a
common sign/doubling mistake. For two copies of one future canonical
trace mode use

```text
q=(q_r+q_l)/2, p=p_r+p_l,
Q=q_r-q_l,    P=(p_r-p_l)/2,
Omega_r+Omega_l=delta q wedge delta p+delta Q wedge delta P.
                                                               (E13)
```

In a symmetric regulator Q=P=0 are second-class, {Q,P}=1, and
{q,p}_D=1. Other partition weights give the equivalent weighted
identification. This illustrative interface block does not double
the continuum bulk momentum on a measure-zero seam. In contrast,
the outward momenta of two time-boundary amplitudes obey a SUM rule
by stationarity; that is a Lagrangian transmission relation between
the amplitudes, not a new pair of first-class gauge constraints.
Applying the time-boundary sum rule to the two future Cauchy momenta
would remove physical data.

For the surface-preserving edge group, diagonal moment-map matching
is first-class. The corresponding normal-translation statement applies
on the flux-matched transmission locus, not to two independently closed
open-region moment maps. Relative collar/frame choices and geometric matching supply the
remaining conditions in E12. The full matrix must include the
constraints tying the frame carrier to the shared geometry and the
action-polarized momenta P to the bulk/seam data. It is incorrect
to impose q_r-q_l and p_r+p_l as an isolated universal Dirac pair:
their mutual bracket vanishes. Normal translations close only with
their flux and bulk hypersurface-deformation terms retained. After
sewing they have the standard global constraint algebra; E11 is the
direct proof, without postulating a new central charge at Gamma.

The Hodge contacts in section 1 are compatible with E11. They arise
when differentiating a jump source. They do not mean that the metric
or its canonical conormal momentum has an independently adjustable
sheet discontinuity. In particular the controlled full-vector
particular w^R=G1 j^R has its established matched weak traces. Dropping
the contacts in its scalar potentials, or promoting their coefficients
to free edge charges, would change this transmission problem.

## 6. Moving RT data and the canonical jet of delta R_Gamma

If the surface is required to remain the classical extremal geodesic,
its normal position is determined by more than its first area
variation. In a parallel normal frame along the background geodesic,
the linearized geodesic equation is

```text
(-D_u^2+1) chi_A
   =n_A^a (nabla_e h_ea-(1/2)nabla_a h_ee),
chi_A fixed at the original regulated anchors.            (E14)
```

This follows by varying the acceleration: its normal variation is
D_u^2 chi^A-chi^A+delta Gamma^A_ee. The one-dimensional Dirichlet
Jacobi operator is positive, so these smooth regulated data determine
the two normal displacements. Tangential displacement is a label
choice. At the background, both normal extrinsic curvatures vanish and

```text
delta A=(A/2)h_ee+partial_u(A chi_parallel).               (E15)
```

Thus delta A alone does not determine the right side of E14. The
missing trace, if only area/boost data were given, is explicitly
nabla_e h_eA-(1/2)nabla_A h_ee for each normal A, with its anchor data.
If a quantum-extremal rather than a classical RT surface is intended,
the corresponding original entropy-shape variation must replace E14;
it is not inferred here. The unconstrained extension E2 itself permits
moving embeddings without imposing either extremality prescription.

For a moving region with outward displacement chi^m,
delta_X 1_r=+chi^m delta_Gamma. This is distinct from the Eulerian Lie
derivative Lie_chi 1_r=-chi^m delta_Gamma. Accordingly the varied
j^R retains (delta_X 1_r)j as well as 1_r delta j. The pulled-back
source rows, normal frame and original anchors must vary together.

The initial data needed in the parent's residual are the remaining
metric configuration AND canonical momentum responses. Their conversion
to geometric Cauchy data at K0=0 is

```text
delta K_ij=(2kappa/sqrt(gamma))
                     (delta pi_ij-gamma_ij delta pi),
partial_t h_ij=2N0 delta K_ij+D_i delta beta_j+D_j delta beta_i.
                                                               (E16)
```

The lapse/shift and embedding/frame must use the same constraint and
gauge choice; they are not additional unconstrained metric oscillators.
Knowing the scalar projections rho,j, the area coefficient or the
boost charge alone does not supply both entries of E16.

Use the original replica-induced sewing to obtain these data. Couple
initial observation sources a^ij,b_ij with PLUS signs to gamma_ij,pi^ij,
and couple lambda to the ORIGINAL quadratic probe with MINUS sign in
the exponent: exp(+a.gamma+b.pi-lambda Q), with the prescribed ordering.
Let delta_Gamma W_> and delta_Gamma W_< be the connected log-generating
functionals with one remaining interface variation, ordered as Z Q and
Q Z respectively. For either observation Z, their mixed derivatives
are -delta_Gamma<Z Q>_c and -delta_Gamma<Q Z>_c. Therefore, for
R=i<[Z,Q]>,

```text
delta R_Gamma,q = -i partial_lambda partial_a
                              (delta_Gamma W_>-delta_Gamma W_<)|0,
delta R_Gamma,p = -i partial_lambda partial_b
                              (delta_Gamma W_>-delta_Gamma W_<)|0.
                                                               (E17)
```

The minus i is explicit and agrees with RS9 of the replica review.
The action-source minus has already been used in deriving it and must
not be inserted a second time. Original contour weights and ordered
continuation remain those of RS9. A momentum insertion is
the action-derived functional derivative at the cut, with its contour
orientation; it is not another configuration covariance. Required
variations therefore include the full shared gamma and phi, their
canonical/conormal derivatives, X and F, lapse/shift constraints, and
the source-conditioned matching and measure. They also include both
original probe rows and the fixed normal-ordering reference.

In the notation already fixed by the ordered-source review, the finite
conditional scalar insertion is

```text
P_c(y)=[(ell_eff,c y)^2+C_D,c-C0_cc]/sqrt(2),
B_Gamma[v]=delta_v I_Gamma+G_after I_Gamma-I_Gamma G_before,
I_Gamma=mu_Gamma exp(-I_joint) delta_matching,
delta I_Gamma=(delta log mu_Gamma-delta I_joint)I_Gamma
                  +mu_Gamma exp(-I_joint)delta(delta_matching). (E18)
```

All shared/edge/ghost variables and the SAME dJ(c) are retained in
E17--E18. Restricting the test variations to delta_v only gives the
Ward projection of these functional derivatives. It cannot determine
their components transverse to gauge orbits. The joint coefficient
fixes the appropriate derivatives of I_joint, not the full conditional
state. The known forced constraints, preparation, propagation and
zero-data charged conversion must be subtracted in defining the
remaining delta_Gamma insertion, so E17 does not count them again.

## 7. An explicit algebra/conditional-state nonuniqueness witness

This witness holds the GLOBAL state and theory fixed. It is not a
central trace reweighting, an added joint term, or a proposed alteration
of the scalar source. It demonstrates the insufficiency of local
canonical/Ward data alone. The original boundary replica prescription
already excludes choosing an arbitrary member of this family as the
physical right algebra; the witness is not a residual freedom of that
specified boundary problem.

At the finite regulator choose a local reduced Darboux chart containing
two matter pairs (q,p),(Q,P), with {q,p}={Q,P}=1. In the free scalar limit
these can be explicit field/momentum packets with compact disjoint
interior supports and unit smearing pairing. Their perturbative
gravitational completion is taken in the same local constraint quotient
as E11; no new matter degree of freedom is introduced. Label one pair
right and the other complementary. Keep all other degrees of freedom,
including the original outer charged sector. In this chart consider
the two commuting factor assignments

```text
A_r^(s)=alg(q, p+s Q),       A_l^(s)=alg(Q, P+s q),
[p+s Q,P+s q]=0,
U_s=exp(-i s q Q),          A_r^(s)=U_s A_r^(0) U_s^dagger.
                                                               (E19)
```

The transformation is symplectic, invertible, and uses only existing
physical degrees of freedom. The GLOBAL density operator rho is not
changed. All configuration functions of q,Q are unchanged; in the
configuration cut chart the corresponding P_c(y) rows are unchanged.
If a chosen gravitational Darboux completion expresses an original
probe using other canonical variables, that SAME global probe must
instead be transformed as a coordinate expression; it is never
replaced or conjugated as a physical source. The argument does not
require a nontrivial unitary commuting with every probe on the full
ordered contour. The physical momenta of the original
action are also unchanged as global observables: when expressed in
the new factors they are p=(p+sQ)-sQ and P=(P+sq)-sq. No s-dependent
term is added to the action. A nonzero s changes which momentum
observables are assigned to the right, and is therefore a change of
algebra, not a choice of normalization of its trace.

The restriction of the SAME global state to A_r^(s), represented on
the original right coordinate space, has kernel

```text
rho_r^(s)(q,q')=integral dQ exp[i s(q-q')Q]
                                     rho(q,Q;q',Q).       (E20)
```

Its diagonal and full normalization agree with s=0, but its off-diagonal
conditional state generally does not. For a centered Gaussian marginal
of the actual fixed-regulator scalar state, use symmetrized covariances

```text
a=<q^2>, b=<p^2>, c=<q p>_sym,
d=<p Q>_sym, f=<q Q>, g=<Q^2>.
V_r(s)=[[a,c+s f],[c+s f,b+2s d+s^2 g]],
det V_r(s)=ab-c^2+2s(ad-cf)+s^2(ag-f^2).                  (E21)
```

For independent nonzero smooth scalar packets the actual regulated
reference covariance is nondegenerate, so ag-f^2>0. The covariance
identity itself is valid for any state with these moments; Gaussianity
is not needed for its algebra. This does not assume a product state
or replace the actual vacuum by a convenient state. E21 proves
that the right state cannot be the same for every s, even if its
linear coefficient accidentally vanishes. It changes a physical
right conditional covariance, not merely a central measure density.

The witness has a necessary scope qualification. A_r^(s) for s!=0 is
not asserted to be the requested right boundary-anchored algebra: it
contains an explicit complementary term in its momentum completion.
That is exactly the selection which has to be excluded by a specified
dressing/localization map. The leading right matter algebra and its
projection j^R can be held fixed by taking s of gravitational order;
the distinction then concerns its gravitational completion. On the
reduced phase space the generating functional qQ is gauge invariant,
so the bulk constraint Ward identities are unchanged. No assertion
that every independent one-sided edge symmetry has the same action
on the two algebras is needed or intended. Those actions are part of
the missing right-algebra specification.

In particular the witness is not a family of physically different
global path-integral measures with densities left uncompensated.
For a FIXED right algebra, fixed physical state and fixed positive
central z, tau_z=tau(z dot), rho_z=z^-1 rho is only a trace
representation change; it cannot serve as this witness. E19 changes
the algebra itself, and E20 displays the resulting conditional state.

## 8. Realizing the already specified right replica restriction

E11 gives the global transmission isomorphism. Its physical right
application must realize the map D selected by the original boundary
replica restriction, from boundary-anchored dressed observables to the
reduced transmission phase space. There is a concrete local
construction on smooth regulated configurations: use the ORIGINAL
boundary anchors and geodesic congruence, solve their linearized
geodesic/Jacobi equations, transport the normal frame from the fixed
boundary frame, and pull back the scalar, metric and canonical data.
Under a proper diffeomorphism D transforms inversely, so the pulled-
back observables are invariant. A gauge-fixing section implementing
this map gives their Dirac brackets by E12. No outer charged mode is
quotiented by this construction.

Specifying the normal/geodesic scalar probe alone is not a proof of
this map for every canonical momentum, frame or shape observable.
E19 exhibits precisely such an unproved completion. But the completed
replica review supplies more than that probe: its right cyclic sewing,
smooth replica pullback RS5--RS7, transported original rows RS8 and
source/canonical derivatives RS9--RS10 prescribe the target. They
determine how a full admitted global kernel induces its interface
kernel without an additional edge covariance. The needed calculation
is to implement and identify that map, including paths crossing Gamma,
shared frame data and the original regular/excess continuation. It is
not a request to select a new right algebra, state or surface measure.

For this replica-selected D, canonical action plus the ACTUAL global
state fixes the right restriction, including its initial commutators:

```text
omega_r(O)=omega_global(D(O)),
I_Gamma[D] is the induced transmission/conditional kernel. (E22)
```

At finite Gaussian level this is the restriction/Schur-complement and
determinant calculation of RS10, with E18's conditional mean retained.
There is no adjustable leftover edge coupling. The interaction and
direct source rows enter perturbatively as in RS9; the interacting
theory is not declared Gaussian. Local action/Ward data alone supply
only the constraints and corresponding projections, whereas the
original replica prescription supplies the additional identification
in principle. If the available D_1 is only an auxiliary harmonic
kernel, equality to the full admitted replica kernel still requires
proof. This is a missing bulk identification, not unspecified boundary
physics. E10 and E19--E21 rule out an area-only translation phase space
and an inference of the physical right state from Ward data alone.

## 9. Disposition and bounded verification

The constructed object is the minimal first-jet embedding/frame
extension WITH canonical seam transmission and flux. Its sewing
reduction is E11--E13. The covariant first-jet carrier E3 is converted
and constrained with the fixed GHY polarization; the minimal adapted
corner pair is E7, with the other normal jets retained as transmitted
geometry rather than extra oscillators. Normal translations
have the explicit charge one-form E9 and the nonzero matter curl E10;
they are not falsely declared autonomous Hamiltonians of one open
piece. The sewn system cancels their internal flux.

The remaining initial response is determined by the configuration and
momentum derivatives E17 of the actual induced sewing, together with
the moving-surface/frame data E14--E16 and the already specified replica
restriction. E17 uses exactly +observation minus action-source and its
resulting -i prefactor. No numerical value, physical
cut identity, selected entropy cancellation or novelty is claimed.
The parent retains the original constraint, source, ordered-contour
and RT-current work; none of it was rerun here.

Only small in-memory exact algebra was used: E3--E4's normal-frame
matrix and E21's covariance determinant. Primary literature was read
only for the extended-phase-space and integrability distinctions.
No agent, numerical campaign, old-check replay or other file edit was
performed.

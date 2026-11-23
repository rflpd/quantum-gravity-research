# Original-source momentum constraint and the initial mixed cut

2026-10-25, interval 5. Bounded independent review. Only this new file is
owned. No agents, numerical campaign, source re-evaluation, or edits to
accepted history are involved. This concerns spatial York/Hodge initial
data, not the parent's separate harmonic spacetime-operator construction.

**Disposition.** The proposed maximal-slice momentum equation and its
coefficient are correct:

```
div(L v)=-(Delta_1+2)v=kappa j,
v=-kappa (Delta_1+2)^-1 j,                  kappa=8piG.     (1)
```

Here Delta_1 is the nonnegative Hodge Laplacian on one-forms. Its
Friedrichs inverse on complete H2 is a unique mathematical particular
solution on L2. It includes the L2 harmonic-one-form sector with weight
1/2; that sector is not a zero-mode ambiguity of (1). Nevertheless
(1) does not select the physical gravitational cut. Independent TT data,
the slicing/shift prescription, asymptotic charges and RT matching are
not determined by this inverse. Section 6 gives an explicit failure of
strict Brown--Henneaux coordinate falloffs for an otherwise regular L2
particular solution, and distinguishes the already admitted weaker
non-FG gauge domain from those stricter falloffs.

Equations (14)--(18) below give the source-specific constrained mixed
Cauchy map at a common finite cutoff, including the original two-angle
momentum source. The missing physical datum is stated concretely in
section 9. Neither this map nor a nonzero constraint source is a claim
that the selected diagram fails.

## 1. Accepted inputs and conventions

Read the old [constraint results](holographic_bulk_kernel_constraint_results_20261004.md),
[unprojected results](holographic_bulk_unprojected_cut_results_20261004.md),
and [physical-action review](holographic_bulk_physical_action_review_20261004.md),
including its accepted A16. Also read the latest
[occupied/modular results](holographic_bulk_occupied_modular_results_20261025.md),
[radial candidate](holographic_bulk_radial_contact_candidate_20261024.md),
and [radial-contact review](holographic_bulk_radial_contact_review_20261024.md).
The original insertion is the one in the
[two-angle source construction](holographic_bulk_modular_source_kernel_20261025.md)
and [assignment review](holographic_bulk_original_modular_assignment_review_20261025.md),
A10--A20. None is replaced by a point primary or the old special
descendant probe.

Use signature (-++), unit AdS radius, and

```
S_g=(2kappa)^-1 integral (R+2) sqrt(-g),
delta S_m=+(1/2) integral T^ab delta g_ab sqrt(-g),
E_ab=G_ab-g_ab,                E^(1)[h]=kappa T,
gamma=(dz^2+dx^2)/z^2,        Ric(gamma)=-gamma,
n=future unit normal,         K_ij=(dot gamma_ij-Lie_beta gamma_ij)/(2N).
```

The background slice is time symmetric, K_ij=0. Write s_ij for its
metric perturbation, k_ij for its extrinsic-curvature perturbation,
and k=gamma^ij k_ij. To avoid collision with the actual source labels,
j_i=T_ni denotes a spatial one-form, while J(c) is the original
preparation-center measure. All mixed matrix elements use
R=i<[h,Q]> and tau_ab=i<[T_ab,Q]> with this same convention.

The old scalar inverse G0=(-Delta_gamma+2)^-1 is used as an accepted
input; its Legendre kernel, logarithmic normalization and prepared RT
Poisson completion are not rederived here. The new work is the vector
block, canonical momentum, actual two-endpoint source, and boundary
selection needed to use them in a cut.

## 2. Action normalization and the general York momentum equation

The ADM Legendre transform of the declared action gives

```
pi^ij=sqrt(gamma)/(2kappa) (K^ij-gamma^ij K),
H_i^g=-2 D_j pi^j_i,           H_i^m=pi_phi D_i phi,
pi_phi=sqrt(gamma) n(phi).
```

Consequently the linear initial constraints are

```
(D_i D_j s^ij-Delta s+s)/2=kappa rho,       rho=T_nn,
D^j k_ji-D_i k=kappa j_i.                                 (2)
```

There is no extra half vertex in (2). Its coefficient follows from
H_i^g+H_i^m=0 and the original h.T/2 interaction, not a fitted mode norm.
Linearizing pi about K=0 introduces no additional metric-times-K term:

```
p^ij=sqrt(gamma)/(2kappa) (k^ij-gamma^ij k).                 (3)
```

For a one-form v define the two-dimensional tracefree conformal Killing
operator, distinct from a full Lie derivative,

```
(L v)_ij=D_i v_j+D_j v_i-gamma_ij D_a v^a.
```

Commuting its derivatives with Ric=-gamma gives

```
D^j(L v)_ji=(D^j D_j-1)v_i,
Delta_1=d delta+delta d=-D^j D_j-1,
A1:=Delta_1+2=-D^j D_j+1,
div L=-A1.                                                (4)
```

The two curvature signs in (4) are essential. Replacing A1 by Delta_1
or Delta_1+1 changes the constraint. For

```
s_ij=2psi gamma_ij+s_ij^TT+Lie_xi gamma_ij,
k_ij=(L v)_ij+k_ij^TT+(k/2)gamma_ij,
tr s^TT=div s^TT=tr k^TT=div k^TT=0,
```

the general momentum equation is

```
(-Delta_gamma+2)psi=kappa rho,
A1 v=-kappa j-(1/2)d k.                                   (5)
```

Thus maximal slicing k=0 yields (1). A nonzero prescribed k is not an
error: it is slicing data, and the d k/2 term must then be retained.
The source need not be an exact gradient; the original finite-collar
bilocal generically has both exact and coexact momentum components.

For compactly supported u,v the integration identity is

```
<u,A1 v>=(1/2)<L u,L v>
         =<D u,D v>+<u,v>.                                (6)
```

The first equality has the appropriate boundary flux when the tests
are not compact; section 7 retains it. The closure on complete H2
is coercive. Since Delta_1>=0, A1>=2 on its Hodge Friedrichs domain,
so ||A1^-1||_(L2->L2)<=1/2. This proves a well-defined particular
vector response for admitted L2 sources, not completeness of the
physical gravitational phase space.

## 3. Harmonic one-forms and independent homogeneous tensor data

H2 has nontrivial L2 harmonic one-forms. For an explicit example use
the unit disk with gamma=4(du^2+dv^2)/(1-u^2-v^2)^2. The Euclidean
coordinate f=u is hyperbolic harmonic, although f is not L2 in the
hyperbolic measure. Its one-form df=du is L2:

```
integral_H2 |df|_gamma^2 dSigma=integral_disk du dv=pi,
d(df)=0, delta(df)=0, Delta_1 df=0.
```

Accordingly an L2 harmonic component j_h contributes

```
v_h=-(kappa/2)j_h,       div L v_h=kappa j_h.               (7)
```

It must neither be discarded nor treated as an arbitrary kernel of A1.
For an L2 Hodge decomposition j=d alpha+*d beta+j_h, with potentials
chosen in their appropriate domains, commutation with d and * gives

```
A1^-1 j=d G0 alpha+*d G0 beta+(1/2)j_h.                    (8)
```

Here G0=((-Delta_gamma)+2)^-1 on scalar potentials. The example df
above belongs in the harmonic sector; allowing its non-L2 potential
again in alpha would double count it. Equation (8) is a decomposition
of the complete inverse, not permission to impose boundary falloffs
separately on its three pieces. Their boundary expansions can cancel.

Uniqueness of v in this domain is different from uniqueness of k_ij.
An arbitrary admitted TT tensor can still be added to k_ij, as can
TT spatial metric data. In a conformal disk chart, real holomorphic
quadratic differentials give tracefree divergence-free covariant
tensors. For example Re[(du+i dv)^2] is regular, nonzero and L2 in
the hyperbolic tensor norm. Its existence directly prevents the
inference 'A1 has no zero mode, therefore the gravitational initial
data are unique.' The physical asymptotic/gauge conditions determine
which such tensors survive and their charges. They are not new local
propagating gravitons in three dimensions.

## 4. Slicing, lapse and shift cannot be omitted

For a normal spacetime diffeomorphism zeta=f n on the static AdS slice,
the induced initial change is

```
delta s_ij=0,
delta k_ij=D_i D_j f-f gamma_ij,
delta k=(Delta_gamma-2)f=-A0 f,       A0=-Delta_gamma+2.     (9)
```

This sign follows directly from K=(dot gamma-Lie_beta gamma)/(2N):
zeta^t=f/N gives delta beta_i=-N D_i f+f D_i N, and static AdS has
D_i D_j N=N gamma_ij. Choosing f=G0 k makes the slice maximal on
the selected domain, but f has boundary traces and need not vanish
at RT. If the required physical boundary clock/gauge does not admit
that f, (9) is not a license to impose k=0 regardless.

The relation A1 d=d A0 implies delta v=df/2 under (9), with the
associated boundary terms if the domains differ. It reproduces the
entire delta k_ij, not just its trace. This also displays why a
homogeneous choice in a scalar or vector boundary problem can change
the representative without changing the local momentum source.

The actual time jet in a static chart is

```
dot s_ij=2N k_ij+2D_(i delta beta_j).                       (10)
```

Thus (s,k) is an invariantly useful ADM Cauchy pair, but is not yet
all components of (h,nabla_n h). Lapse/shift and their boundary
conditions determine that conversion. In particular, maintaining
s=2psi gamma+s^TT with no spatial gauge term and k=0 requires

```
div(delta beta)=2 dot psi,
A1(delta beta)=2 div(N k_tensor)                           (11)
```

on the appropriate domain; the second equation is the divergence of
the tracefree part of (10). Arbitrarily setting the shift to zero
while differentiating the conformal constraint solution generally
violates this gauge-maintenance condition. Lapse preservation of the
maximal condition and the boundary clock is a further evolution
condition. None is supplied just by the instantaneous inverse (1).

## 5. Original two-angle source and the explicit constrained bracket

Keep the common finite scalar/transfer/angular regulator Lambda of
assignment-review A12--A13. Spatial walls or compact tests, if used,
are also common to the endpoint contractions and constraint map.
Do not take separate continuum limits of shifted Wightman factors:
their out-of-strip growth has already been identified in that review.

For the SAME original label c, the endpoint densities are

```
dnu_c(X)=s_c(X) dvol_E(X),
s_c=N0 z^(5/2)(-w'(z)) f_c(x,y),       N0=sqrt(2pi),
bar_theta=(theta_>+theta_<)/2,         Delta=theta_>-theta_<,
Q_12=Phi_E(Delta/2,Y_>) Phi_E(-Delta/2,Y_<)/sqrt(2).
```

N0 here is the normal-operator normalization, not the ADM lapse N.
The source retains both endpoint angles, the normal covariance contact,
fixed reference, full collar and original heat/cap density. Let

```
F_a^+(X;s)=<phi(X) Phi_E(theta_a-bar_theta+is,Y_a)>_Lambda,
F_a^-(X;s)=<Phi_E(theta_a-bar_theta+is,Y_a) phi(X)>_Lambda,
a=1,2 in the original ordered endpoint order.
```

All derivatives below act on the observation X and are evaluated on
the initial slice. Write pi_a^sigma=n(F_a^sigma) and D_i F_a^sigma
for its scalar Cauchy jets. The accepted Wick expression A13 gives
the explicit initial sources

```
rho_12 = i/sqrt(2) sum_(sigma=+,-) sign(sigma)
 [pi_1^sigma pi_2^sigma
  +D^i F_1^sigma D_i F_2^sigma+m^2 F_1^sigma F_2^sigma],

(j_12)_i = i/sqrt(2) sum_(sigma=+,-) sign(sigma)
 [pi_1^sigma D_i F_2^sigma+pi_2^sigma D_i F_1^sigma],
m^2=-3/4.                                                (12)
```

This follows from S_nn(F,G)=[nF nG+DF.DG+m^2FG]/2 and
S_ni(F,G)=[nF D_iG+nG D_iF]/2. It is a difference of ordered Wick
products, not an absolute square or product of commutators. In
particular j_12 need not be a gradient. Individual endpoint terms
need not be real or Hermitian. Their reflected combination, with
the specified source weights, supplies the correct reality property.

At fixed real modular s, define the actual weighted normal sources

```
(rho_c,j_c)(X;s)=integral dnu_c(1)dnu_c(2)
                  W_bar_theta(s) (rho_12,j_12)(X;s),
W_theta(s)=1/[4 sinh^2((s+i theta)/2)].                     (13)
```

The center integration J(c) is performed only after the same-c endpoint
pairing. There is no extra identical-scalar factor: (12) already uses
Q_12's 1/sqrt(2). Fixed-reference/centering identity operators commute
with the initial fields; their metric variations are still retained
in the full state/source functional.

Choose first a mathematical maximal-slice prescription on complete H2:
G0 and G1=A1^-1 Friedrichs, vanishing auxiliary boundary data, and no
added TT or spatial-gauge data. For admitted sources the forced part is

```
(R_con^gamma)_ij(X;12,s)=2kappa gamma_ij G0[rho_12](X;s),
(R_con^K)_ij(X;12,s)=-kappa (L G1[j_12])_ij(X;s),
(R_con^pi)^ij(X;12,s)=-sqrt(gamma)/2 (L G1[j_12])^ij(X;s).
                                                               (14)
```

The same formulas apply to (13) while keeping its common cutoff.
These are i<[gamma_con,Q_12]>, i<[K_con,Q_12]> and
i<[pi_con,Q_12]> on the chosen reduced prescription. The absence
of kappa in the last line is required: pi_g itself contains 1/(2kappa).
It is not a change of gravitational coupling. The inverse maps are
complex linear on these matrix elements.

The corresponding leading matter-dependent initial operators are

```
(h_con)_ij=2kappa gamma_ij G0[:T_nn:],
(k_con)_ij=-kappa L G1[:T_n. :],
(p_con)^ij=-sqrt(gamma)/2 (L G1[:T_n. :])^ij,               (15)
```

with weak products on the same regulated domain. Commuting (15) with
the original Q_12 proves (14), rather than inferring it from a free
graviton mode covariance. If a regulator creates a stress Ward defect,
it must be retained and repaired in that same regulated action; finite
spectral truncation alone is not a proof of diffeomorphism invariance.

The actual integrated delta K has the outer minus in A11. Therefore
the contribution to i<[h,delta K]> is minus the J(c),s integral of
the W-weighted version of (14). It must not receive a second minus
from redefining tau, or a second 1/sqrt(2).

For a finite domain Omega and nonzero boundary/slicing data, replace
(14) by the explicit qualified map

```
psi=kappa G0,D rho+H0 b0,
v=-G1,D(kappa j+(1/2)d k)+H1 b1,
R_con^gamma=2psi gamma+s^TT+Lie_xi gamma,
R_con^K=L v+k^TT+(k/2)gamma,
R_con^pi=sqrt(gamma)/(2kappa)[L v+k^TT-(k/2)gamma]^raised.
                                                               (16)
```

Here the symbols denote mixed matrix-element data, not arbitrary
classical values fitted afterward. H0,H1 are Poisson extensions of
the specified traces b0,b1 on the finite domain. Section 7 describes
which boundary conditions make these maps well defined. Equation
(16), with (12)--(13), is the source-specific answer available before
the physical boundary/cut prescription is supplied.

### Check against accepted A16 without extrapolating its source

To check the action coefficient use ONLY as a normalization control
the old descendant source. Put a=3G/sqrt(2), alpha=a/(2kappa),
r=n(q)=q_t/N. Accepted A16 and the unprojected review give

```
rho=alpha(Delta_gamma-2)q,       j=alpha d r,
s_conf=-a q gamma,             k_conf=-(a/2)r gamma,
k_conf_trace=-a r.
```

In (5), kappa j+d k_conf_trace/2=0, so v=0 in that conformal
representative. In maximal slicing choose f=-a G0 r. Equation (9)
gives

```
s_max=-a q gamma,
k_max=-(a/2)r gamma+D D f-f gamma=L(df/2),
v_max=df/2=-(a/2)d G0 r=-kappa G1 j.                       (17)
```

This reproduces the accepted coefficient and momentum data, up to
the stated normal diffeomorphism and its boundary traces. A16 remains
accepted in its local fixed-fold domain; it is not reopened here.
Conversely its single-descendant scalar q is not substituted for the
generic finite-collar two-angle source (12). The new elliptic f need
not inherit the old q's special open vanishing near RT.

## 6. A concrete asymptotic obstruction to an unqualified L2 cut

Strict Brown--Henneaux coordinate falloffs in the Poincare chart are

```
h_tt,h_tx,h_xx,h_zz=O(1),    h_tz,h_xz=O(z),
g0=z^-2(-dt^2+dz^2+dx^2),  N=1/z,
```

with the same orders for the required boundary/time derivatives.
Using (10) directly, these imply

```
k_zz,k_xx=O(z),             k_zx=O(1).                     (18)
```

An L2 York inverse alone does not impose (18). Take a smooth,
nonnegative, nonzero compact scalar eta on H2, and the admissible
gradient momentum source j=d eta. Set u=G0 eta. Near a finite boundary
coordinate, u=z^2 a(x)+O(z^4), where the decaying Green/Poisson
coefficient a is generically nonzero (positive for this example).
The full-H2 maximal particular solution is v=-kappa d u. Direct
covariant differentiation gives

```
(L v)_zz=-6kappa a(x)+O(z^2),
(L v)_xx=+6kappa a(x)+O(z^2),
(L v)_zx=-6kappa z a'(x)+O(z^3).                           (19)
```

These data are regular and L2 in the hyperbolic tensor norm, satisfy
the momentum constraint, and fail the first two orders in (18).
This is a counterexample to sufficiency of the bare L2 prescription,
not a claim that the actual source equals d eta or that it has these
particular nonzero asymptotic coefficients. For the actual source,
those coefficients must be obtained from (12), not guessed to vanish.
This gradient source can also be realized by smooth compact scalar
Cauchy data: take phi=eta and n(phi) equal to one on the support of
D eta, smoothly cut off farther out. Then T_ni=D_i eta. It is not
necessary to posit an unconserved arbitrary tensor to obtain this
initial momentum example; its subsequent stress evolution is fixed
by the scalar equation.

It also makes the slicing qualification concrete: f~z^2 changes
zeta^t=f/N~z^3 and can produce h_tz=O(1), even though it changes no
leading boundary clock or metric. Such a normal diffeomorphism is
not automatically a transformation within the strict coordinate
falloffs just displayed.

The project has already admitted some weaker non-FG representatives.
The [boundary-mode modular review](holographic_bulk_boundary_mode_modular_review_20261024.md),
M8 and its following discussion, explicitly allows an O(1) mixed
component and proves a vanishing outer EH charge on its smooth packet
test domain. Thus (19) does NOT reject that prior construction or all
proper gauge completions. It proves the narrower point that choosing
L2 G1 neither selects strict Brown--Henneaux data nor supplies the
charge theorem for the weaker domain. One must choose and justify
one physical domain consistently for the actual source and both
legs. Adding appropriate TT/boundary/gauge data may change (19);
that completion is not determined by (1).

Fixed leading boundary metric does not set the normalizable
Brown--York stress or boundary-graviton commutators to zero. Those
state-dependent data are part of the missing selection, just as
they were for the regular free boundary modes. No boundary mass or
angular-momentum sector is removed solely because the bulk has no
local graviton polarizations.

## 7. Finite boundary problem, RT traction and full-slice extension

For a smooth finite Omega, prescribing BOTH components of v on its
boundary makes the Laplace-type operator A1=-D^2+1 a coercive
Dirichlet problem. Its zero-trace inverse is G1,D. For trace b1,
the Poisson operator in (16) is

```
(H1 b1)_i(X)=-integral_boundaryOmega dS_Y
                  D_(m_Y) G1,D,i^j(X,Y) (b1)_j(Y),        (20)
```

with outward unit normal m and covariant derivative in the second
slot. This is the vector Green identity, not a scalar image kernel
applied componentwise. On the complete H2 Friedrichs domain the
outer flux vanishes by domain closure; this is not permission to
drop an internal boundary after restricting the solution to a wedge.

The York form makes the physical flux especially visible:

```
integral_Omega u^i A1 v_i
 =(1/2) integral_Omega (Lu)^ij(Lv)_ij
   -integral_boundaryOmega u^i m^j(Lv)_ji.                (21)
```

For maximal data, multiplying the actual constraint by a smooth
test vector eta gives

```
kappa integral_Omega eta^i j_i
 =integral_boundaryOmega eta^i m^j k_ji
  -(1/2) integral_Omega (L eta)^ij k_ij.                   (22)
```

Consequently specifying a zero RT traction independently of the
source/other boundary data can violate this identity. In particular
tests with L eta=0 relate the momentum source to boundary charges.
Those pairings must be computed with the actual source, not declared
zero by a cap gap. Prescribing traction alone is not the Dirichlet
problem above: conformal Killing fields satisfy L eta=0 and require
their own compatibility/quotient conditions. A generic phrase such
as 'normalizable vector Green function' does not choose between these
different boundary problems.

The Hamiltonian constraint must be glued as well; matching only the
momentum traction is insufficient. Its finite-domain identity is

```
kappa integral_Omega f rho
 =(1/2) integral_Omega s^ij
             [D_i D_j f-gamma_ij Delta f+gamma_ij f]
 +(1/2) integral_boundaryOmega
   [f m_i(D_j s^ij-D^i s)-m_j s^ij D_i f+s m^i D_i f],
s=gamma^ij s_ij.                                         (22a)
```

For the conformal block this boundary term is
integral(psi partial_m f-f partial_m psi). With no interface layer,
the two sides therefore match psi and cancel their outward normal
derivatives. In the full tensor/gauge decomposition they must match
the corresponding geometric traces and the entire flux in (22a),
including the embedding/normal-frame convention. A mismatch can
create a delta or delta derivative in the constraint. It is not
fixed by the statement that an auxiliary potential is normalizable.

For the wedge, the boundary consists of the outer regulator and RT.
Their normals and induced orientations are opposite across a gluing
surface. The full-H2 solution restricted to the right wedge generally
has nonzero v|RT. Replacing it by the wedge zero-Dirichlet solution
changes it by H1(v_full|RT), as well as any exterior-source contribution
needed before restriction. Restriction is not the same operation as
setting source or potential data to zero on the complement.

This is particularly relevant for the present Q_12. It is a reduced
right-transfer insertion. Applying a full-H2 inverse requires a
specified common regulated global embedding/gluing that supplies
the source on the other half and matches traces at RT. A naive zero
extension need not be smooth and can add interface distributions.
A finite scalar spectral truncation also need not retain exact
spacelike factorization. Neither the Poincare ket/bra banks nor the
preparation's explicit time gap selects this extension.

Use a globally future unit normal. On the initial right wedge the
unit modular-time normal agrees with it. The boost Killing vector
reverses time orientation on the complementary wedge; it cannot
define the same future normal there merely by keeping its sign.
The two-angle transfer prescription and metric gluing must respect
this distinction. In particular theta=pi source support is retained,
not deleted or identified with a second copy of theta=0.

## 8. What the canonical pairing adds, and what it does not

The ADM bulk symplectic convention compatible with the project's
ordered current is

```
Omega_ADM(A,B)=integral [s_A,ij p_B^ij-s_B,ij p_A^ij].
```

Boundary/corner improvements relating this potential to the selected
EH/GHY/counterterm potential must be retained at a finite cut. For
the maximal particular pair (14), set w=G1 j and u=G0 rho. Its
pairing with arbitrary initial data M is explicitly

```
Omega_ADM(M,R_con)
 = integral_Omega dSigma [(D_i s_M^TF,ij) w_j+k_M u]
   - integral_boundaryOmega dS m_i s_M^TF,ij w_j.          (23)
```

Here k_M is the trace of the extrinsic-curvature perturbation of M.
To derive (23), substitute p_R=-sqrt(gamma)Lw/2 and
s_R=2kappa gamma u. The first term integrates by parts using
s_M:Lw=2s_M^TF,ij D_i w_j; the second uses
gamma_ij p_M^ij=-sqrt(gamma)k_M/(2kappa). This checks the action
normalization in an actual mixed pairing, not by assigning a free
oscillator norm to the constrained sector.

For compact test gauge vectors zeta=f n+eta, the same canonical
form and (2) imply

```
Omega_ADM(R_con,Lie_zeta g)
                 =integral dSigma [f rho+eta^i j_i],       (24)
```

with all finite boundary terms restored for noncompact tests.
The sign agrees with the accepted sourced HIW identity because
epsilon_a|Sigma=-n_a dSigma. Equations (23)--(24) test the vector
constraint as well as the scalar normalization.

Two pure maximal particular pairs have zero bulk ADM symplectic
pairing: their s is pure trace and their p tracefree. This does not
remove their physical mixed brackets or their pairing with general
prepared data, boundaries, matter or dressing. It shows why the
constrained sector cannot simply be relabeled as an independent set
of normalized radiative graviton oscillators.

For gauge conversion the full accepted identity remains

```
Omega_P(M,Lie_zeta g)
 =-integral_boundarySigma chi_zeta(M)
  -integral_Sigma zeta_b tau_M^ab epsilon_a.               (25)
```

With boundarySigma=B-X this is -Q_B+Q_X-volume. Proper behavior
at conformal infinity does not set Q_X or the stress-volume term
to zero. The [gauge/source review](holographic_bulk_gauge_source_review_20261004.md)
also specifies the field-dependent-vector qualification: hold the
matrix-element gauge vector fixed in this identity, or retain the
corresponding -Q_(delta zeta) term in a field-dependent treatment.

The source-saturated Euclidean FG radial kernel and its derivative
ordering polynomial do not resolve this choice. As the accepted
radial-contact review explains, their conserved-source pairing
equivalence is not a pointwise physical Cauchy-jet identification.
Continue the same gauge/source prescription and contacts together;
do not turn a Euclidean ordering delta into an extra ordinary
commutator by decree, or add (14) to an inverse that already contains
these forced initial constraints.

The introduction and boundary/current scope of the parent's new
[harmonic-cut candidate](holographic_bulk_harmonic_cut_candidate_20261025.md)
were read after this derivation. Its spacetime gauge-fixed operator
algebra is outside this sidecar and is not independently accepted here.
The present test of any such realization is concrete: pull its common
regulated initial data into (2), compare their sources with (12),
and identify their k, TT data and boundary traces in (16). Its named
advanced/retarded gauge prescription must induce the same gluing,
charges and source variations used in the selected physical current.
One should compare the already constrained data, not add a duplicate
York response merely because the representation has changed.

## 9. Explicit qualified map and the remaining physical datum

At a common finite cutoff, (12)--(16) give an explicit forced
momentum-and-density map for the original source. With complete-H2
L2 data the particular map (14) is unambiguous. For a physical wedge
cut it remains conditional on the following concrete selection:

* The full-slice embedding or two-sided gluing of the regulated
  reduced insertion. This fixes exterior source values and the RT
  traces, rather than assigning an unrelated zero extension.
* The prescribed trace k (maximal or otherwise), lapse/shift and
  spatial gauge, together with their allowed boundary clocks.
* The boundary traces b0,b1 and admitted TT metric/momentum data in
  (16), or equivalent metric/traction matching and Brown--York charge
  data that determine them. Fixed g0 alone does not determine them.
* The actual cut symplectic/edge prescription and its bracket with
  the metric-dependent source. At a no-layer gluing, induced metric
  traces and the Hamiltonian flux (22a) match, and outward momentum
  tractions from the two sides cancel. The slice's temporal normal,
  the spatial RT normal and the corner normal frame are distinct
  data of that geometric matching. If the source/cut carries a
  corner charge, its prescribed bracket supplies the corresponding
  jump instead. It is not freely set to zero.

More operationally, the missing vector datum in a wedge Dirichlet
representation is the two-component function

```
b1_i(Y;12,s)=i<[v_i|RT(Y),alpha_s(Q_12)]>_Lambda,
```

together with the admitted homogeneous TT momentum/charge completion
and slicing data. Its contribution is exactly L H1 b1 in R^K and
sqrt(gamma)L H1 b1/(2kappa) in R^pi. Setting b1=0 is an extra
physical gluing choice, not a consequence of (1), cap support, or
proper asymptotic gauge. Equivalent traction data must satisfy
(21)--(22) and specify the conformal-Killing/TT ambiguities.

Finally the initial **physical** mixed leg may also contain
i<[h_free,delta_g Q_12]>, boundary-algebra and normalization/cut
terms. The assignment review A16 fixes how to obtain these: vary
both transported endpoint rows AND the same regulated contour scalar
inverse. The original geodesic-normal source variation is included
once. The forced particular map (14) does not compute these terms,
and the scalar transfer construction alone does not supply their
gravitational bracket. They cannot be inferred from the four passed
Poincare-bank overlaps.

Thus the obstruction is not an unspecified inability to invert a
vector operator. The operator is invertible and its actual source
is (12). What remains is the same-regulator gravitational boundary/
cut state and dressing prescription selecting the homogeneous,
RT and clock data in (16). Until that datum is supplied and matched
to the parent's spacetime kernel, (14) is a qualified particular
initial commutator, not the complete physical C_h or the selected
E/L residual. No numerical campaign is needed to establish this
distinction, and none was started.

## Provenance

Primary input SHA256 at read:

```
17b306d38e7bf5432253d9eab36d4d6f458ff0fc561faf5700c5ae009e2e1bb7
docs/holographic_bulk_kernel_constraint_results_20261004.md
88c8222bdb70096fb266c1bd2a312e05f13214076588994a6debdaa379284836
docs/holographic_bulk_unprojected_cut_results_20261004.md
cd5994afec17fd4bbffc9494ba2bed3fa39b9c3adaa304855d4c008cc511c9b2
docs/holographic_bulk_physical_action_review_20261004.md
13e5f2e13bb4b23db8f8e325601354404c4126ab670271f22994aac7c95fa5e2
docs/holographic_bulk_occupied_modular_results_20261025.md
d7e55c07bf51309d877104dfd0e1483a29d8be9a0cc15905dd3888356d97db09
docs/holographic_bulk_radial_contact_candidate_20261024.md
fe8c1307f3e855a8db75db09c357ba824a8c32b679ace72993a974047acf3b31
docs/holographic_bulk_radial_contact_review_20261024.md
0df3a2bea9c40c6c9068642424ff51eb4d13704e11b2978559fa9a44a594de3e
docs/holographic_bulk_original_modular_assignment_review_20261025.md
1e73bbec4ee949dc058be6710400747bfbb90d4f9cf4631731e628457208329f
docs/holographic_bulk_boundary_mode_modular_review_20261024.md
98ef6b781ecbd23f3e4d223f827fb8cba05a25adc98837a2cb9cef7791f8cac0
docs/holographic_bulk_modular_source_kernel_20261025.md
34c5ff5e6376dd4c51f10196e24c3bcc483a78f91c7ae867cdda9705e139797f
docs/holographic_bulk_gauge_source_review_20261004.md
```

Three small, in-memory exact SymPy checks independently constructed the
Poincare H2 Christoffel symbols and verified: div(Lv)=roughDelta(v)-v
for arbitrary component functions; the vanishing momentum constraint
of D_i D_j f-f gamma_ij for arbitrary f; and every component of
L d(z^2 a(x)) used in (19). All symbolic residuals were exactly zero.
No numerical integration, source evaluation, script or data artifact
was produced. The primary action and source coefficients are derived
above; these geometric checks do not certify a physical boundary domain.

Only this new review is written. These are analytical and static-source
checks, not independent numerical replay or external expert review.

## Supplemental review: internal preparation derivative, equations (1)--(4)

2026-10-25. Separate, bounded coefficient challenge of the parent's
[internal-preparation derivative](holographic_bulk_internal_preparation_derivative_20261025.md),
SHA256 `320c3c035848cb7257c3b135d68aec73225413c3f6b50a8065bbe424a87687a6`.
**Accept the signs and coefficients of (1)--(4) within their explicitly
declared finite-product/free-factorization scope. No coefficient change
is needed.** This supplement does not select a physical cut or complete
the actual geodesic-row derivative. No numerics or other files were used
for output.

For U_e(a)=exp(a H_e), Duhamel differentiation gives

```
(partial_e U_e(a)) U_0(a)^-1|0
 =I_a(V)=integral_0^a du exp(uH0)V exp(-uH0),
partial_e[U_e(a)A_e U_e(a)^-1]|0=[I_a(V),A_a]+(A1)_a.
```

This proves parent (1) by the ordered product rule, including its fixed
1/sqrt(2). In particular I_-d=-integral_0^d du V_-u. After changing
variables to positive u in (3), its two integrands therefore enter as

```
-1/(2sqrt(2)) integral_0^d du {
 C_h(+u) <[T_(+u),A_ds] B_-ds>
 -C_h(-u) <A_ds [T_(-u),B_-ds]> }                         (S1)
```

with the same spatial measure and real shift s suppressed. Reversing
the second segment without this minus would be incorrect. Euclidean
u corresponds to Lorentzian time s-iu: the positive segment runs from
s to s-id and the negative segment from s to s+id. No extra causal i
is attached to the real-du formula. The symbols h_E,T_E in the parent
are imaginary-time-evolved canonical components; conversion to an
actual Euclidean tensor basis requires the common Wick factors and
contour measure, not an independent sign adjustment.

For a=is, I_is=i integral_0^s dlambda alpha_lambda(V), which proves
(2), also for negative s with oriented limits. In the stated free
factorization, [h,T]=[h,A]=[h,B]=0 at these regulated arguments.
Inserting V_m=-integral h.T/2 into the internal product derivative and
using i<[h_sigma,h_u]>=C_h gives exactly -1/(2sqrt(2)) in (3).
The scalar endpoint commutators stay in their original order; their
different segments and metric factors prevent replacing either by
[T,Q0]. For the real derivative, the outer i bracket and the inner
i in (2), together with <[h,h]>=-i C_h and <[T,Q0]>=-i K_C, give

```
R_fold=-(1/2) integral_0^s C_h K_C,
```

as in parent (4) and assignment-review A14. At s=0 this fold is zero
while the internal derivative can remain; at d=0 the internal
derivative is zero. Neither limit removes rows or constrained initial
brackets.

The following qualifications delimit the acceptance for the actual Q:

* H_e must be the specified generator of the same regulated RIGHT cut,
  with H0=K_R,0/(2pi). Its unit-rapidity bulk matter derivative is V_m
  with the right-slice lapse/measure. Substituting a whole-slice Killing
  Hamiltonian, or delta K_R without its 2pi conversion, changes the
  identity being applied. V_m is only one contribution to V; constraint,
  boundary/corner and generator/dressing contributions are not derived
  by this substitution. The free-factorization step cannot be imported
  into a reduced Dirac-bracket realization without its correction.
* The differentiation in (1) holds endpoint d fixed. If endpoint angles
  are separately varied, their explicit contribution includes
  d'([H0,A_d]B_-d-A_d[H0,B_-d])/sqrt(2), as well as any midpoint/window
  variation in the complete insertion. In the parent's fixed-background
  integration variables these displacements can instead be included in
  the full transported rows. They must not be counted in both places.
  Keep the original same-c densities, actual midpoint, relative angle,
  reflected order and fixed-reference/normalization terms.
* The displayed inverse-embedding signs agree with the accepted
  [interior-normal result](holographic_bulk_interior_normal_results_20261015.md)
  for fixed g0 and convergent normal integrals. However, the actual
  geodesic row can place its metric insertion at an angular position
  interlaced with the OTHER scalar endpoint. Equation (1) is an exact
  identity for an already specified ordered product; its A1,B1 notation
  does not prove that such a row is an ordinary independently dressed
  endpoint multiplied by the other endpoint. The parent's warning is
  necessary. Realize the FULL ordering through assignment-review A16,
  including both row derivatives, the scalar-inverse derivative and
  endpoint contacts. No such realization is supplied by (1)--(4) alone.

Thus (3) is the insertion's definite internal matter-vertex contribution,
not the derivative of the complete physical mixed bracket including the
observation operator and its constrained initial algebra. Its imaginary
segments retain preparation/contour placements; they are not a new real
fold interval. The cap leg's existing P term is not inserted again, and
these terms are not simply added to the bare selected D_EL. A common
finite regulator remains necessary; this coefficient check proves no
continuum limit or cancellation of the previously identified fold tail.

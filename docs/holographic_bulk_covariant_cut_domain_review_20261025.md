# Covariant scalar Cauchy transport for the actual charged York mode

2026-10-25, interval 13. Independent bounded review. This file alone is
owned; earlier notes and source definitions are frozen. No numerical
campaign or new scalar model is used.

**Core result.** For a real smooth diffeomorphism family with
`g_epsilon=F_epsilon^*g`, transporting the scalar state AND its full Cauchy
embedding gives an exact conjugacy of complex structures. Its inverse
Cauchy transport cancels the entire local Bogoliubov response, including
both MD7's principal term and MD11's normal-deformation subprincipal
term, not merely their leading symbols. This is a comparison of the
same Gaussian state on covariantly identified solution spaces. It is
not invariance of the Poincare vacuum under a charged boundary
transformation, or a unitary change of the original right factor.

For the actual York vector both normal and spatial pieces enter the
map explicitly below. The remaining physical task is identifying this
map, its boundary state/source transport and its second-order contacts
with the original charged metric/scalar sewing. A renormalized combined
coefficient can be constructed directly; existence of an analytic
interacting free-Fock vacuum is not required.

## 1. Fixed geometry, solution domain and conventions

Use `g=z^-2(-dt^2+dx^2+dz^2)`, `Sigma={t=0}`, future normal
`n=z partial_t`, `gamma=z^-2(dx^2+dz^2)`, and scalar mass
`m_phi^2=-3/4`. The original reflecting condition is the normalizable
Dirichlet branch `phi=z^(3/2) beta+...`; no RT reflecting wall is added.
The original scalar mass and endpoint are recorded in the
[ordered-row review, lines 134--136](holographic_bulk_ordered_geodesic_row_review_20261025.md).

Let `e:Sigma -> M` be an embedding and define the Cauchy map on solutions
of `P_g phi=(Box_g-m_phi^2)phi=0` by

```text
C_(g,e) phi = (q,p) = (e^*phi, sqrt(gamma) e^*(n^a partial_a phi)),
Omega_phi((q1,p1),(q2,p2)) = int d2x (q1 p2-q2 p1).       (CD1)
```

Here p is a coordinate density, not the undensitized normal derivative.
All transposes of data kernels below use this coordinate pairing.
The form is preserved between complete Cauchy slices with the same
reflecting AdS condition and no uncancelled other boundary flux.

The background scalar has the useful exact realization

```text
phi=sqrt(z) u,
(Box_g+3/4)(sqrt(z)u)=z^(5/2) Box_flat u,
u|_(z=0)=0,
(q,p)=(sqrt(z)u, z^(-1/2) partial_t u) on Sigma.           (CD2)
```

Thus take the positive Dirichlet operator
`H=sqrt(-partial_x^2-partial_z^2)_D` on the flat half-plane. The vacuum
one-particle Cauchy norm is proportional to
`||H^(1/2)u||_2^2+||H^(-1/2)partial_t u||_2^2` on its natural
infrared-compatible completion. Smooth reflecting solution data give
a common dense core. There is no claimed positive Lorentzian energy
gap. On this core the symmetrized vacuum covariance is

```text
V_qq=sqrt(z) (2H)^(-1) sqrt(z'),
V_qp=V_pq=0,
V_pp=z^(-1/2) H/2 (z')^(-1/2).                           (CD3)
```

For the nonsymmetrized Wightman covariance add the canonical
`W_qp=+i delta/2`, `W_pq=-i delta/2`. These contacts must not be
dropped when varying or ordering the cut data. CD2 is also the
Lorentzian version of the original flat Dirichlet image covariance
used in [the source-family proof, lines 108--120](holographic_bulk_actual_gaussian_sewing_family_20261025.md).

## 2. Exact spacetime and Cauchy covariance identity

For a real smooth, orientation/time-orientation preserving F close to
the identity, preserving the declared reflecting boundary domain, put
`g_F=F^*g`, `U_F phi=F^*phi`. Naturality of the scalar operator gives

```text
P_(g_F) U_F = U_F P_g,
W_F(X,Y)=W_0(F(X),F(Y)).                                 (CD4)
```

The second equation defines the covariantly transported state. It
does NOT follow merely from the differential equation or Hadamard
condition: the state and boundary preparation must be transported too.

Let E_0 be the reference solution map from complete Sigma data. Holding
the coordinate cut e fixed in the varied metric, its exact data map is

```text
T_F = C_(g_F,e) U_F E_0 = C_(g,F o e) E_0,
V_F = T_F V_0 T_F^T,
J_F = T_F J_0 T_F^(-1).                                 (CD5)
```

The equality of Cauchy maps includes the induced volume density and
future normal, not just evaluation of the field. It uses the fact
that F maps the normal of `(g_F,e)` to that of `(g,F o e)`. The cut
`F o e` must be a complete admissible spacelike Cauchy surface, or the
statement is restricted to a local Cauchy neighborhood and compact
tests. No unrestricted finite flow is asserted for a distributional
mode or for the whole Poincare patch.

Alternatively move the material cut by `e_F=F^(-1) o e`; then
`C_(g_F,e_F)U_F=C_(g,e)` exactly. Equivalently inverse transport of
the fixed-cut data gives

```text
T_F^(-1) V_F T_F^(-T)=V_0,
T_F^(-1) J_F T_F=J_0.                                   (CD6)
```

These are distributional identities on the Cauchy test core and
identities of the corresponding completed one-particle spaces. They
do not require T_F to have a unitary implementer in the OLD fixed-data
Fock representation. Between the differently identified Gaussian
spaces the positive-frequency subspaces are mapped exactly.

For `T_epsilon=1+epsilon B+...`, CD5--6 imply

```text
delta V_action = B V_0+V_0 B^T,
delta J_action = [B,J_0],
delta J_covariantly_identified = delta J_action+[J_0,B]=0. (CD7)
```

Here "action" means the response with the CD4 state and boundary
data, not an arbitrary action perturbation with state faces held
fixed. This qualification is essential for the original charged mode.

## 3. Explicit normal/conormal response; no omitted normal deformation

For a fixed embedding and general metric variation h, set
`h_nn=h_ab n^a n^b`, `h_ni=h_ab n^a e_i^b`. Direct differentiation of
normalization and orthogonality gives

```text
delta n^a=(h_nn/2)n^a-h_n^i e_i^a,
delta sqrt(gamma)=(tr_gamma h/2)sqrt(gamma),
delta(sqrt(gamma) n^a partial_a)
 =sqrt(gamma)[(tr_gamma h+h_nn)n^a partial_a/2
                                      -h_n^i D_i].       (CD8)
```

Consequently every qq/qp/pp kernel is obtained by differentiating
`W_F` in CD4 and applying CD8 at every momentum endpoint. Omitting
either volume variation or the tangential tilt of n changes the
subprincipal term. Derivatives of the Wightman contact in CD3 remain.

Write `zeta=N_zeta n+xi`, so `N_zeta=zeta^t/z`. Evaluation of the
same reference solution on the deformed surface, using its KG
equation, gives the exact infinitesimal map on the reference core:

```text
(B_zeta q) = xi^i D_i q + N_zeta p/sqrt(gamma),
(B_zeta p) = partial_i(xi^i p)
       +sqrt(gamma)[D_i(N_zeta D^i q)-N_zeta m_phi^2 q].  (CD9)
```

One can derive its second line either directly from CD8 plus
`delta phi=Lie_zeta phi`, or by differentiating the embedded normal
derivative. In the direct derivation the derivatives of zeta normal
to Sigma cancel against the normal/volume variation. Only the
deformation's N_zeta and xi on Sigma survive. The term `D N_zeta.Dq`
is indispensable. The scalar equation, rather than a choice of
instantaneous spatial vacuum, fixes this response.

In the actual coordinates CD9 becomes

```text
B_zeta (q,p) = (
 xi^x partial_x q+xi^z partial_z q+z^2 N_zeta p,
 partial_x(N_zeta partial_x q)+partial_z(N_zeta partial_z q)
       +3N_zeta q/(4z^2)+partial_x(xi^x p)+partial_z(xi^z p)). (CD10)
```

The mass sign is positive in the last displayed q term because the
fixed mass squared is -3/4. At `zeta=partial_t`, `N_zeta=1/z`,
CD10 reduces to the original KG evolution of `(q,p)`, an immediate
sign/conormal check.

For completeness this specifies the Gaussian matrix response without
using a symbol approximation. Set
`A=xi.D`, `C=N_zeta/sqrt(gamma)`,
`D=sqrt(gamma)[D_i(N_zeta D^i)-N_zeta m_phi^2]`, and
`E p=partial_i(xi^i p)`, so `B=[[A,C],[D,E]]`.
At the time-reflection-symmetric vacuum CD3 the symmetric blocks obey

```text
delta V_qq=A V_qq+V_qq A^T,
delta V_qp=C V_pp+V_qq D^T,
delta V_pp=E V_pp+V_pp E^T,
delta V_pq=(delta V_qp)^T.                               (CD10a)
```

The nonuniform normal deformation is in the cross block, which is
lost by comparing only equal-time field precision or only spatial
metrics. For a pure time translation `N_zeta=1/z`, `C=z` and
`D=-z^(-1/2)H^2 z^(-1/2)`; CD3 makes `C V_pp+V_qq D^T=0`, as
stationarity requires. For nonuniform N this cross block generally
does not vanish in the fixed basis. CD6 cancels it by the full inverse
data transport, with the original antisymmetric CCR contacts fixed
by symplecticity.

## 4. Substitution of the original York vector and cancellation decision

For the [actual Y1 vector, lines 23--49](holographic_bulk_initial_york_source_pairing_20261025.md),
at t=0 put `f=f_E exp(iEx)` and `r=Ez`. Then

```text
N_Y=f exp(-r)(1+r)/(2z),
xi_Y^x=f exp(-r)(1+r+r^2)/2,
xi_Y^z=i r f exp(-r)(1+r)/2.                             (CD11)
```

Insert these three functions in CD10; this specifies the entire
Cauchy generator for each actual mode, including the normal part.
A vanishing `h_Y,tt` is not a vanishing normal displacement N_Y.
A complex plane mode is a linearized test direction; real smooth
wavepackets and their conjugates define real diffeomorphisms. The
original normalization `|f_E|^2=2kappa E^-3` is unchanged.

CD7 with CD9--11 proves cancellation of the complete response, hence
of MD7 AND MD11, when the identification is CD5. In particular the
normal-normal, normal-tangential and density terms are not replaced
by a spatial Jacobian approximation. There is no leftover order-minus-one
Bogoliubov symbol on this covariantly identified complete scalar
Gaussian problem. This is stronger than assuming that a leading
symbol cancellation improves its remainder.

The instantaneous complex structure obtained by diagonalizing only
the spatial metric on a tilted slice need not equal CD5. A calculation
with that replacement cannot test this identity. Conversely CD7
does not set the actual gravitational response to zero: it locates
which part is a change of Cauchy/state identification and what must
be retained at the original faces.

The relation `k_Y=i q_Y/2` refers to the positive-frequency complex
basis, not a constraint relating independent real gravitational
position and momentum. The full zeta depends on both: its normal
component is fixed by the initial extrinsic-curvature datum and its
spatial component by the initial spatial metric datum. Thus a quantum
version of this scalar transport generally shifts BOTH gravitational
canonical variables. CD5 cannot be implemented as a scalar-only
right-factor relabelling by using the complex-mode relation as a
real phase-space constraint. The parent supplies that canonical
extension and its surface terms separately.

## 5. Boundary domain, original sources and the remaining cut identification

The asymptotic vector has `zeta^u=f(u)`, `zeta^v=O(z^2)` and
`zeta^z=z f'(u)/2+O(z^3)` for `u=t+x`. Therefore on a normalizable
scalar,

```text
Lie_zeta (z^(3/2) beta(u,v)+...) 
 =z^(3/2)[f partial_u beta+(3/4)f' beta]+... .            (CD12)
```

No nonnormalizable z^(1/2) term is generated. The reflected chirality
has the corresponding v formula. Smooth boundary conformal
diffeomorphisms with their PBH normal part preserve the reflecting
branch; the boundary coefficient transforms rather than being held
constant. They are charged asymptotic transformations, not a proof
of state invariance or a proper gauge direction of the right region.

Although `N_Y` itself grows like `f/(2z)`, its conormal action does
not violate this branch. On the smooth Dirichlet core
`q=z^(3/2) beta+O(z^(7/2))`, the potentially singular leading terms in
the normal part of CD10 cancel:

```text
partial_z[(f/(2z)) partial_z(z^(3/2)beta)]
       +3(f/(2z)) z^(3/2)beta/(4z^2)
 =(-3f/8+3f/8) z^(-3/2)beta + O(z^(1/2)).              (CD12a)
```

The x derivatives and subleading York terms also start at the
admissible `p=O(z^(1/2))` order. The two leading terms must not be
estimated independently. This concrete conormal cancellation uses
the original mass and normalizable exponent, not a new boundary
condition or an assumed bounded lapse deformation.

For a smooth packet of compact E support away from zero, Y1 is smooth,
has this boundary behavior and decays radially. Its sufficiently small
real flow supplies the preceding local Cauchy proof and, when it
preserves a complete admissible cut, the full-slice proof. Finite
flow completeness for arbitrary packets is not inferred merely from
the L2 norm of their metric modes.

The original source and its fixed reference are exactly
`O_c=ell_c phi`, `Q_c=(O_c^2-C0_cc)/sqrt(2)`, with the original
heat/cap/radial weights. Under the comparison above define

```text
ell_tilde_c(epsilon)=ell_c[g_epsilon] U_epsilon,
delta ell_tilde_c=delta ell_c+ell_c Lie_zeta.              (CD13)
```

This is an explicit residual source row on the reference solution
space. The first summand is the declared inverse-geodesic row
[G1, lines 30--46](holographic_bulk_ordered_geodesic_row_review_20261025.md),
with its full radial path; the second is endpoint transport. They
must be combined once, with the same c at both original endpoints.
The Q variation is the ordered sum of its two varied rows divided
by sqrt(2), and `delta C0_cc=0`. Proper diffeomorphisms fixing the
anchors can give cancellation by covariance; the charged Y vector
also transports the boundary anchor/conformal frame. Fixed original
source labels therefore do not imply `delta ell_tilde_c=0`.

For this actual mode the residual can be evaluated without a new
source construction. Write the G1 displacement as eta[h], and let
`c(X)=lim_(z->0) zeta^z/z`. Substituting a full Lie derivative in G1
and performing its radial integrals gives

```text
eta^z[Lie_zeta g](r,X)=-zeta^z(r,X)+r c(X),
eta^i[Lie_zeta g](r,X)=-zeta^i(r,X)+zeta^i(0,X)
                                           -(r^2/2) partial^i c(X).
                                                               (CD13a)
```

Here the boundary index is raised with the declared boundary metric:
Euclidean on the cap, Lorentzian for the real Cauchy calculation.
For example `s h_zz=2 partial_s(zeta^z/s)`. Integration by parts in
the third G1 term produces `-r^2 partial^i c/2` and cancels the
integral of `partial^i zeta^z` from the second term. Thus no lower
endpoint was discarded and no condition `w(0)=0` was used.

For Y1, `c=f'/2`, and its boundary tangential vector is `(f/2,f/2)`.
The right side added to zeta is exactly the ORIGINAL PBH extension:

```text
eta[h_Y]=zeta_PBH-zeta_Y,
delta ell_tilde_c phi = ell_c Lie_(zeta_PBH) phi,
delta Q_tilde_c = [(ell_c Lie_(zeta_PBH)phi) O_c
                         +O_c (ell_c Lie_(zeta_PBH)phi)]/sqrt(2).
                                                               (CD13b)
```

This identity is first derived for smooth modes with the declared
anchor data. On the Euclidean contour it is continued only where
the corresponding bank mode and original ordered smearing exist.
It is not an out-of-strip Wightman product. The integrals in ell_c
still run over the ORIGINAL finite radial weight, heat/cap function
and same center. CD13b cancels the extension-dependent part exactly,
but exposes a nonzero charged anchor/conformal response. Integrating
it by parts to move derivatives onto the source must retain the
original radial endpoints, cap/heat derivatives and source labels.
It is not permission to change that source. The PBH representative's
large-z behavior is harmless in this identity's finite source-radius
integral; it does not reinstate PBH as a normalizable bulk mode.

This comparison is not an instruction to change the original source,
heat time, cap or finite radial support. It expresses any remaining
source/frame response in the original variables. Both endpoint angles
and the interlaced path insertion keep their original positive-contour
placement. No standalone imaginary-shifted midpoint operator or
extra preparation tensor is introduced.

On the complete cut the symplectic identity uses matched reflecting
outer conditions. On the right disk `r: x^2+z^2<a^2`, `a=tan(pi/8)`,
the York vector generally moves its RT boundary and its normal time
embedding. CD5 maps the algebra of that MOVED region to the original
one; it is not an automorphism of the fixed original right algebra.
The scalar symplectic flux through the swept RT face and the original
transmission/gluing data are retained. No RT Dirichlet condition is
available to set them to zero. In the gravitational problem the
action's boundary/frame/area-boost terms remain as well.

## 6. Mixed derivatives: the nonlinear metric and source contacts remain

For an actual smooth two-parameter diffeomorphism family all of CD4--6
hold at finite parameters. Hence every mixed derivative of the
covariantly identified complex structure vanishes as well. This
cancels full subprincipal terms without a symbol expansion, but
includes the SECOND metric and embedding jets of that family.

For example take the pullback family
`U_(a,b)=exp(a Lie_(zeta_A)+b Lie_(zeta_B))`. At zero its mixed metric
jet is

```text
g_AB^cov=(Lie_A Lie_B+Lie_B Lie_A)g/2,
U_AB^cov=(Lie_A Lie_B+Lie_B Lie_A)/2,
(ell_tilde_c)_AB=ell_c,AB+ell_c,A Lie_B+ell_c,B Lie_A
                                               +ell_c U_AB^cov. (CD14)
```

Field dependence of the vectors adds its specified derivative to
these jets. In particular the physical perturbative parametrization
`g+a h_A+b h_B` can have `g_AB=0` even when both linear directions
are pure gauge. It is not the same finite diffeomorphism family.
For any differentiable background functional the chain rule contains

```text
partial_A partial_B F[g_(a,b)]|_0
 =D^2 F[g](h_A,h_B)+D F[g](g_AB^cov),                    (CD15)
```

as well as its state/source/basis derivatives if they are arguments.
The second term is an explicit nonlinear/contact contribution, not
an optional subtraction. Its action counterpart, the mixed rows,
normalization and the original ordered seagull/contact terms must
be placed once on the same contour. CD6 therefore does NOT prove
that the original order-G coefficient or its isolated fold vanishes.
It proves the covariant identity which the SUM must respect.

## 7. Actual source-packet limits and renormalized coincidence limits

Use the existing actual I/GI proof, not a new energy estimate:
[modular review S6--S10, lines 503--574](holographic_bulk_boundary_mode_modular_review_20261024.md).
For a packet with the original normalization its boundary vector
coefficient is proportional to `E^(-3/2)b(E)`. Consequently

```text
b=I:  f_hat=O(1) at zero, O(E^-5) at infinity;
b=GI: f_hat=O(1+|log E|) at zero, O(E^-4) at infinity.
                                                               (CD16)
```

Thus f belongs to the ordinary boundary H^s space for `s<9/2`
for I and `s<7/2` for GI. Smooth compact-energy approximations
converge in those spaces. In one boundary dimension this controls
C^3 boundary convergence for I and C^2 for GI, by taking s above
7/2 and 5/2 respectively. At every compact set with z>0 the York
radial exponential gives smooth convergence of every fixed spacetime
derivative; the infrared bounds in CD16 suffice there as well.
These conclusions concern the actual smeared I/GI directions, not
the unsmeared point metric covariance or arbitrary L2 packets.

It follows that the infinitesimal identities CD8--13 pass to these
packets on compact interior Cauchy tests. Wightman restriction to a
smooth spacelike embedding is well-defined: the conormal covectors
are timelike whereas its characteristic wavefront covectors are
null. Differentiating the embedding or taking normal derivatives
does not change that transversality. This proves the covariance
identities as distributions on the compact Cauchy test core; it
does not restrict their singular diagonal to a point.

The original scalar Dirichlet domain is preserved by CD12. The
initial metric and proper-vector Sobolev limits already proved in
[Y5--Y6, lines 100--143](holographic_bulk_initial_york_source_pairing_20261025.md)
can still be used for their declared geometric traces. They are
not an operator-valued scalar stress trace theorem at RT. Neither
CD16 nor that metric trace theorem proves uniform control of
mixed coincident scalar stress/metric contractions at the RT or
AdS corner. A complete global flow for the limiting packet is also
unnecessary for the compact infinitesimal statement just proved.

There is a sharp distinction even on a compact RT arc away from
its endpoints. Restriction to the two-dimensional Cauchy surface
above is transverse; further restriction of a scalar vacuum field
to a one-dimensional spatial curve generally is not. From CD2,
the direct equal-time covariance has local singularity
`sqrt(zz')/(4pi |(x,z)-(x',z')|)`. On the RT curve, with proper
arclength s, this becomes

```text
W_RT(s,s') ~ 1/(4pi |s-s'|).                            (CD17)
```

The image contribution is smooth on that interior arc. A nonzero
smooth curve test therefore has a logarithmically divergent vacuum
variance under a shrinking transverse smearing. Equivalently the
curve conormal bundle contains characteristic null covectors, so
the Cauchy restriction argument cannot simply be repeated there.
Thus an ordinary scalar operator trace on a sharp RT curve is NOT
provided by the Gaussian identity; stress traces require still more
care. CD17 does not rule out the original renormalized combined
RT/interface coefficient. It specifies why a common transverse
regulator and the prescribed contact cancellations, or a direct
renormalized distributional extension, must precede that limit.
It is unrelated to the already proved geometric metric trace bounds.

A covariant scalar point-splitting prescription, if it is the one
used in the original action, transports its local subtraction
parametrix by the same F. The difference `W-H_local` then obeys
the same pullback identity, and its prescribed Wick derivatives
transform covariantly. This is a way to implement the cancellation
at the distributional/coefficient level rather than estimate two
nonexistent separate vacuum vectors. It does not choose or prove
the original extension of multiple ordered vertices at coincident
points, boundary counterterms, or joint corner distributions.

In particular linearity permits the identically canceled local
distribution to be set to zero BEFORE a metric contraction. It
does not permit contracting the two separate singular terms with
the quantum metric covariance and subtracting infinities. The
uncanceled CD13b source response, CD14--15 contacts, reference
responses and RT/AdS contributions still need the common original
action's renormalized combined limit. A locally covariant classical
identity is not by itself a construction of that limit or of the
joint right-algebra projection.

## 8. Final feasibility decision

The continuum scalar covariance identity establishes that the
fixed-basis UV tests are not invariant obstructions for this locally
pure-gauge metric sector. It supplies a full normal/spatial basis
transport, not merely a leading-symbol proposal. It does not by
itself identify the original quantum charged/scalar right sewing,
its source tags or its renormalized order-G coefficient.

The next required comparison is the original action, state faces,
geodesic rows and cut contacts against CD5/CD13, retaining the joint
metric-scalar canonical change and the RT/AdS terms. A direct limit
of their assembled renormalized coefficient is a faithful alternative
to any Hilbert-vector estimate. No normal analytic interacting
vacuum family in free Fock space is demanded.

**Accepted:** exact full scalar normal/conormal transport cancels the
principal AND subprincipal fixed-basis obstruction for the same
covariantly transported Gaussian state; the actual York substitution
and its original geodesic-row residual are explicit. No separate
scalar free-Fock implementability assumption is needed.

**Not established:** equality of that transport with the original
charged quantum right sewing, or existence/value of the full
renormalized selected order-G coefficient. The remaining requirements
are the concrete boundary-state/anchor term CD13b, the mixed jets
CD14--15, the parent quantum phase-space/interface transport and
their common original-action contact limit. This is a bounded
positive cancellation result and a precise remaining identification,
not a declaration of physical failure or of task completion for
the larger research goal.

## 9. Audit receipt

Analytic checks performed: the KG/conformal reduction CD2; the
normalization and tangential-tilt signs in CD8; reduction of CD10 to
time translation; the zero cross-covariance response for that
translation in CD10a; explicit radial integration of G1 giving
CD13a--b; and the normalizable conormal cancellation CD12a.
No algebra campaign or earlier I/GI proof was rerun.

Frozen inputs read in the stated scope, SHA256 checked at closeout:

```text
holographic_bulk_assembled_metric_domain_review_20261025.md
30b97b06fe12493aad5c3562aeab1ef4a253e635a47052ec7085a7ebaaa165fa
holographic_bulk_initial_york_source_pairing_20261025.md
8715cf69e28ebd82295b33c0a47025002e09b4f82b940e82df8e17fe2f435f09
holographic_bulk_ordered_geodesic_row_review_20261025.md
1ea56bf05733c1af5fe9a6ea693312f7277d660dd8bbd8cddc6ad86ab365a18a
holographic_bulk_boundary_mode_modular_review_20261024.md
1e73bbec4ee949dc058be6710400747bfbb90d4f9cf4631731e628457208329f
holographic_bulk_actual_gaussian_sewing_family_20261025.md
a8b4bc80b4919e93590787b797440ea23636b155b27bd71edc4f052332901114
```

The concurrently drafted cut-transport/resource review was consulted
only for its CT1--3 scope and retained right-face flux; its subsequent
additions and final resource decision are not audited here. No frozen
input was edited. This bounded review is complete.

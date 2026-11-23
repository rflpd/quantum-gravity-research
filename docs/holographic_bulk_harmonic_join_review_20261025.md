# Harmonic action, RT joint and artificial-cut gluing

2026-10-25, interval 6. Final bounded analytic review; only this file
is owned. The face/ghost and contour dictionary is complete within the
fixed-face quadratic domain stated below. No numerical campaign or
agents. The original scalar, finite-collar source, ordering and
interval a=tan(pi/8) are unchanged.

The central results are the exact minimal-to-covariant improvement
(J6), the covariant-to-ADM face conversion (J10), and their combination
with the area/boost corner in (J12). These are distinct polarizations,
not three edge terms to add indiscriminately. A precise local
boundary-condition obstruction is (J5). The physical Lorentzian
state/kernel and actual-source residual remain the parent's separate
tasks; this note does not infer either from a corner coefficient.

## 1. Action and oriented geometry

Use kappa=8piG, signature (-++), K_ij=(dot gamma_ij-Lie_beta gamma_ij)/(2N),
and the project's ordered current omega_P=delta_2 theta[delta_1]
-delta_1 theta[delta_2]. Bilinear variations use commuting tangent
extensions at the background; field-dependent generators require the
corresponding commutator/charge correction. The starting points are the
[old EH/GHY time-join action](holographic_bulk_time_join_action_argument_20261014.md),
[harmonic action review](holographic_bulk_cut_reduction_review_20261025.md),
H1--H3 and H26--H27, and
[momentum/ADM review](holographic_bulk_momentum_cut_review_20261025.md).
The latter's boundary and corner qualifications are not superseded by
the following free/quadratic calculation.

On t=0 in Poincare AdS3, the original RT curve and a unit frame are

```
x=a tanh u, z=a sech u,                   a=tan(pi/8),
e=-(zx/a) partial_z+(z^2/a) partial_x,
n=z partial_t,
m=(z^2/a) partial_z+(zx/a) partial_x.
```

Here e is unit tangent, n future timelike, and m points out of the
right disk r={x^2+z^2<a^2} into its complement. The induced length
density is A0=1 in coordinate u. Reverse m for the complement.
Use epsilon=z^-3 dt wedge dz wedge dx, so epsilon(n,m,e)=+1;
e is the Stokes-induced RT tangent of the disk. In the project's
separately positive cross-section notation boundary r=B-X, X has
tangent -e. A scalar joint action uses the positive length density;
do not reverse it again after reversing its boost orientation.
Both normal extrinsic curvatures of this background geodesic vanish.
Keep the endpoint regulator where it meets the physical AdS boundary.

Regulate a factorization by a nonnull timelike seam through the curve.
Let s be its outward spacelike unit normal and define

```
eta=asinh(n.s),   s=cosh(eta)m-sinh(eta)n.
```

At the future end of a Lorentzian region, the oriented EH/GHY joint is

```
S_J=+(1/kappa) integral_X A eta du.                        (J1)
```

The past-end sign is opposite when n continues to denote the future
normal. Equivalently the future sign follows from
eta=log|(n+m).s|. This convention is the mixed spacelike/timelike
joint rule of [Lehner et al., Appendix C, C4](https://arxiv.org/pdf/1609.00207),
with their action divided by 16piG. It prevents use of an unsigned
boost formula at every face. Changing the definition of the boost
reverses its displayed signs, not the magnitude 1/kappa.

The corner variation of EH plus its smooth GHY faces contains
-A delta eta/kappa at this future joint. Adding (J1) cancels it and
leaves eta delta A/kappa. Thus its canonical pair in this polarization
is A and p_A=eta/kappa, rather than two separately fixed configuration
variables. This is also the area/boost structure discussed in
[Takayanagi--Tamaoka, section 2.2](https://arxiv.org/pdf/1912.01636);
the signs here follow the explicitly oriented convention above.

## 2. Quadratic joint, not an unspecified edge constant

Use independent corner coordinates A=A0+epsilon a1 and
eta=epsilon b1 about the orthogonal joint. The actual quadratic
coefficient, with S=S0+epsilon S1+epsilon^2 S2+..., is

```
S_J,2=(1/kappa) integral_X a1 b1 du,
delta_1 delta_2 S_J=(1/kappa) integral_X(a1 b2+a2 b1)du.     (J2)
```

There is no extra half in the first line. In raw metric/embedding
variables the nonlinear corner coordinates have to be expanded too:
S_J,2=(1/kappa) integral(A1 eta1+A0 eta2/2) at eta0=0,
where eta2 is the second derivative along the chosen metric path.
Dropping it is not the same polarization as (J2).

For example, hold two initially orthogonal coordinate faces and their
intersection fixed, choose a background orthonormal frame (n,m,e),
and put g(epsilon)=g0+epsilon h. Directly normalizing the two face
normals gives

```
A1=h_ee/2,
eta1=-h_nm,
eta2=-(h_nn-h_mm)h_nm+2h_ne h_me,
S_J,2=(1/kappa) integral_X
       [h_ne h_me-(h_nm/2)(h_ee+h_nn-h_mm)]du.             (J3)
```

This is a coordinate-face example, not a prescription to freeze the
physical RT embedding under gauge transformations. For an embedding
variation chi, the pulled-back metric variation is h+Lie_chi g and
A1=h_ee/2+partial_u chi_parallel on this geodesic. Normal embedding
and normal-frame changes also enter eta. The full edge phase space
must transform those data with the bulk field.

The corner part of the ordered symplectic form at the future joint is

```
Omega_J(delta1,delta2)
 =(1/kappa) integral_X(a1 b2-a2 b1)du.                    (J4)
```

It is not generated by antisymmetrizing the Hessian of S_J alone,
which is zero. It follows from the total boundary potential after
the GHY angle variation has been canceled. Extremizing the isolated
term A eta in both variables would incorrectly demand zero area.

## 3. A local boundary-condition obstruction

Consider the commonly proposed Euclidean conditions on a finite face:
fixed induced metric h_ij|=0 and F_mu(h)|=0, where
F_mu=partial^nu h_mu nu-(1/2)partial_mu h. Curvature and the joint
are lower-order for the following boundary-symbol test. In a flat
half-space r>=0 take nonzero tangential frequency zeta and

```
h_mu nu=a_mu nu exp(i zeta.y-|zeta| r),
a_ij=0,  a_rr=b,  a_ri=-i zeta_i b/(2|zeta|).
```

For every b these solve the homogeneous principal harmonic field
equation and both F_i=0 and F_r=0 at the boundary:

```
F_i=-|zeta|a_ri-(i/2)zeta_i b=0,
F_r=-|zeta|b/2+i zeta^i a_ri=0.                           (J5)
```

They decay into the cap at arbitrarily large |zeta|. Consequently
these conditions fail the elliptic complementing test; they cannot
be asserted to define the ordinary strongly elliptic Dirichlet
segment inverse in H26. This is the known gravity obstruction,
not a new anomaly; see [Witten, section 3.2, 3.28--3.31](https://arxiv.org/pdf/1805.11559)
and [Avramidi--Esposito](https://arxiv.org/pdf/hep-th/9708163).
An RT joint term localized at the edge cannot repair a failure already
present on an open patch of a smooth face.

For an artificial interface, the appropriate alternative to two
independently imposed reflecting boundary problems is transmission:
match the fields and integrate shared traces, with the complete
action conormal momenta balancing. Sections 6--8 give that face/ghost
dictionary and the additive corner reference explicitly.

## 4. Exact improvement of the parent's minimal harmonic current

This section answers the additional interval-6 request. Define
S h=h-g tr(h)/2 and P=-Box-2+2g tr, so E_H=SP/2. The first-derivative
bulk P action has potential and ordered vector current

```
theta_P^a(h;delta h)=-(1/(4kappa)) (S nabla^a h):delta h,
omega_P,min^a(h1,h2)
 =[h2:S nabla^a h1-h1:S nabla^a h2]/(4kappa).
```

The label P,min denotes this particular potential, not a redefinition
of the project's ordering convention. Let omega_H,cov=omega_EH+omega_gf
with the complete EH potential varied before imposing gauge conditions.
Then the exact off-shell quadratic identity is

```
omega_H,cov^a=omega_P,min^a+nabla_b E^ab,
E^ab=[h2^a_c h1^bc-h1^a_c h2^bc]/(2kappa)=-E^ba,
Upsilon=(1/2) E^ab epsilon_ab,
epsilon_ab=i_(partial_b)i_(partial_a)epsilon,
omega_H,cov=omega_P,min+d Upsilon.                        (J6)
```

No field equation, TT assumption or F=0 assumption is needed. To verify
the coefficient directly, vary
theta_EH^a=(nabla_b h^ab-nabla^a h)/(2kappa), including the volume form,
both inverse metrics and the connection, and add harmonic H3. Apart
from the minimal current, the surviving terms are

```
(1/(2kappa)) [
 h1^bc nabla_b h2^a_c-h2^bc nabla_b h1^a_c
 +h2^ab nabla^c h1_bc-h1^ab nabla^c h2_bc],
```

which are precisely nabla_b E^ab. The trace-gradient contributions
cancel except for the -1/2 trace reversal already in omega_P,min.
In particular this coefficient is 1/(2kappa) in E, not 1/(4kappa).
The latter appears only after the extra 1/2 in the two-index form
Upsilon. Also d(Upsilon)=(nabla_b E^ab)epsilon_a with these contraction
orders, fixing the spacetime sign.

On any finite region of the initial slice,

```
Omega_H,cov,r=Omega_P,min,r+integral_boundary_r Upsilon.    (J7)
```

In the project's positive-cross-section notation boundary r=B-X,
the last term is integral_B Upsilon-integral_X Upsilon. In the explicit
RT frame of section 1, e is instead the outward-Stokes-induced tangent
on the disk boundary. Its local density is

```
Upsilon(e)=(1/(2kappa)) {
 h1_nm(h2_nn+h2_mm)-h2_nm(h1_nn+h1_mm)
 +h1_ne h2_me-h2_ne h1_me }.                              (J8)
```

Use the opposite sign if the separately positive X tangent is -e.
The fields are the actual two ordered tensor legs, not conjugate
positive norms. Temporal and normal components are indispensable.

Thus the parent's normal jump 4kappa S^-1 delta normalizes the P,min
cut. It does not by itself normalize the finite-region EH+gf cut
without (J7). On a whole slice the improvement can vanish under a
proved outer-face condition; no such statement follows at RT.
The area/boost corner polarization is an additional action-boundary
issue, addressed next, rather than permission to omit Upsilon.

## 5. GHY face improvement and the action's finite-cut form

There is a second, distinct improvement when passing from the covariant
EH potential to the Dirichlet face polarization. Write all forms first
at a future spacelike cap, with its outward boundary tangent e as above.
For fixed face embeddings, direct variation of the future GHY term gives

```
Theta_EH,Sigma-delta[(1/kappa) integral_Sigma sqrt(gamma) K]
 =integral_Sigma pi^ij delta gamma_ij+integral_boundary_Sigma beta_Sigma,
pi^ij=sqrt(gamma)(K^ij-K gamma^ij)/(2kappa),
beta_Sigma[h]=A h(n,m)/(2kappa)=-A m.delta n/(2kappa).      (J9)
```

Here K uses the future n. The sign of the GHY term in (J9) is the
Lorentzian spacelike-face sign, not the timelike-wall sign. One local
derivation uses Gaussian normal coordinates at the cap, h_tt=h_nn,
h_ti the mixed perturbation, s_ij=delta gamma_ij and s=gamma^ij s_ij:

```
Theta_EH density=sqrt(gamma)/(2kappa)
                 [dot s-D_i h_t^i+K^ij s_ij+K h_tt],
delta K=dot s/2+K h_tt/2-D_i h_t^i,
delta(sqrt(gamma)K)=sqrt(gamma)
                   [dot s/2+K h_tt/2-D_i h_t^i+K s/2].
```

Subtracting leaves pi^ij s_ij and the divergence
sqrt(gamma)D_i h_t^i/(2kappa), which integrates to (J9). This also
fixes its factor of two. It is a face identity; setting K=0 before
variation would lose its canonical momentum.

Define the ordered field-space curvature, in the same order as the
project's omega,

```
B_Sigma(1,2)=delta_2 beta_Sigma[h1]-delta_1 beta_Sigma[h2],
Omega_EH,cov,r=Omega_ADM,r+integral_boundary_r B_Sigma.     (J10)
```

For the fixed initially orthogonal coordinate faces used in (J3), the
RT density is particularly explicit:

```
B_Sigma(e;1,2)=A0/(4kappa) {
 h1_nm(h2_ee+h2_nn+h2_mm)
-h2_nm(h1_ee+h1_nn+h1_mm) }.                             (J11)
```

For example delta n=(h_nn/2)n-h_nm m-h_ne e and
delta m=-(h_mm/2)m-h_me e. Together with delta A=A h_ee/2
these give (J11); the ne/me cross terms cancel. This is the field-space
curvature of beta, not beta evaluated on a commutator of fields.

The timelike wall has its own endpoint covector beta_wall. At the
future joint the two face covectors satisfy
beta_Sigma+beta_wall=-A delta eta/kappa. Adding delta S_J then leaves
Theta_J=eta delta A/kappa. Thus, when the wall contribution is put in
Dirichlet induced-metric polarization and its endpoint is assigned to
the cap, the gravitational-plus-gauge-fixing finite-cut form is

```
Omega_action,H,r
 =Omega_ADM,r+Omega_gf,r+Omega_J
 =Omega_H,cov,r-integral_boundary_r B_Sigma+Omega_J
 =Omega_P,min,r+integral_boundary_r(Upsilon-B_Sigma)+Omega_J. (J12)
```

In (J12), Omega_J is summed over the joints of the specified face;
the physical outer face has its own boundary terms and counterterms.
The RT part, at the orthogonal fixed-face background, is

```
(Upsilon-B_Sigma+omega_J)(e;1,2)=A0/(4kappa) {
 h1_nm(h2_ee+h2_nn+h2_mm)-h2_nm(h1_ee+h1_nn+h1_mm)
+2(h1_ne h2_me-h2_ne h1_me) }.                            (J13)
```

Here omega_J denotes the local density of (J4); A0=1 in u. Equations
(J11)--(J13) are fixed-face component charts. Moving embeddings require
variation of the whole pulled-back action and its domain, including
normal-frame and endpoint terms; substituting h+Lie_chi g in (J13)
alone does not derive the full extended phase space. Equations
(J9)--(J12) fix its fixed-face part. An independently varied relative
frame supplies the independent b_i in (J4), which is then not
constrained to -h_i,nm. No independently moving QES is solved here.

This is the promised distinction between three well-defined choices:
the parent's minimal bulk current, the covariant EH+gf current, and
the EH+GHY+joint Dirichlet face polarization. Adding Omega_J to the
covariant current without the -B_Sigma term double counts the face
contribution. Conversely, if one merely partitions the integral of
the covariant current on a full Sigma, (J7) is the relevant conversion;
there is no newly introduced spacetime wall and no additional joint
action to insert. Formula (J12) concerns the regulated factorization
into spacetime segments with such a wall.

## 6. Harmonic and ghost boundary data

Keep the first-derivative gauge-fixing action from H3,
S_gf=-integral F_a F^a/(4kappa), with the background connection fixed.
At a future cap epsilon_a|_Sigma=-n_a dSigma. Its boundary potential is

```
Theta_gf,Sigma=+(1/(2kappa)) integral_Sigma dSigma
               n_a F_b(h) delta bar h^ab,
Pi_gf^cd=sqrt(gamma)/(2kappa)
          [n^(c F^d)-(n.F)g^cd/2].                       (J14)
```

Parentheses have weight 1/2. This is the coefficient of delta h_cd.
It supplements the ADM momentum on spatial components and supplies
momenta for normal components. Sewing all components with the bare
ADM momentum alone does not sew this harmonic action. At a past cap
the oriented potential changes sign. On a Euclidean cap I_gf=+F_E^2/(4kappa)
has theta_E,gf^a=+F_b delta bar h^ab/(2kappa) with outward Euclidean
measure. The contour weights must then be applied after transporting
the tensor components to common join variables.

The first-derivative F^2 term needs no separate universal Hayward term:
its variation is already a smooth-face flux. Further tangential
integrations by parts may produce edges, which must be kept. This is
a classical quadratic statement, not a claim about quantum corner
counterterms. A minimally coupled scalar contributes its usual
pi_phi=sqrt(gamma) partial_n phi and no classical metric-derivative
joint of its own. The original preparation source and its boundary
variation are retained; they are not replaced by this homogeneous
free-field discussion.

An explicit compatible bulk BRST normalization is useful. Let
R c=2 nabla_(a c_b), M=Box-2 on AdS3 one-forms, and at free order take

```
s h=R c, s c=0, s bar c=B, s B=0,
Psi=(1/(2kappa)) integral bar c^a(F_a+B_a/2),
s Psi=(1/(2kappa)) integral [B.F+B^2/2-bar c.M c].          (J15)
```

Eliminating B=-F reproduces precisely S_gf and
S_gh=-(1/(2kappa)) integral bar c.(Box-2)c. A convenient
first-derivative ghost polarization is

```
S_gh,1=(1/(2kappa)) integral [(nabla_a bar c^b)(nabla^a c_b)
                              +2 bar c^b c_b],
S_gh,1-S_gh=(1/(2kappa)) integral_boundary bar c^b nabla^a c_b epsilon_a,
theta_gh^a=(1/(2kappa))[(delta bar c^b)nabla^a c_b
                       +(nabla^a bar c^b)delta c_b].     (J16)
```

Grassmann order is as printed. The boundary term is part of the
choice, not an integration-by-parts term discarded on a finite cut.
It cancels between matched artificial faces; on a physical face it
requires its chosen boundary condition. B is algebraic and does not
supply another independent normal momentum. The Euclidean ghost
operator is -Box_E+2 with the Wick-related auxiliary-field convention.

The obstruction (J5) is not removed by the following shortcuts:

* Fixing h_ij and taking c=bar c=0 on a fixed face preserves its
  induced metric. After eliminating B, antighost compatibility asks
  for F|=0. But sF=Mc, so c|=0 alone does not imply preservation of
  F|=0 by arbitrary off-shell ghosts. On the spectral domain Mc=lambda c,
  the additional condition follows; this is the usual on-shell/spectral
  interpretation. It still has the nonelliptic principal symbol (J5).
* Full h_ab|=0 is an elliptic auxiliary Dirichlet choice for the minimal
  Laplace-type operator. It is not preserved by c|=0 alone:
  s h_ri|=partial_r c_i and s h_rr|=2 partial_r c_r. Imposing all these
  normal derivatives as additional zero conditions overdetermines the
  ordinary second-order ghost boundary problem. It cannot silently be
  substituted for the physical BRST face problem.

These are local obstructions on the open face, independent of the
source profile or RT radius. They do not refute a globally specified
complete-H3 inverse or its transparent restriction to a subregion.
Conformal-class plus mean-curvature data can change the ellipticity
question, but that is a change of action polarization and boundary
data, not a derivation of the original induced-metric prescription.

## 7. Artificial transmission, physical boundary, and charged boosts

There is a concrete gluing prescription that does not create the
boundary problem (J5): restrict one globally defined regulated
gauge-fixed action and BRST domain to two pieces. Integrate common
traces of h_ab, phi, c and bar c on the artificial interface, after
identifying their tensor/normal frames. Stationarity matches the
complete outward momenta from (J9), (J14), (J16), the matter action
and the corner terms. Equivalently the two outward conormal momenta
sum to zero, with contour weights where necessary. This is a
transmission condition on a pair of segments, not independently
prescribed Dirichlet and Neumann data on each segment.

At tree level it reconstructs the original global quadratic form.
If a Dirichlet interior inverse is used as a computational Schur
factorization, the source and shared gauge traces must still be
integrated and the global Ward identity restored. Such an auxiliary
fixed-trace inverse is not independently a BRST physical wavefunctional.
Existence of the parent's global Lorentzian state and domain is separate
from this local gluing identity.

At the RT corner, the induced length is shared: A_r=A_complement.
For the same future cap, m_complement=-m_r, s_complement=-s_r and
eta_complement=-eta_r. The two Lorentzian joint actions and their
corner symplectic blocks then cancel on smooth globally matched data.
One can fix the common embedding/frame as gauge bookkeeping for the
unsplit calculation. If the pieces are instead treated as covariant
subsystems, keep their embedding/frame edge data and quotient only
the matched diagonal transformations after gluing. At linear order
an embedding field chi transforms as s chi=-c|_X, making the
pulled-back perturbation h+Lie_chi g invariant. A charged transformation
of one piece alone cannot be declared proper gauge in that piece.

Even a vector vanishing at X can have a nonzero normal-frame charge.
In oriented local orthonormal coordinates (T,R,u), take the smooth
normal boost zeta=lambda(u)(R partial_T+T partial_R). At T=R=0,
zeta=0 but the first normal derivative is nonzero. The
[project's Komar convention](holographic_bulk_gauge_source_review_20261004.md),
equation (1), gives

```
Q_zeta,c=-(1/(2kappa))epsilon_abc nabla^a zeta^b,
Q_zeta(e)=lambda A/kappa.                                (J17)
```

Thus zeta|_X=0 is insufficient to make its subregion charge variation
vanish: fixed lambda gives delta Q_zeta=lambda delta A/kappa.
Either the conjugate area variation is genuinely fixed, the relevant
charge vanishes by the chosen domain, or the frame/edge charge is
retained. This is the same normal-boost coefficient as (J4), not an
extra charge to add a second time. A simultaneous diffeomorphism of
the metric, both faces and their frames does not change their geometric
relative angle; an independent relative-frame transformation does.

As a sign check, the original interval's unit modular Killing vector
is minus the displayed boost when R points out of the disk. Its
charge on the separately positive X=-e is +A/kappa; multiplying the
generator by 2pi has coefficient A/(4G). This checks orientation and
normalization, not an evaluation of the original-source entropy.

At the physical AdS boundary one instead retains the prescribed
boundary metric/scalar preparation and the inherited renormalized
action. The leading flat-boundary AdS3 counterterm is
S_ct=-integral sqrt(|q|)/kappa in Lorentzian signature and the opposite
sign in I_E. Any fixed source and endpoint counterterms must accompany
it. Ghost falloffs restrict only the zero-charge asymptotic gauge
transformations; Brown--Henneaux transformations carrying charges
are not thereby quotiented. A mode proper at infinity may still have
(J17) at RT. No strong FG component condition is imposed here in
place of the previously admitted smooth boundary-mode domain.

All RT formulas are at a common finite outer regulator. In particular,
the endpoints at z=epsilon lie at x=+/-sqrt(a^2-epsilon^2).
The embedding contribution integral eta partial_u chi_parallel/kappa
has endpoint term [eta chi_parallel]/kappa and an interior
-integral(partial_u eta)chi_parallel/kappa. Discarding the endpoint
requires a fixed-endpoint condition or its explicit physical boundary
counterpart. No infinite-curve limit is taken without that condition.

## 8. Euclidean angles, reference terms and the original contour weights

For a real Euclidean sector let theta be its interior opening angle
at the joint, with theta=pi at a smooth boundary. The corresponding
action term is

```
I_J,E=(1/kappa) integral_X A(theta-pi),
delta(I_E,EH+GHY)|_corner=-integral_X A delta theta/kappa,
delta I_E,total|_corner=integral_X(theta-pi)delta A/kappa.  (J18)
```

The reference and variation are the convention of
[Takayanagi--Tamaoka, 2.3--2.9](https://arxiv.org/pdf/1912.01636).
They also follow by rounding a Euclidean corner: the integrated
outward extrinsic curvature of the small arc is pi-theta, and the
Euclidean GHY sign is negative. Thus this is a geometric angle,
not a freely assigned branchwise multiple of a bulk contact.

At an orthogonal coordinate-face background theta0=pi/2, write
A=A0+epsilon A1+epsilon^2 A2/2 and similarly for theta. The full
quadratic coefficient is

```
I_J,E,2=(1/kappa) integral_X
       [A1 theta1+A0 theta2/2+(theta0-pi)A2/2].           (J19)
```

In the Euclidean analogue of the fixed-face chart (J3), A0=1 and

```
A1=h_ee/2, A2=-h_ee^2/4,
theta1=-h_nm,
theta2=(h_nn+h_mm)h_nm+2h_ne h_me,
I_J,E,2=(1/kappa) integral_X [h_ne h_me
                 +(h_nm/2)(h_nn+h_mm-h_ee)+pi h_ee^2/16].
```

The last term is present in this raw-metric chart because the
reference angle multiplies a varying length. Calling it a harmless
constant loses a quadratic term. For the same local future joint,
t=-i tau gives h_L,nm=i h_E,nm and h_L,nn=-h_E,nn;
eta_L=i(theta_E-pi/2) for the continued fluctuations. Consequently
I=-iS transports the varying-angle part correctly. It does not
determine the intrinsic reference -pi A/(2kappa) at an orthogonal
Euclidean sector. References and the sector's outward orientation
must be transported along with the contour, not inferred from a
delta-function continuation.

For an artificial decomposition required to reproduce the original
unsplit action, the reference discrepancy is explicit. If m sectors
with angles theta_j sew to an open union with
theta_total=sum_j theta_j, then

```
sum_j I_J,E,j=(1/kappa) integral A(theta_total-m pi),
I_J,E,union=(1/kappa) integral A(theta_total-pi),
I_sew,ref=(m-1)pi integral A/kappa.                       (J20)
```

For a closed smooth normal disk there is no remaining boundary joint;
theta_total=2pi and instead
I_sew,ref=(m pi-2pi) integral A/kappa. For example, splitting one
smooth Euclidean half-cap into two quadrants introduces two raw
corner terms totaling -pi A/kappa; +pi A/kappa restores its unsplit
smooth boundary action. Four quadrants closing a smooth disk require
+2pi A/kappa. These identities fix the action-reference bookkeeping
for artificial gluing. One may place that factor in the sewing
functional or choose equivalent compatible corner references, once.
They do not establish a quantum edge measure, discard a genuine
replica deficit, or add a physical RT tension to the original problem.
If the chosen factorized functional retains the extra area weight,
it is a different prescription until that weight is matched to its
sewing measure.

The free/quadratic replacement for the local gravitational joint
placeholder in H27 is therefore the quadratic expansion of

```
I_C,J=(1/kappa) sum_E integral A(theta-pi)
      -(i/kappa) sum_forward epsilon_t integral A eta
      +(i/kappa) sum_backward epsilon_t integral A eta
      +I_sew,ref,                                       (J21)
epsilon_t=+1 at a future end, -1 at a past end.
```

Each angle is computed from that sector's actual normals and then
transported to the common embedding/frame. At an actual E/L join
the angle is its continued complex value, with the just-described
reference; do not assign all sectors the same real eta. Equation
(J21) uses the original weights I_C=I_E-iS_++iS_- and does not change
the geodesic ordering, or declare Poincare banks to be modular sectors.
Physical outer-boundary corners have their inherited prescription.

In an area polarization an individual sector holds A fixed while
computing its boundary amplitude. Gluing integrates the shared A
once and balances its weighted angle/boost momentum, together with
the other cut momenta. It does not hold both A and its conjugate
angle fixed, nor extremize an isolated A eta while discarding the
GHY variation. After canceling the face angle variation, its local
corner covector is

```
delta I_C|_X = integral_X P_A,C delta A + other face/edge covectors,
P_A,C=(1/kappa)[sum_E(theta-pi)
                 -i sum_forward epsilon_t eta
                 +i sum_backward epsilon_t eta]
       +delta I_sew,ref/delta A.                         (J22)
```

If q_Sigma denotes the raw metric, delta A=(A/2)e^a e^b delta h_ab
at fixed embedding pulls (J22) back to a codimension-two contribution
to its momentum. At quadratic order use the full expansions (J3),
(J19), including the reference and nonlinear-angle terms. If a Schur
map Lambda has already been derived with these joint terms included,
they are not to be added again in H27.

## 9. Qualified result for the original source and remaining datum

The local coefficient and current conversion are fixed. On the
finite regulated original geodesic a=tan(pi/8), (J6)--(J8) convert the
parent's canonically normalized minimal P kernel to the covariant
EH+gf bilinear; (J9)--(J13) further convert to the chosen
EH+GHY+joint Dirichlet face polarization. The area/boost coefficient
is 1/kappa=1/(8piG), with the orientation specified in (J1), not an
adjustable edge constant. Equations (J18)--(J22) give its Euclidean
and contour action counterpart, including the artificial-sewing
reference that would otherwise generate a spurious area term.

These identities apply to the actual two ordered tensor legs produced
by the original finite-collar source, on any smooth regulated domain
where their face traces exist. They impose neither conservation on
each modular restriction nor a TT replacement of the source. A
windowed original-source Ward term can force nonzero F, so (J14) is
retained even when a complete unsplit source has a harmonic response.
Only after specifying those legs, their normal/frame continuation and
the original contour can the displayed edge densities be evaluated.
For distributional limiting legs, the same formulas first require
their common smoothing/trace limit; a product of unsupported sharp
traces is not defined by the local jump coefficient.

There is a precise obstruction to the standard local finite-face
prescription, (J5), and a conditional replacement: transmission of
one globally selected action and BRST domain, with the shared edge
data and weights (J21)--(J22). This does not independently construct
that global Lorentzian state, its physical constraint projection, or
the quantum edge measure. If the parent uses reflecting finite
segment kernels instead, it must supply a different admissible
boundary domain and prove it sews to the original global one;
induced-metric Dirichlet plus F=0 does not establish that claim.

Normal-frame/embedding matching is necessary even with fixed physical
AdS sources. Properness at infinity alone never eliminates the RT
charge (J17). The area/boost block also does not exhaust the edge data
for arbitrary moving embeddings and tangential transformations.
This review fixes its action coefficient and the full fixed-face
current improvement, while leaving the parent's state selection and
the original ordered-geodesic source construction to their assigned
reviews. It makes no claim that the selected full mixed E/L residual
has been calculated, canceled, or shown to fail.

Verification was analytic: full EH-potential variation for (J6),
Gaussian-normal GHY subtraction for (J9), fixed-face normal
normalization through quadratic order, the Euclidean boundary-symbol
mode (J5), and direct normal-boost contraction (J17). Primary sources
fix the action/angle conventions and corroborate the known boundary
obstruction; the explicit conversion and chart expansions are derived
here. No numerical runs, agents, script changes or edits to other
records were performed.

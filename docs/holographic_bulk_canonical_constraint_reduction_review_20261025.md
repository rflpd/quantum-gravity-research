# Canonical ADM constraint elimination with the original source

2026-10-25, interval 10. Core saved early; only this new
review is owned. The scalar, preparation, right restriction, original
charged modes, regulators, and kappa=8piG are unchanged. No numerical
campaign or old check is run. Equations below concern a maximal York
coordinate reduction of the original EH/GHY action; its finite-face
terms are retained, not replaced by a new edge condition.

## 1. Conventions and the explicit bulk saddle

Use signature (-++), gamma=z^-2(dx^2+dz^2), K0=0,
K_ij=(dot gamma_ij-Lie_beta gamma_ij)/(2N), and the original future
canonical momentum pi^ij=sqrt(gamma)(K^ij-gamma^ij K)/(2kappa).
All inner products in this review are bilinear with dSigma, not
Hermitian. Tensor contractions use the background gamma. N denotes
the chosen static AdS Killing lapse, satisfying D_i D_j N=N gamma_ij.
N_P=1/z is the Poincare example used to check the explicit charged
mode. The original unit-rapidity modular lapse is specified in section
9; it is not N_P. Define

```text
A0=-Delta_gamma+2,             G0=A0^-1,
A1=Delta_Hodge,1+2=-D^2+1,    G1=A1^-1,
(Lv)_ij=D_i v_j+D_j v_i-gamma_ij div v,
div L=-A1,                    L^dagger=-2 div.
                                                               (CR1)
```

For the moment use common regulated traces for which integration by
parts has no residual, or display those residuals separately. The
complete-H2 inverses specify particulars, not an RT boundary condition.
Write the maximal York chart, to first order, as

```text
s_ij=q_ij+2psi gamma_ij,   div q=tr q=0,
k_ij=t_ij+(Lv)_ij,        div t=tr t=0,
p^ij=sqrt(gamma)[t+Lv]^ij/(2kappa),   tr p=0.
                                                               (CR2)
```

The field n is the additive lapse perturbation, and beta is the shift
one-form. For a tensor attachment tau set rho=tau_nn, j_i=tau_ni,
sigma=gamma^ij tau_ij. Its Lorentzian half-vertex is

```text
(1/2) integral sqrt(-g) tau^ab h_ab
 =integral dt dSigma[-n rho-beta.j+N psi sigma+(N/2)q:tau_sp].
                                                               (CR3)
```

Thus no additional half belongs in the constraint equations. The
original cap and fold labels and their signs must be inserted in tau
before this formula is used; a connected cap leg is not the negative
action-source response.

Up to the explicitly retained surfaces and the purely charged action,
the quadratic Lorentzian ADM bulk action in this chart is

```text
S_c=integral dt dSigma {
       (2N/ kappa)psi^2+(n/kappa)A0 psi
      -(N/(2kappa))(Lv):(Lv)-(1/kappa)beta.A1 v
      -n rho-beta.j+N psi sigma
      -(N/kappa)t:Lv }
     + the q/v kinetic and q/psi spatial boundary terms.
                                                               (CR4)
```

The last volume term is an explicit charged/constraint coupling;
N cannot be moved through the York projection. In particular the
unweighted orthogonality of TT and longitudinal tensors does not
annihilate t:N Lv.

In the ordering c_s=(psi,n), c_v=(v,beta), the bulk Hessians and
their inverse saddle matrices are

```text
K_s=(1/kappa)[4N,A0; A0,0],
K_s^-1=kappa[0,G0; G0,-4G0 N G0],

M=L^dagger N L,
K_v=(1/kappa)[-M,-A1; -A1,0],
K_v^-1=kappa[0,-G1; -G1,G1 M G1].
                                                               (CR5)
```

These are Lorentzian action Hessians, not positive covariances. A
contour inverse uses the same branch factors as the original action.
Lapse and shift alone have zero quadratic blocks; their partners in
CR5 are indispensable. The displayed inverses are exact algebraic
operator identities on the common domain, with the stated order of
N, G0, G1, and M.

## 2. Source contraction and the induced charged row

For zero charged data define u=G0 rho and w=G1 j. The saddle equations
give psi=kappa u and v=-kappa w. Substitution, rather than a positive
Gaussian argument, gives the following source-dependent action:

```text
S_ind[tau]=integral dt {
   kappa <N sigma,u>+2kappa <u,N u>
   -(kappa/2)<Lw,N Lw> } + retained action surfaces.
                                                               (CR6)
```

For two separately labeled attachments A,B, the mixed coefficient in
this induced action is

```text
partial_A partial_B S_ind
 =kappa integral dt [
       <N sigma_A,u_B>+<N sigma_B,u_A>
      +4<u_A,N u_B>-<Lw_A,N Lw_B>] + surface terms.
                                                               (CR7)
```

Equivalently this is minus the saddle-inverse contraction
l_A K_c^-1 l_B, with l_s=(N sigma,-rho), l_v=(0,-j).
This explicit eliminated contraction has not been assigned a zero or
nonzero continued E/L value. Its time delta, branch placement, endpoint
derivatives and joints must be continued together.

The momentum-Hamiltonian part of the mixed source/charged term is

```text
Delta S_ch[t;tau]=integral dt <N t,L G1 j>.
                                                               (CR8)
```

Its spatial integration by parts has a nonzero N-gradient volume term
and an RT traction term. The q/v kinetic term must accompany it.
Sections 4--6 give the full combination and its EH/GHY face completion.

## 3. Initial canonical reduction already fixed by the constraints

For legs A,B in the same maximal York chart, with particulars
u_a=G0 rho_a and w_a=G1 j_a, the actual canonical data are

```text
s_a=q_a+2kappa u_a gamma,
p_a=sqrt(gamma)t_a/(2kappa)-sqrt(gamma)Lw_a/2.
                                                               (CR9)
```

Using Omega_ADM(A,B)=integral(s_A p_B-s_B p_A), the constraint/constraint
part vanishes pointwise. The complete mixed term on a finite region is

```text
Omega_ADM(A,B)=Omega_TT(A,B)
 -integral_boundary dS m_i(q_A^ij w_B,j-q_B^ij w_A,j).
                                                               (CR10)
```

This follows from div q=tr q=0; it does not require rho_A or rho_B to
vanish. In particular a nonzero cap rho_M must be kept in CR6--7 and
in the geometry/joint data even when the fully integrated modular
density rho_mod is zero. The latter identity is not asserted before
the original modular integrations.

For the right matter projection the actual input is j_R=1_r j, not
the smooth complete-plane geometric extension. Its particular is
w_R=G1(1_r j), with the fixed Hodge RT contacts retained. CR10 is the
proposed RT cross term with its displayed minus sign. Gauge changes,
the EH-to-ADM face conversion, and the area/boost pair remain to be
included before it is identified with the original current or kernel.

## 4. Derivation of the quadratic block and its action faces

The maximal trace condition is imposed after identifying the canonical
constraints. It is not obtained by deleting the lapse variation.
With gamma_new=e^(2psi) gamma_tilde and gamma_tilde=gamma+q, the exact
two-dimensional conformal identity is

```text
sqrt(gamma_new)(R_new+2)
 =sqrt(gamma_tilde)[R_tilde-2 Delta_tilde psi+2 exp(2psi)].
                                                               (CR11)
```

For q=0 its linear and quadratic terms are respectively 2 A0 psi
and 4psi^2. The background lapse equation A0 N=0 removes the linear
interior term. Thus the n/psi entries of CR4--5 follow with precisely
their stated factors. The kinetic Hamiltonian is
N sqrt(gamma)(t+Lv)^2/(2kappa) in the maximal chart. Its minus sign
in the first-order action gives the vector entries and CR8. No
inverse of a lapse-only or shift-only zero block has been used.

This is the quadratic gravity action with its linear metric--scalar
vertices. Before Wick contraction, inserting the original quadratic
scalar stress in CR6 produces the fixed induced quartic scalar
interaction. Inserting the original metric derivative of the source
operator in the same polarized form produces its induced mixed and
second-source contacts. These are derived terms counted once, not new
couplings. Metric seagulls, determinant derivatives and the existing
C2 source ledger are not replaced by this linear-vertex calculation.

At a fixed spatial face the canonical Legendre transform itself gives

```text
-integral p^ij Lie_beta gamma_ij
 =2 integral beta_i D_j p^ji-2 integral_boundary beta_j m_i p^ij,
B_shift=-(1/kappa) integral dt dS beta_j m_i(t+Lv)^ij.
                                                               (CR12)
```

The boundary integral uses the appropriate density conversion in the
first line. In particular its source part after v=-kappa w is
PLUS integral beta_j m_i(Lw)^ij. This is the shift traction from the
original action, not an optional new boundary charge. A nonorthogonal
or moving seam also requires its transported frame/embedding and the
original joint, as below.

For a timelike wall orthogonal to the slicing, the spatial curvature
piece of the Lorentzian EH/GHY action is

```text
S_pot=(1/(2kappa)) integral dt dSigma N(R_gamma+2)
                      +(1/kappa) integral dt dS N k_m.
                                                               (CR13)
```

Here k_m=div_gamma m is the outward spatial curvature. This is the
same convention as the Brown--York energy density -k_m/kappa.
Under a conformal change in two dimensions, dS_new k_new equals
dS_tilde(k_tilde+partial_(m_tilde)psi). Therefore the n/psi form,
including its face, and the q/psi cross term are

```text
S_(psi,n)=(1/kappa) integral dt dSigma
                 [2N psi^2+D n.D psi+2n psi],

B_(n,psi)=(1/kappa) integral dt dS n partial_m psi
                  when the bulk is written as n A0 psi/kappa,

S_(q,psi),bulk=(1/kappa) integral dt dSigma N q^ij D_i D_j psi
 =(1/kappa) integral dt dS
       [N m_i q^ij D_j psi-psi m_i q^ij D_j N],

S_(q,psi),GHY=-(1/kappa) integral dt dS N m_i q^ij D_j psi,
S_(q,psi),total=-(1/kappa) integral dt dS psi m_i q^ij D_j N.
                                                               (CR14)
```

The bulk equality uses div q=tr q=0 and Hess N=N gamma. The GHY
variation follows from delta_q(dS m^i)=-dS m_j q^ji for tracefree q
at a fixed boundary. It cancels the FIRST term in the bulk boundary
formula, not both terms. After psi=kappa u the remaining term is
-integral u q(m,dN), with no extra kappa. The same result follows by
varying the form integral D N.D psi after the first GHY cancellation.

There is a second spatial GHY cross term if the lapse trace varies:
the n/q term. Define the fixed-wall linear curvature row
R_m(q)=delta_q(dS k_m)/dS. It contributes

```text
B_(n,q)=(1/kappa) integral dt dS n R_m(q),
R_m(q)=(1/2)D_m q_mm+k_m q_mm             (q spatial TT),
R_m(q)|RT=(1/2)D_m q_mm=-(1/2)D_e q_me.       (CR14a)
```

The normal frame is extended geodesically for the displayed derivative.
To verify it, use delta m^i=-q^i_j m^j+q_mm m^i/2,
div q=tr q=0, and delta dS=dS q_ee/2. On the geodesic k_m=0;
the second equality then follows from the TT divergence equation.
This row vanishes for a homogeneous zero-trace lapse fluctuation,
but not for a general shared lapse trace. It belongs to the retained
charged/interface block and cannot be erased in the right sewing.

The vector form, with CR12's constraint part included, is likewise

```text
S_(v,beta)=-(1/(2kappa)) integral dt dSigma
                    [N Lv:Lv+L beta:Lv].
                                                               (CR15)
```

This is the symmetric form underlying CR5, since
<beta,A1 v>=<L beta,Lv>/2-integral_boundary beta_j m_i(Lv)^ij.
Using the bulk CR5 and also omitting that last boundary term would
change the Dirichlet action. Outer counterterms and reference pieces
remain those of the original problem; none is added at an artificial
internal interface. Opposite outward normals cancel the matched
spatial faces on sewing.

## 5. Explicit effective charged row, including the kinetic term

The canonical cross term before elimination is
<Lv,dot q>/(2kappa). Substitution gives -<Lw,dot q>/2. Since dot q
is TT on the fixed background chart, it also equals
-integral_boundary m_i w_j dot q^ij. Thus the interior effective
source functional on charged canonical variables (q,t) is

```text
V_eff[q,t;tau]=integral dt {
       (1/2)<N q,tau_sp>+<N t,Lw>-(1/2)<dot q,Lw> }
       -integral dt dS u q(m,dN)
       +integral dt dS beta_j m_i(Lw)^ij
       +(1/kappa) integral dt dS n R_m(q)
       + the n/psi trace row and the original joint/embedding rows.
                                                               (CR16)
```

The beta in this expression is the retained face shift or its matched
charged value, not a new independent matter source. For the vector
coupling, a free charged solution obeys
dot q=2N t+Lie_beta gamma and div beta=0. Exactly, on a finite region,

```text
<N t,Lw>-(1/2)<dot q,Lw>
 =-(1/2)<L beta,Lw>
 =-<beta,j>-integral_boundary beta_j m_i(Lw)^ij.
                                                               (CR17)
```

CR12 cancels the displayed traction. The resulting on-shell row is
the ORIGINAL half-vertex's shift contribution -<beta,j>, together
with its spatial row <N q,tau_sp>/2. The scalar GHY row
-integral u q(m,dN) and the other retained boundary variables have
not thereby vanished. For a complete slice with proved vanishing
outer faces this proves the charged-source conversion directly;
for the right subregion it is an identity with the displayed faces.

This explains precisely what was absent from keeping only the
t:Lw term of CR8. Conversely neither unweighted York orthogonality
nor a free oscillator norm could have produced CR17. The identity
holds with the shift appropriate to the chosen time chart. The
Poincare formula beta_i=q_xi/2 is not its modular-time replacement.

For the displayed unit branch of Y2, the recovered Poincare half-vertex
can also be written without abstract projections. Put
A=i E^3 f_E exp[iE(t+x)-Ez]. In covariant coordinate components it is

```text
V_Y[tau]=(1/2) integral dt dx dz A {
   z(tau_xx+2i tau_xz-tau_zz)-(j_x+i j_z)},
j_i=z tau_ti.                                              (CR17a)
```

The first brace term is the spatial TT row; the second is exactly
the induced shift row just derived. The original mode, tensor,
branch and measure continuation is required on a Euclidean bank.
This expression does not replace the modular-chart transport by a
Poincare time integral.

There is also a useful compatibility check on this elimination.
With zero charged fields and homogeneous auxiliary traces its
Lorentzian multiplier solutions are

```text
n_c=-kappa G0[N sigma+4N u],
beta_c=kappa G1 M w,
div beta_c=2kappa G0[N div j+2 D N.j],
2 dot psi-div beta_c
 =2kappa G0[dot rho-N div j-2 D N.j].
                                                               (CR18)
```

The third equality follows from div G1=G0 div and
div L^dagger(N Lw)=2N div j+4 D N.j, using Hess N=N gamma.
The last bracket is the normal stress Ward defect in this static
chart. A windowed fold generally has endpoint/interface contributions
to it. The reduced physical equations therefore require those rows;
one cannot delete them by first treating the fold as an unwindowed
conserved source. CR5 remains a well-defined gauge-chart saddle, but
its use as the physical constrained contour requires this compatibility.

## 6. Actual conditional inverse and source-to-interface map

There are two legitimate uses of CR5. On complete H2 use the accepted
G0,G1 and their full-space domain, then restrict the resulting fields.
Alternatively, at a finite artificial seam, CONDITION on shared
traces and integrate the zero-trace interiors. The second procedure
uses G0,D and G1,D and then integrates those traces in the SAME
sewing functional. It does not impose a new reflecting RT boundary.
Replacing a restricted full-space inverse by G_D without that trace
integration would be incorrect.

This conditional integration is explicit here. Let H0,H1 be the
Poisson maps of A0,A1 on the regulated region. Put
b=(b_psi,b_n,b_v,b_beta), the four shared traces in this chart.
For zero sources/charged fields their homogeneous saddle extensions
are

```text
psi_b=H0 b_psi,
n_b=H0 b_n-4G0,D N H0 b_psi,
v_b=H1 b_v,
beta_b=H1 b_beta-G1,D M H1 b_v.
                                                               (CR19)
```

For sources add psi_p=kappa G0,D rho, v_p=-kappa G1,D j and the
corresponding n_p,beta_p from CR18. At fixed b the direct mixed
contraction is precisely CR7 with these Dirichlet inverses. The
effective source row on the retained interface is, explicitly,

```text
V_b[tau]=integral dt [
    <N(sigma+4u_D),H0 b_psi>-<rho,H0 b_n>
   -<j,H1 b_beta>+<w_D,M H1 b_v>],
u_D=G0,D rho,                    w_D=G1,D j.
                                                               (CR20)
```

This follows either from inserting CR19 in the ORIGINAL source row
or by varying the on-shell action. No new free covariance or measure
has been chosen. The remaining charged/interface couplings of CR16,
the corner and the original direct geodesic rows accompany CR20.
In particular b_n and b_beta are not discarded merely because lapse
and shift were multipliers in the interior.

For clarity, the action's Dirichlet-to-Neumann map for this block is
also fixed, rather than denoted an unspecified matrix. On CR19 its
four outward conormal rows are

```text
p_psi=(partial_m n)/kappa,          p_n=(partial_m psi)/kappa,
(p_v)_j=-[2N m_i(Lv)^ij+m_i(L beta)^ij]/kappa,
(p_beta)_j=-m_i(Lv)^ij/kappa.
                                                               (CR21)
```

Indices in the last two lines are understood with the boundary
pairing with v_j,beta_j. The q/psi row adds -q(m,dN)/kappa to
p_psi; the charged shift face adds -m_i t^ij/kappa to p_beta.
The n/q face CR14a adds R_m(q)/kappa to p_n.
Canonical q/v endpoint data and the corner remain as in CR16 and
section 7. These conormals follow directly by varying CR14--15.
The zero-source quadratic trace action is one half of the boundary
pairing of b with CR21; hence CR19--21 specify its entire constraint
Dirichlet-to-Neumann block. On sewing, induced metrics/traces match
and these outward rows balance, including any declared insertion.

The actual right projection is retained in both constructions:

```text
j_R=1_r j,  w_R=G1 j_R,
delta j_R=1_r delta j+j(m) delta_RT,
*d j_R=1_r *dj+j(e_RT) delta_RT.
                                                               (CR22)
```

The complete-H2 Hodge inverse includes the harmonic-one-form weight
1/2. CR22's contacts appear if it is written with scalar potentials;
they do not add a second delta source to A1 w_R=j_R. Cutting this
solution and using CR19 recovers its nonzero shared trace; setting
b_v to zero instead would remove part of the original particular.

## 7. Initial endpoints, joints and the nonzero cap density

The canonical cross term has endpoint one-form
-integral_boundary m_i w_j delta q^ij. Its ordered field-space
curvature is exactly the mixed term in CR10. Thus CR10 is reproduced
by the ACTION elimination, not just by a separate initial-data ansatz.
If this term is integrated by parts in time, the endpoint
-[integral_boundary m_i w_j q^ij]_initial^final must be retained.
Source time derivatives on the fold therefore bring the original
endpoint labels with them.

The action polarization is the one in the frozen
[join review](holographic_bulk_harmonic_join_review_20261025.md),
J9--J13. In particular

```text
Omega_action=Omega_ADM+Omega_J
            =Omega_EH,cov-integral_boundary B_Sigma+Omega_J,
S_J,future=integral A eta/kappa,
Omega_J(A,B)=integral (delta_A A delta_B eta
                     -delta_B A delta_A eta)/kappa.
                                                               (CR23)
```

The past endpoint has the opposite action orientation. Gauge-fixing
momenta are added only if the harmonic action is being compared;
they are not extra physical ADM oscillators. At a fixed orthogonal
face, delta A=A0(psi+q_ee/2) and delta eta=-h_nm, with
h_nn=-2n/N and h_ni=beta_i/N. Moving embeddings and independent frame
variations add their prescribed geometric terms. These fixed-face
relations are not imposed at a degenerating N=0 chart without a
regular-frame limit.

The mixed joint ACTION in independent (A,eta) coordinates is
integral(delta_A A delta_B eta+delta_B A delta_A eta)/kappa.
For raw metric coordinates its additional A0 delta_A delta_B eta
term is retained as in J2--J3. In particular the conformal cap
particular gives delta_M A=A0 kappa u_M even though its ADM pairing
with tracefree momenta vanishes. It can couple to the other leg's
boost or the scalar face CR14. This is an explicit reason to retain
rho_M when rho_mod=0.

For example, at an initial slice where only rho_R=0 is used, the
bulk mixed action coefficient CR7 reduces to
kappa[<N sigma_R,u_M>-<Lw_M,N Lw_R>]. Nothing in rho_R=0 alone
deletes either this expression or the action surfaces. Additional
reflection identities, if used, must refer to the full integrated
sources, not to the separately labeled cap/fold vertices.

The initial source class is sufficient for these displayed spatial
contractions. The original image-kernel bounds give
|rho_M|+|sigma_M|<=C z^3(1+sqrt(x^2+z^2))^-6 near the initial slab.
The second bound follows directly from the minimal stress spatial
trace and the bounds on L_c and its derivatives; no conformal stress
improvement is made. The existing u_M boundary estimate is O(z^2).
Consequently <u_M,N_P u_M> and the scalar mixed pairings converge.
For the right vector source the accepted z^-1 weighted H2 estimate
on w_R controls <Lw_R,N_P Lw_R> and its RT trace. On r,
0<=N_mod<=a/(2z), so it controls the modular-weighted forms as well.
At a finite regulator these statements are immediate; the particular
source estimates give their initial spatial limits. They are not
bounds on separate out-of-strip modular factors or all-time contour
products. No such limit is interchanged here.

## 8. Independent challenge of the parent's charged York representative

The reviewed version is
[initial York source pairing](holographic_bulk_initial_york_source_pairing_20261025.md),
including Y4a and Y5a, SHA256
`8715cf69e28ebd82295b33c0a47025002e09b4f82b940e82df8e17fe2f435f09`.
Its Y1--Y9 are accepted with the domain/index qualifications below.

An independent direct Lie derivative in (t,x,z), followed by the
original ADM extrinsic-curvature formula, gives

```text
q_Y=i E^3 f exp(-Ez)[1,i; i,-1],
h_Y,tt=0,       h_Y,ti=q_Y,xi/2,       k_Y=i q_Y/2,
v^t=-f exp(-r)(r^3/4+r^4/8),
v^x=+f exp(-r)(r^3/4+r^4/8),
v^z=+i f exp(-r)r^3/4,             r=Ez.
                                                               (CR24)
```

The trace and divergence of q_Y,k_Y vanish. All coefficients in Y4,
including r^4/8 and the absence of r^4 in v^z, check. The scalar
normal displacement f exp(-r)(1+r)/(2z) solves A0 F=0 but is not
in the homogeneous L2 scalar inverse domain. Thus it is a charged
boundary extension, not a zero mode missed by G0.

Y4a follows from div L=-A1 and tr(Hess v_perp-gamma v_perp)=-A0
v_perp. Its v_spatial is a ONE-FORM when G1 is applied; lower the
spatial components of CR24 with gamma, then raise them after the
inverse. With that index qualification, the explicit proper difference
is in the required L2 domains and the positive gaps prove uniqueness.

The radial tensor norm for unit amplitude is E^3. Restoring the fixed
|f_E|^2=2kappa E^-3 gives exactly Y5. For each fixed geometric Sobolev
order, derivatives only insert polynomials in r, so their norms are
bounded by C_m sqrt(kappa)||b||_L2, as in Y6. The same scaling holds
for the proper spatial vector and v_perp. The Fourier equations
partial_x u+partial_z v=0, partial_x v-partial_z u=0 give Y5a;
the growing branch and the zero-frequency distributional branches
are excluded by complete-H2 L2. This proves initial spatial TT
completeness, not a choice of vacuum complex structure or a full
spacetime propagator.

The original weights give the explicit cutoff errors in all these
INITIAL norms:

```text
I:  O(epsilon^2+Lambda^-3),
GI: O(epsilon^2(1+|log epsilon|)+Lambda^-2).
                                                               (CR25)
```

Apply the original bank/conjugation/chirality operations to the
coefficients before using CR24; an I coefficient cannot be assigned
to the opposite-frequency displayed mode without that operation.
The fixed-E O(z^3) proper-vector estimate is not uniform in the
packet ultraviolet. For the actual I packet v^a=O(z^3), while the
GI estimates allow O(z^3(1+|log z|)); hence v_perp may be
O(z^2(1+|log z|)). These estimates and the Sobolev closure give
proper initial boundary traces, not uniform conformal C2 or a
positive-time harmonic domain theorem.

Finally, direct contraction with the original outward m gives

```text
B_RT(q_Y,w)=(i E^3 f_E/a) integral du
        z^3(x+i z) exp[iE(x+i z)](w_x+i w_z).
                                                               (CR26)
```

This independently checks Y9 and the minus sign in CR10. Geodesic
trace bounds on q_Y and the accepted weighted H2 bound on w_R make
this bilinear continuous for the actual I/GI and right-source
limits. The proper vector is generally nonzero at RT. Neither its
global properness nor this continuity removes its RT charge, joint
variation or the sourced volume in the representative change.

## 9. Original contour normalization and the precise remaining scope

For the original paper's UNIT-RAPIDITY modular parameter s, the
initial future lapse on the right disk is

```text
N_mod=(a^2-x^2-z^2)/(2az),     K0=2pi H_mod,
Hess_gamma N_mod=N_mod gamma,
N_mod|RT=0,                  partial_m N_mod|RT=-1.
                                                               (CR27)
```

This agrees with LC15 in the
[labelled contour review](holographic_bulk_labelled_contour_reduction_review_20261025.md).
The generator xi=2pi partial_s has lapse 2pi N_mod; it is not used
silently in CR4--8. The initial G0,G1 constraints are independent of
this lapse. The quadratic local block and its spatial-face derivation
apply to either static Killing lapse, with the time derivative and
shift in THAT chart. At RT, CR14 for the unit-rapidity lapse becomes
+integral dt dS u q_mm in the regular limiting chart. Its survival
shows why N_mod=0 does not erase the constraint/charged surface.
At a regulated wall one keeps its actual location, tilt and corner
before taking this limit.

Using CR27 is not by itself construction of the full modular-time
York gauge, its evolving domains or its compensating representative.
CR17 requires the appropriately transported beta and dot q. The
Poincare mode check CR24 supplies initial data and normalization;
it does not replace that transport or the source rows. In particular
an instantaneous delta in Poincare time is not reclassified as an
instantaneous delta on the original angular contour.

All source labels survive the reduction. The cap's connected
half-vertex is +K_full,b/2, K_full=K_bulk-P_prep. The fixed-fold
interaction vertex is -w_s K_C,12/2 with its two original endpoints,
midpoint kernel and oriented branch measure. In CR3 these correspond
to tau_E=K_full,b and tau_L=-w_s K_C,12, after the required Wick
time-index transport. The physical action-source derivative has its
separately fixed opposite sign to the connected cap insertion.
The same original center label is integrated only after its paired
endpoint contractions. Direct geodesic/source rows are included once.

For reference, in a Euclidean static chart with real Euclidean
canonical momentum the scalar gravity saddle is -K_s of CR5 and
the vector gravity saddle is K_v. A PLUS half-vertex in the exponent
has rows l_E,s=(N sigma_E,rho_E), l_E,v=(0,j_E). Its direct Euclidean
constraint contraction, before contour placement, is therefore

```text
l_E,A K_E,c^-1 l_E,B
 =kappa integral dt_E [4<u_A,N u_B>
       -<N sigma_E,A,u_B>-<N sigma_E,B,u_A>
       +<Lw_A,N Lw_B>],
u_A=G0 rho_E,A,                 w_A=G1 j_E,A.
                                                               (CR28)
```

This is a bilinear Wick contraction, not a positive norm. It follows
also by continuing t=-i t_E, k_L=i k_E and beta_L=i beta_E in the
same first-order action, with the attached tensor's time indices
continued as well. On a cut use the Dirichlet versions plus CR20--23;
using the complete sewn covariance already includes those pieces.
Do not add CR28 to an inverse in which they have already been
integrated out. A vanishing constraint self-symplectic form CR10
does not imply a vanishing CR28 or its continued placement.

For the original normalized charged coefficient I, the explicit
whole-slice on-shell conversion CR17 recovers the original complete
metric half-vertex, not merely its spatial tangential component.
Changing h_chi to h_Y also changes a restricted vertex by the fixed
representative functional

```text
V_chi[tau]-V_Y[tau]
 =integral_boundary spacetime dS_a tau^ab v_b
                         -integral spacetime dV v_b nabla_a tau^ab.
                                                               (CR29)
```

This is just the original half-vertex paired with Lie_v g. For a
complete conserved source with vanishing outer flux it is zero.
For a bank, window or moving seam it retains its actual cap, join,
RT and Ward-contact pieces. The action/source transport fixes these
pieces, including the modular compensator for GI; none is a fitted
correction to I. CR29 does not assume a separately shifted fold is
conserved or discard its source-volume term.

**Disposition.** CR5--7 and CR28 are the explicit scalar/vector
eliminated-sector inverse and mixed contraction. CR12--17 derive the
effective charged row and its action faces; CR19--21 give the actual
conditional source-to-interface map and constraint Dirichlet-to-Neumann
block. CR10, CR23 and CR26 supply the initial RT/corner bookkeeping,
with the original nonzero cap density and right Hodge contacts.
The parent's Y1--Y9, Y4a and Y5a pass the stated independent audit.

The remaining equality is specific: the original labelled contour
must transport CR19--23, the Ward/end contacts of CR18/29 and the
actual source rows into its retained charged/interface covariance.
That is the required bulk identification with the replica prescription,
not a choice of a new right algebra or edge state. This review does
not evaluate that contour contraction, claim its EL remainder is
zero, or infer a physical-cut identity from instantaneity. The initial
weighted trace statements do not prove the full evolving modular
gauge/domain. No numerical campaign, source replacement, old test
rerun or frozen-file edit was performed.

Verification: new in-memory exact algebra checked the full Lie/ADM
components in CR24 and its radial norm, all three Y4 differences,
and both left/right products of CR5 using noncommuting exact matrix
representatives for the lapse and elliptic operators. The operator
derivation retains their order and does not rely on that finite
matrix check for a domain theorem. Boundary signs follow from the
displayed Legendre/Green identities. This bounded review is complete;
the explicitly stated original-contour identification remains open.

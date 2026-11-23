# Harmonic cut and constraint reduction for the original finite source

2026-10-25, interval 5. Independent bounded action/operator/current audit.
Only this file is written. No agents, numerical campaign, free-mode
replay, or new source. The parent owns the two-angle Duhamel/source-row
construction; this review does not duplicate it.

**Accept the local harmonic operator, action coefficient, trace blocks,
conserved-source bridge, and gauge-fixing current in the
[harmonic candidate](holographic_bulk_harmonic_cut_candidate_20261025.md),
equations (1)–(5). Accept its cut-defect equation (6) conditional on a
matched Lorentzian Green realization and the same cut boundary form.**
The Euclidean tracefree inverse can be made precise on complete H3 by
the coercive identity below. The physical Lorentzian cut and its edge
algebra are not established by that Euclidean construction.

Two qualifications matter immediately. Vanishing of both harmonic
functionals is sufficient, not necessary, for the added current to
vanish; the candidate's phrase “Only if” at lines 120–124 is too strong.
More substantially, its advanced/retarded gauge-flux formula must not
be applied globally to the fixed-fold commutator convolution as if the
latter were the same sourced inverse. Equation (H10) below supplies the
correct difference of vector Green functions, with its initial-slice
advanced/retarded specialization.

## 1. Action, local operator and current: exact signs

Use kappa=8piG, Ric=-2g, actual lower-index metric variation h and the
ordered current `omega_P=delta_2 theta[h1]-delta_1 theta[h2]`. The
[physical-action review, lines 42–107](holographic_bulk_physical_action_review_20261004.md)
fixes

```text
S_EH^(2)=-<h,E h>/(4kappa),  S_int=+<h,T>/2,
E=delta(G-g),  E h=kappa T,
I_E^(2)=+<h,E_E h>/(4kappa),
H_E=E_E/(2kappa),  D_E=H_E^-1 on the declared gauge/domain. (H1)
```

The quadratic expression is a bulk expression with the GHY, counterterm
and corner variations retained or fixed as specified; it does not
silently fix new boundary data. On TT, `E=(-Box-2)/2`, giving the already
accepted `D_E,TT=4kappa U_TT`. The full metric form is indefinite in its
conformal sector; the inverse below is not a positive scalar probability
covariance for all metric components.

Define `bar h=h-g tr(h)/2`, `F_b=nabla^a bar h_ab`, and
`(D F)_ab=nabla_(a F_b)-g_ab nabla.F/2`. The AdS commutations give

```text
E h=E_H h+D F(h),
E_H h=-(Box+2)h/2+g Box tr(h)/4,
F(Lie_v g)=(Box-2)v,
nabla^a(D F)_ab=(Box-2)F_b/2.                         (H2)
```

As a check beyond the TT sector, for h=g f these formulas give
`E(g f)=-Hess(f)/2+g Box(f)/2-g f`, and
`E_H(g f)=g(Box-4)f/4`. Thus the pure-trace mass is 4 in harmonic gauge,
not 3; mass 3 belongs to the earlier conserved-source trace representative.

The adjoint identity, including its face, is

```text
<h,D F>=-<F(h),F>+integral_boundary bar h^(ab) F_b epsilon_a.
```

Consequently the candidate's
`S_gf=-(1/(4kappa)) integral F^2` changes the bulk Euler derivative from
`-E h/(2kappa)` to `-E_H h/(2kappa)`. More explicitly,

```text
delta S_gf=+(1/(2kappa))<D F,delta h>
            -(1/(2kappa)) integral_boundary F_b delta bar h^(ab) epsilon_a,
theta_gf^a(h;delta h)=-F_b(h) delta bar h^(ab)/(2kappa),
omega_gf^a(h1,h2)
 =[F_b(h1) bar h2^(ab)-F_b(h2) bar h1^(ab)]/(2kappa).
omega_H=omega_EH+omega_gf.                               (H3)
```

This checks the action-to-current coefficient directly, without importing
the old doubled P-tensor current. No additional timelike-normal sign may
be applied to only one summand. For a particular pair omega_gf can vanish
by cancellation even if F is nonzero; F(h1)=F(h2)=0 is the useful sufficient
condition. At a cut the same boundary potential changes the canonical
momentum pairing. It is not an optional flux correction appended after
using the ungauge-fixed initial algebra.

## 2. A concrete Euclidean domain improvement

The following identity was already proved for ALL tracefree tensors in
the [October 9 Euclidean-domain argument, lines 42–60](holographic_bulk_euclidean_domain_argument_20261009.md).
Its use here supplies the missing full harmonic inverse; this is an
application of that result, not a newly discovered coercivity theorem.
Let t be a smooth compactly supported symmetric tracefree tensor on
complete Euclidean H3. It need NOT be transverse. Set
`(d^nabla t)_abc=nabla_a t_bc-nabla_b t_ac`. Integration by parts and
the curvature commutator
`[nabla^a,nabla_b]t_ac=-3t_bc` give

```text
integral (nabla_a t_bc)(nabla^b t^ac)
 =||div t||_2^2+3||t||_2^2,
<t,(-Box_E-2)t>
 =||t||_2^2+||div t||_2^2+(1/2)||d^nabla t||_2^2.          (H4)
```

For complex tests use the Hermitian polarization of this identity.
Thus the tracefree rough-tensor operator A_tf=-Box_E-2 has a positive
Friedrichs realization with A_tf>=1 on this complete-space L2 domain.
There is no need to identify it with the TT inverse, or to assume an
extra arbitrary L2 zero mode. The scalar A4=-Box_E+4 is likewise >=4.
Writing Pi_tf h=h-g tr(h)/3, the candidate covariance is precisely

```text
D_H,E=4kappa A_tf^-1 Pi_tf-(8kappa/3) g_X g_Y A4^-1,
R_H[J]=D_H,E J/2.                                        (H5)
```

To check the trace coefficient, `tr(E_H h)=(Box_E-4)tr(h)/4`, hence
`tr R_H[J]=-4kappa A4^-1 tr J`. The tracefree equation gives
`(R_H[J])_tf=2kappa A_tf^-1 J_tf`. Both reproduce (H5).
This supplies an unrestricted Euclidean L2 test-space inverse in the
stated harmonic/Friedrichs realization, including unconserved sources.
It is stronger than extending a source-pairing equivalence by assertion.
The tracefree and trace summands are orthogonal. Their response norms
are bounded by 2|kappa| and |kappa|, respectively, so
`||R_H||_(L2->L2)<=2|kappa|` and `||D_H,E||<=4|kappa|`.

The estimate is for complete H3 or its compatible limiting Dirichlet
form domain. On a finite angular segment or a region with RT/outer faces,
the integrations by parts in (H4) have boundary terms. It is not an
unqualified estimate for arbitrary cut boundary conditions. Nor does
Euclidean coercivity prove the allowed Lorentzian boundary modes, a
positive metric Wightman function, or subregion factorization.

The actual original complete prepared tensors belong to the admitted
L2 space; see the
[finite-regulator domain review, lines 86–128](holographic_bulk_finite_regulator_tt_domain_review_20261015.md).
Multiplication by a fixed smooth region window preserves L2. Sharp
windows, their derivatives, cut traces and the continuum limits keep
the common regulator required by the
[actual modular assignment, section 9](holographic_bulk_original_modular_assignment_review_20261025.md).
This review does not infer those trace limits from (H4).

## 3. Conserved-source bridge and its proper scope

For the original complete conserved T, let

```text
h_L=2kappa U_TT T+g f, f=-kappa G3 tr T,
G3=(-Box_E+3)^-1, G4=(-Box_E+4)^-1,
v=-d(G4 f)/2,
h_H=h_L+Lie_v g=h_L-Hess(G4 f).                           (H6)
```

Here `F(h_L)=-df/2` and
`(Box_E-2)d chi=d(Box_E-4)chi`. Thus the vector in (H6) adds +df/2
to F and makes F(h_H)=0. Its trace is

```text
tr h_H=3f-Box_E G4 f=4(f-G4 f)=-4kappa G4 tr T,
G3-G4=G3 G4.                                             (H7)
```

No sign or factor change to candidate (3) is needed. With the same
complete-space Friedrichs choices, f and G4 f have the required Sobolev
regularity for v in H1 and Hess(G4 f) in L2. The scalar Hessian estimate
in the domain review, lines 109–117, also applies to G4. Approximation
by compact tests therefore gives `<T,Lie_v g>=0` for weakly conserved
L2 T on the complete space. This is a concrete sufficient justification
for the complete-source pairing bridge, not a claim that v vanishes at RT.
For the qualified original source, elliptic regularity gives the bridged
field in H2. Written without f, its shift is
`h_H-h_L=+kappa Hess(G4 G3 tr T)`. It solves `E_H h_H=kappa T`.
Uniqueness in the tracefree and trace Friedrichs blocks therefore
identifies this bridged field with (H5), rather than merely matching
their traces or their complete-source pairings.

The original insertion uses `V_b=Kfull_b/2=-T_bb/2`, with
`Kfull_b=Kbulk_b-Pprep_bb` and `Kbulk_b=sqrt(2)S(L_b,L_b)`.
The same result applies with this T or its sign reversal. The geodesic
normal variation is already in Pprep. Applying (H6) to the bulk stress
alone, or adding another explicit variation to the completed V_b,
would not be the same source.

Equation (H6) by itself is still not an unrestricted symmetric kernel:
the extension to unconserved Euclidean tests is fixed separately by
(H2),(H4),(H5). For a windowed source the integration-by-parts remainder
is explicit,

```text
<w T,Lie_v g>=-2 integral (partial_a w)T^(ab)v_b dvol
                         +outer/cut face terms.          (H8)
```

It cannot be discarded when assigning the regular/excess or cap/fold
regions. This remains true when an unwindowed geodesic-source Ward
identity is already established.

## 4. The actual fold gauge functional is a causal difference

Candidate (4) correctly follows from Bianchi:

```text
div(E_H h)=-(Box-2)F(h)/2,
E_H h=kappa J  =>  F(h)=-2kappa G_v^(A/R) div J,            (H9)
G_v^(A/R)=(Box-2)^-1_(A/R),
```

with matched boundary conditions and no additional homogeneous gauge
data. In Euclidean signature this is equivalently
`F(R_H[J])=+2kappa(-Box_E+2)^-1 div J`. The vector quadratic form is
coercive there as well. Gauge flux is therefore computable from a
specified source/window, not a free parameter.

There is an important distinction for the selected leg. Let D_H^R,A
have normalization `E_H D_H^R,A=2kappa delta`, and assume the matched
canonical causal kernel is `C_H=D_H^R-D_H^A`. For each original c
endpoint pair, retain its relative imaginary angle and define, at the
common regulator,

```text
J_12,s(Y)=w_s(lambda_Y) K_C,12(Y;s),
w_s(lambda)=Theta(lambda)-Theta(lambda-s),
R_0=-C_H J_12,s/2,
F(R_0)=+2kappa (G_v^R-G_v^A) div J_12,s,
div J_12,s=(dw_s).K_C,12+w_s div K_C,12.                   (H10)
```

The two-angle K_C,12 is exactly the finite-regulator object in the
actual modular assignment (A12)–(A13), not a new local point probe.
The second term of the divergence includes its preparation/ordered
contacts and is not presumed zero. Additional direct source rows and
initial constraints belong to the completed leg, as in its (A16).

The fixed-fold causal convolution is homogeneous in its observation
argument for this local gauge-fixed operator. It is not globally the
advanced or retarded sourced solution. Before the positive-s fold,
D_H^R J=0, so locally `R_0=+D_H^A J/2` and (H10) reduces to (H9) with
the advanced sign. After a negative-s fold, D_H^A J=0 and
`R_0=-D_H^R J/2`; the retarded sign is correspondingly reversed. At
the joins the original weak/contact prescription is needed, rather
than assigning either endpoint a half-delta. These observations do not
reopen the accepted covariant York local Cauchy map (A16) in the
[physical-action review, lines 731–825](holographic_bulk_physical_action_review_20261004.md).
That inverse and the local harmonic operator are different representations;
their sourced Cauchy data have to be related with the gauge/contact map,
not with a claim that all metric response is homogeneous Einstein radiation.

## 5. What the proposed cut identity establishes

For a matched gauge-fixed W_H and C_H with the same canonical boundary
form, the whole-slice Green cut uses omega_H. In the project's cap-first
order, it is

```text
W_H(X,Y)=Omega_H,Sigma(W_H(X,.),C_H(.,Y)).
W_H(X,Y)-Omega_EH,r(W_H(X,.),C_H(.,Y))
 =Omega_H,Sigma\r(W_H(X,.),C_H(.,Y))
                  +Omega_gf,r(W_H(X,.),C_H(.,Y)).          (H11)
```

This verifies candidate (6) as the partition of the SAME oriented
cut form. There is no sign change in the complementary-slice term.
The canonical oscillator orientation which fixes the cut sign is
already checked in the physical-action review, lines 224–236; it is
not recomputed here. Equation (H11) requires the state/Green realization
in its premise. It is not an existence proof for that realization from
the Euclidean pairing alone.

Contract with the actual cap vertex `+Kfull_b/2` and fixed-fold vertex
`-K_C,12/2`. By bilinearity the bare selected remainder is the contraction
of the right side of (H11) with factor -1/4, or equivalently

```text
D_0-Omega_EH,r(M_0,R_0)
 =Omega_H,Sigma\r(M_0,R_0)+Omega_gf,r(M_0,R_0).            (H12)
```

The full original b and c center measures, their reflected sums, both
same-c endpoint densities, and W at their midpoint angle remain outside
this identity. The oriented fold multiplier is the accepted divided
difference, not an exponentially damped standalone modular-log kernel.
Keep the common cutoff through all integrations. Direct source/initial
terms change M_0,R_0,D_0 to M_phys,R_phys,D_EL as already displayed in
the actual modular assignment (A15); they are not evaluated by (H12).

If the completed full Euclidean cap response is harmonic and that property
continues to its cut data, then F(M_0)=0. Even in that favorable case

```text
Omega_gf,r(M_0,R_0)
 =-(1/(2kappa)) integral_r F_b(R_0) bar M_0^(ab) epsilon_a. (H13)
```

It need not vanish: (H10) gives its window/preparation input. The
complementary-slice term cannot be set to zero using a point-local
boundary causal cone for the actual two-angle insertion. There is,
however, a distinct valid conditional support argument for the BARE
interaction, given below. In harmonic gauge the cut includes gauge-fixed
metric sectors beyond the two free boundary chiral sectors. It is not
a physical single-graviton projection.

Boundary/edge improvements must be the same on both sides of (H11).
If the full cut form includes a corner term, split it with its induced
orientations as well; a bulk-current equation cannot silently replace
that cut form. A change to the regular physical boundary-mode gauge
also retains the RT charge and the source-volume term. In particular
the regular modes `Lie_(chi zeta)g` solve E h=0 but need not have F=0,
so they cannot simply be inserted as modes of E_H. Their harmonic
conversion requires solving `(Box-2)v=-F(h)` with the SAME cut/boundary
conditions. This is a domain/matching requirement, not a request to
rerun their already accepted canonical current normalization.

### Conditional sharpening from the real fold vertex's support

Assume C_H is an actually LOCAL causal Green difference with matched
causal reflecting boundary conditions. First smear the real fold vertex
Y in a compact interior subset of the right AdS-Rindler wedge, with the
source pairing well defined. In Poincare coordinates this wedge obeys

```text
|t_Y|+sqrt(x_Y^2+z_Y^2)<a.
```

For any initial point sigma=(0,x_sigma,z_sigma) in the open complement,
`sqrt(x_sigma^2+z_sigma^2)>a`, the spatial triangle inequality gives

```text
|(x_sigma,z_sigma)-(x_Y,z_Y)|
 >=sqrt(x_sigma^2+z_sigma^2)-sqrt(x_Y^2+z_Y^2)>|t_Y|.
```

Thus sigma is spacelike separated from Y. A causal boundary reflection
does not shorten that inequality into a timelike path. The causal
kernel and its observation Cauchy jets vanish there. With compact
interior Y support there is also a uniform gap to the RT locus, so the
resulting R_0 vanishes on an initial collar of that locus. The support
statement uses the real INTERACTION vertex Y, not point locality of
the imaginary-time-extended Q_12. The scalar factor K_C,12 may be
nonlocal without changing this conditional kernel support argument.

Under precisely these hypotheses,

```text
Omega_H,Sigma\r(M_0,R_0)=0,
D_0-Omega_EH,r(M_0,R_0)=Omega_gf,r(M_0,R_0).             (H12a)
```

**This is not a statement about the current finite-transfer spectral
cutoff.** Spectral/angular truncation generally destroys exact
microcausality. At that cutoff retain

```text
Delta_bare,Lambda=Omega_H,Sigma\r(M_0,Lambda,R_0,Lambda)
                         +Omega_gf,r(M_0,Lambda,R_0,Lambda). (H12b)
```

An actually local regulator, or a justified distributional limit of the
original source-contracted expression, must earn (H12a). The original
source/endpoint integrations and unbounded modular-time range are not
the compact-interior smearing used in the proof. Their exhaustion can
leave terms on RT, the conformal boundary, or corners even while the
open complementary support remains empty; a product/current trace at
such faces needs its own retained prescription. No half allocation of
an RT-supported distribution follows from open-region causality.

In addition, the internal-preparation and geodesic-row contributions
to R_phys can involve complex-time metric insertions and constrained
initial data. They do not obey this real-vertex support proof merely
because the bare R_0 does. Their complementary and RT terms remain in
the complete residual. This accepts the parent's support sharpening
with its stated regulator qualification, without expanding it to the
physical completed mixed leg.

## 6. The reduced Gaussian action and the actual source derivative

This section states the action reduction which the physical-cut
construction must realize. It does not choose a new source or replace
the parent's internal two-angle preparation calculation. All matrices
include the contour orientation factors, finite regulator, boundary
conditions and cut variables; transposes are the contour bilinear
transpose, not an unannounced complex conjugation.

Separate retained variables q from eliminated variables c and write

```text
I_C^(2)=1/2 q A q+q B c+1/2 c C c-q U_q-c U_c,
S=A-B C^-1 B^T,   U_eff=U_q-B C^-1 U_c,
I_red^(2)=1/2 q S q-q U_eff-1/2 U_c C^-1 U_c,
c_*=C^-1(U_c-B^T q).                                    (H14)
```

The field-independent Gaussian determinant is also retained if it is
varied. C must be invertible on the specified eliminated domain. In
ungauge-fixed ADM form, lapse and shift are multipliers; their own
quadratic block is not an invertible C. One must first solve their
constraints with boundary data, include suitable gauge partners in an
invertible saddle block, or work with the complete harmonic Hessian.
Eliminating propagating harmonic gauge variables need not yield an
instantaneous C^-1. It is a different intermediate representation from
an ADM instantaneous constraint solve.

For the original mean insertion, take V_b to be the FULL derivative
vertex: on the complete Euclidean source it is Kfull_b/2. On the actual
two-angle contour it is the already accepted covariance derivative
(A16) of the modular-assignment review, including both endpoint/geodesic
variations and the original fixed reference. Its retained and eliminated
components obey the exact block inverse identity

```text
V_eff,b=V_q,b-B C^-1 V_c,b,
V_b D_C V_c
 =V_eff,b S^-1 V_eff,c+V_c,b C^-1 V_c,c.                  (H15)
```

The second term is the direct eliminated-sector contraction. It is not
produced by sewing a q-only homogeneous mode covariance. The first term
uses the reduced source V_eff, not the unreduced tangential source row.
If the parent retains all harmonic cut variables, this is a valid
gauge-fixed decomposition; calling q only the physical boundary modes
requires the additional constraint/edge reduction and the corresponding
map of V. Equating S^-1 to the accepted free boundary-mode covariance
without that map would skip the main physical step.

The origin of the induced constraint interaction and source contacts is
particularly explicit before the scalar Wick contractions. At linear
metric order in the original action, let

```text
J[phi]=T_m[phi]/2,
Q_b[g,phi]=Q_b,0[phi]+q_b[phi].h+O(h^2),
U[phi,lambda]=J[phi]-sum_b lambda_b q_b[phi].
```

Here q_b is the geodesic-operator variation already fixed in the
[source-vertex review, lines 72–101](holographic_bulk_source_vertex_review_20261024.md),
not a new dressing. Substituting this U in (H14) gives

```text
I_red = I_m,0 + sum_b lambda_b Q_b,0
          +1/2 q S q-q J_eff-1/2 J_c C^-1 J_c
          +sum_b lambda_b [q.q_eff,b+q_c,b C^-1 J_c]
          -1/2 sum_bc lambda_b lambda_c q_c,b C^-1 q_c,c,
q_eff,b=q_q,b-B C^-1 q_c,b.                               (H16)
```

The term `-J_c C^-1 J_c/2` is quartic in the original scalar, with its
coefficient fixed by gravity. It is not an independent quartic coupling.
The reduced preparation operator also acquires the displayed term
`q_c,b C^-1 J_c`. Although the unreduced preparation action is linear in
lambda, elimination generates the explicit lambda_b lambda_c term.
These contributions must be differentiated once in the reduced
functional, rather than counted again as an extra metric exchange.

After scalar Wick contraction the original first variation is exactly

```text
V_b=<q_b>+<J Q_b,0>_connected
   =-Pprep_bb/2+Kbulk_b/2=Kfull_b/2.                      (H17)
```

Thus (H15) is matched to the original normalized Q_b, including the
nonzero normal preparation tensor, not to a generic external stress
toy. Source-dependent metric Hessians, scalar seagulls, and determinant
variations require the existing C2/line/contact ledger; (H16) explicitly
holds at the linear-metric vertex level used for this mean exchange.
They are not removed by, or identified with, the constraint term in
(H15). The two-angle Duhamel derivative is left to the parent.

On a canonically reduced physical phase space, the eliminated metric
contains `c_*=C^-1 J_c-C^-1 B^T q`. Consequently its leading initial
mixed bracket contains

```text
i<[c_*,Q_b,0]>=C^-1 i<[J_c,Q_b,0]>
                   -C^-1 B^T i<[q,Q_b,0]>,               (H18)
```

with additional direct q_b terms from the completed operator. The
background inverse C^-1 is held fixed in this displayed leading
identity. The first term has matter spectral content even when the
free boundary-mode sector commutes with Q_b,0. This is how a constraint
contribution can enter an initial metric algebra without an additional
free graviton oscillator. Which C^-1 and which edge brackets occur is
fixed by the chosen cut action, not by a homogeneous-mode norm alone.

## 7. What the radial/contact representation fixes from the action

The radial candidate is not merely a hypothetical example. Its
radial precision follows from the already derived
[EH/GHY radial Hessian, lines 13–53](holographic_bulk_gravity_hessian_argument_20261013.md).
Write H_ij=z^2 h_ij, P(A)=delta tr(A)-A, u_z=log z, and eta=H/z=z h.
The restricted radial quadratic action is

```text
I_rad^(2)=-1/(8kappa) integral dz d2X H':P(H')/z
 =-1/(8kappa) integral du_z d2X
                   [eta_u:P(eta_u)+eta:P(eta)]
   -1/(8kappa) integral d2X [eta:P(eta)]_ends.             (H19)
```

For the radial Dirichlet/exhausted domain where the last variation
vanishes, the precision and its formal inverse are

```text
C_eta=-(1/(4kappa)) P(-partial_u^2+1),
D_eta(u,v)=-2kappa P exp(-|u-v|),
D_h,rad(z,r)=-2kappa P/max(z,r)^2.                        (H20)
```

The coefficient follows from
`(-partial_u^2+1)exp(-|u-v|)=2delta(u-v)` and P^2=1. This radial form is
indefinite, as expected for the Euclidean metric action. It is not an
extra positive-norm field. Lapse/shift constraints must still be imposed;
fixing FG gauge before their variation would lose those equations.
Also the tangential curvature integral omitted in deriving (H19) is
topological only when its tangential faces vanish. On the cut segments
its boundary variation must be restored, as the radial-Hessian record
explicitly warns at lines 24–29.

For the admitted full original sources set A_b=(Kfull_b)_ij,
M_b=integral dz z A_b, and j_b=-partial_i partial_j M_b,ij.
The scalar boundary-pole parametrization has the formal Euclidean
action and source row

```text
I_sigma=1/2 integral d2X (partial sigma)^2,
h_pole,ij=sqrt(kappa) partial_i partial_j sigma,
V_eta,b=z A_b/2,    V_sigma,b=-sqrt(kappa) j_b/2.           (H21)
```

The normalization of this free boundary sector is consistent with the
accepted canonical EH current; see the
[boundary-mode completion, lines 50–70](holographic_bulk_boundary_mode_completion_20261024.md).
It is not a new matter scalar. Equations (H20)–(H21) reproduce the actual
complete-source mean pair, with the normalized half vertices:

```text
V_b D_E V_c
 =-kappa/2 integral d2X dz dr min(z,r)/max(z,r) A_b(z):P(A_c(r))
    +kappa/4 <j_b,(-partial^2)^-1 j_c>
 =B(Kfull_b,Kfull_c)/2.                                  (H22)
```

The tangential block alone appears only because the FULL normal-source
constraints and conformal-boundary completion were used. Pprep_ij=0
does not permit dropping Pprep_zz or Pprep_zi from (H15)–(H18).
Nor does (H21) identify V_sigma with the physical reduced source
V_eff in a cut gauge without the required gauge and face map.

The pole's derivative-ordered inverse contains the candidate's fixed
polynomial P_ord as well as its separated-time part. With
`mathbf M=(M_xx,2M_x_tau,M_tau_tau)`, the ordering contribution to the
same Euclidean mean pair is

```text
A_ord(b,c)=kappa/4 <mathbf M_b,P_ord(k,-i partial_tau)mathbf M_c>.
                                                               (H23)
```

If the full source-differentiated sigma inverse is used, (H23) is already
present. If only the separated-time boundary modes are sewn, it is not.
It is an ordering/source contact, not an additional arbitrary causal
delta or the scalar C2 seagull. The
[radial-contact review, lines 117–147](holographic_bulk_radial_contact_review_20261024.md)
already fixes those distinctions and coefficients; they are not rechecked
by a new mode campaign here.

One explicit cut boundary functional shows what is lost by integrating
the source by parts only on the complete plane. On a finite Poincare
Euclidean-time slab, the pole source coupling has the time face

```text
(sqrt(kappa)/2) integral M_ij partial_i partial_j sigma
 =-(sqrt(kappa)/2) integral j_b sigma + B_source,
B_source=(sqrt(kappa)/2) integral dx
 [M_tau_tau partial_tau sigma
       -(partial_tau M_tau_tau+2partial_x M_x_tau)sigma]_initial^final,
                                                               (H24)
```

plus any spatial faces. This uses both mixed-index copies. It modifies
the cut source/momentum data and cancels only with the appropriate
adjoining segment. The accepted complete-plane pairing cannot determine
that allocation after discarding B_source.

“Instantaneous” in (H20),(H23) refers to the Poincare boundary plane.
It does not mean instantaneous in the original angular fold. Indeed

```text
partial_u_z theta_R = z partial_z theta_R
 =4ayz^2/[(a^2-x^2-y^2-z^2)^2+4a^2 y^2],                 (H25)
```

which is generically nonzero. The radial action derivative mixes angular
time after transport, and the radially nonlocal kernel connects distinct
angles, including the previously identified angle-pi cap contribution.
One cannot identify D_rad with an angular-time instantaneous C^-1 by
renaming coordinates. The full harmonic action supplies a possible local
unconserved extension; its actual cut reduction still needs its own
boundary form and source windows.

## 8. Cut variables, gluing and window order

Before gauge fixing, the EH/GHY time variation has the canonical
variables and momenta derived in the
[time-join action, lines 20–55 and 74–77](holographic_bulk_time_join_action_argument_20261014.md):

```text
pi_E^ij=sqrt(gamma)(K^ij-K gamma^ij)/(2kappa),
pi_phi=sqrt(gamma) partial_n phi,
delta I_E/delta N=sqrt(gamma)(E_nn-kappa T_nn)/kappa,
delta I_E/delta N^j=2D_i pi^i_j-pi_phi partial_j phi.
```

An ordinary configuration-space cap kernel fixes induced gamma and phi
on its cut. Gluing integrates their shared values and imposes the
oriented canonical momentum balance by stationarity. The lapse/shift
constraint data and cut edge conditions accompany that statement; they
are not independently chosen homogeneous metric data.

After harmonic gauge fixing, the local hyperbolic problem instead has
Cauchy variables for all metric components, its conjugate momenta
including theta_gf in (H3), and the matched gauge/ghost prescription.
It is not the same as quantizing only the two boundary chiral modes.
Physical free harmonic data require the appropriate F and normal-F
constraint conditions; window/source terms modify the relevant Ward
identities as in (H10). Projecting away those forced terms would change
the response. The canonical free sigma algebra, when used as a physical
boundary-sector parametrization, has `[sigma(x),pi_sigma(y)]=i delta(x-y)`
and pi_sigma=dot sigma. It does not supply the additional constraint
bracket (H18) or the harmonic gauge/ghost algebra by itself.

For any fully specified finite cut action, integrating the bulk of a
segment while retaining its cut datum q_Sigma gives another exact Schur
form

```text
I_segment[q_Sigma;U]
 =1/2 q_Sigma Lambda q_Sigma-q_Sigma U_Sigma,eff
                         -1/2 U_bulk G_bulk^D U_bulk,
pi_out=Lambda q_Sigma-U_Sigma,eff.                        (H26)
```

The superscript D fixes the interior inverse at that segment's prescribed
cut data. In the contour exponent `exp(-I_E+iS_+-iS_-)`, use the weighted
action `I_C=I_E-iS_++iS_-`. Its join condition is

```text
sum_segments c_a pi_out,a + delta I_joint/delta q_Sigma=0,
c_E=1, c_+=-i, c_- =+i.                                  (H27)
```

All normals are outward before their variations are transported to the
same join datum. This avoids inventing an extra Wick sign in just one
momentum. If the cut permits diffeomorphisms with nonzero RT boundary
values, retain their edge/embedding data and charges or specify boundary
conditions fixing them. Quotienting them as proper gauge while retaining
their current would be inconsistent. The present records do not yet
supply the actual interacting I_joint and complete edge choice, so
(H26)–(H27) specify the missing action datum rather than assert it known.

Windows must be inserted in the unreduced source and cut action before
using conserved-source elimination. With a fixed full unconstrained
Schur map one may of course apply a window afterward **inside that map**;
what fails is commuting the window through the reduced source map or
using conservation identities after restricting the source. For local
q/c component projectors, for example,

```text
V_eff[wV]-w V_eff[V]=[w,B C^-1]V_c.                       (H28)
```

For the boundary pole, even a radial-independent smooth plane window
gives

```text
j[wM]=w j[M]-2(partial_i w)(partial_j M_ij)
                         -(partial_i partial_j w)M_ij.   (H29)
```

The actual angular windows are more general and retain the radial
integrals as well. Their derivatives are source/join data, not zeros.
The lapse/normal source components, (H8), and the face in (H24) make
this failure explicit for the original preparation.

The earlier source-quotient ambiguity can also be stated exactly.
For Rv=Lie_v g, any bilinear addition R A R^dagger is invisible on
complete conserved tests with vanishing faces. On a windowed source
`R^dagger(w Kfull)=-2(dw).Kfull` in the interior. Such additions can
therefore change window/face pairings while preserving every complete
Euclidean pairing. Not every A defines an admissible physical gauge,
but those old pairings cannot choose among them. The harmonic local
operator and its Euclidean domain now fix one full Euclidean extension;
the Lorentzian state and cut data in (H26)–(H27) are still necessary to
select its physical contour realization.

## 9. Disposition and bounded verification

The concrete accepted advance is the full, bounded Euclidean harmonic
inverse (H5), its equality to the bridged original conserved-source
response (H6), and its action-derived gauge current (H3). The actual
bare fold gauge functional is (H10), not a globally sourced replacement
for that causal difference. If matched Lorentzian cut data are supplied,
(H12) makes its Einstein-current remainder the complementary harmonic
flux plus the explicit gauge-fixing flux. It does not prove either term
vanishes or compute their original-source integral.

The action reduction identifies exactly where the eliminated constraint
contraction, induced scalar quartic term, direct preparation variation,
ordering polynomial and source boundary functional enter. They can be
counted either in the complete contour Gaussian or in its fully matched
reduced action, once. A cut made only from the free boundary-mode
covariance is not that complete reduced action. Conversely no argument
here says that modes plus correctly derived constraint/contact and edge
terms cannot reproduce the original selected term or the paper.

No Duhamel/internal-source derivative was recomputed. The outstanding
physical input is a common Lorentzian state/domain and cut/edge gluing
for this harmonic action, together with its projection or conversion to
the physical source/metric algebra. Euclidean invertibility, complete
source equivalence, and free boundary current normalization settle
different parts of that construction; none is reopened or confused
with its completion.

Verification was local and analytic. The operator/current variation,
trace blocks, gauge bridge and Bianchi identities were derived above.
The coercivity identity was checked against the older all-tracefree
proof, not tested by a new numerical campaign. An in-memory symbolic
normal-form check verified the completion of the square in (H14), the
first and second source derivatives in (H16), and the source-face
identity (H24), including the shear multiplicity. These coefficient
checks do not purport to construct the physical blocks. No script or
data artifact was created; no other file was edited.

# Sourced propagation and original cap/fold placement

2026-10-25, interval 7. Completed bounded independent sidecar; only this
new file is owned. No agents or numerical campaigns. Prior reviews
remain frozen. The calculation is at the leading gravitational-exchange
order with the original free scalar stress. All statements first concern
smooth, common regulated legs, with the same physical outer domain and
explicit RT/interface terms; no full physical-cut identity is assumed.

The constructive result is the conserved-defect particular and its
equivalent action-derived Yang--Feldman completion, P5--P10. The selected
E/L source volume is exactly -D0 in P17. The cap leg has its own source:
it supplies the second volume in P16 and the stress term in P20. A
zero-Cauchy particular supplies no new initial symplectic term. Required
initial-flux, gauge-domain and contour-placement qualifications are
explicit rather than replaced by a homogeneous-propagation assumption.

## 1. What the initial constraint does and does not provide

Write R_g v=Lie_v g to distinguish the gauge map from the mixed leg R.
Use the accepted action normalization

```
E=E_H+D F,                 (D f)_ab=nabla_(a f_b)-g_ab nabla.f/2,
F R_g=A=Box_vector-2,      div(D f)=A f/2,
S_int=+integral h:T/2,     E_H D_H^ret=2kappa identity.     (P1)
```

The [root-constraint match](holographic_bulk_initial_ward_constraint_match_20261025.md)
fixes, for its ideal matched root, F_h|_Sigma=0 and
nabla_n F_h|_Sigma=2kappa q, q_b=n^a K_C,ab|_Sigma.
The finite-jump corrections I9/I10 remain operative. Let R_h be the
homogeneous harmonic extension of the actual chosen initial metric
data: E_H R_h=0, F_h=F(R_h). In an open source-free harmonic domain
A F_h=0, but

```
E R_h=D F_h,
T_def=K_C-(D F_h)/kappa,
div T_def=div K_C-(A F_h)/(2kappa).                       (P2)
```

Here K_C is the ORIGINAL two-angle ordered Wick tensor, not its
initial normal projection and not a freely chosen conserved extension:

```
K_C,ab(Y;s)=i sqrt(2)[S_ab(W_>,+,W_<,+)-S_ab(W_>,-,W_<,-)]. (P3)
S_ab(f,g)=nabla_(a f nabla_b) g
          -g_ab[(nabla f).(nabla g)+m^2 f g]/2, m^2=-3/4.
```

Both same-c endpoint densities, the midpoint modular weight, the
original source measures and their ordering are retained. The
[source Ward review](holographic_bulk_ordered_source_ward_review_20261025.md),
W11--W18, supplies these definitions and their window/contact defects.
Here W_i,+ has phi(Y) to the left of the specified evolved endpoint,
and W_i,- has that endpoint to its left; neither is a new source.
On an open real patch the free scalar equations give div K_C=0;
at ordered insertions, artificial windows or a noncovariant finite
cutoff the corresponding defect is retained instead.

Even when div T_def=0 in the interior, a zero-data retarded physical
particular requires its initial normal flux to vanish:

```
n^a T_def,ab|_Sigma=0.                                   (P4)
```

This is precisely the full initial constraint match for R_h. The
isolated root supplies its advertised part, not automatically the
remaining constraint, finite-jump or edge terms. If (P4) fails, no
metric perturbation with zero value AND zero first normal derivative
on Sigma can correct that Einstein constraint: the Einstein constraint
on Sigma depends only on those Cauchy data. This is an exact obstruction,
not a reason to tune a new source coefficient.

## 2. Conserved-defect particular and harmonic completion

Assume for this paragraph the actual common domain gives (P4),
div K_C=0, and the homogeneous harmonic equation without a regulator
defect. On the future of Sigma define

```
p_def(X)=(1/2) integral_(future Sigma) dY D_H^ret(X,Y) T_def(Y),
E_H p_def=kappa T_def,
p_def|_Sigma=0,       nabla_n p_def|_Sigma=0.             (P5)
```

The integral uses the same causal inverse and physical boundary
realization as the original construction. A subregion restriction
requires its actual transmission/flux terms; an RT reflecting wall
is not introduced. Multiplying by a right-region indicator creates
its lateral divergence; it cannot be dropped when applying the vector
uniqueness argument. Full-Sigma evolution likewise needs the actual
complementary data, not just the right-root projection. Extending
T_def by a step at Sigma creates an
initial divergence proportional to n.T_def, so (P4) is needed in
addition to interior conservation. The Ward equation gives
A F(p_def)=-2kappa div T_def in the interior. Its initial value is
zero, and the initial Einstein constraint of a zero-data perturbation
gives nabla_n F(p_def)|=-2kappa n.T_def|=0. With the matched
homogeneous vector boundary domain, uniqueness therefore implies

```
F(p_def)=0,
E(R_h+p_def)=kappa K_C,       F(R_h+p_def)=F_h.            (P6)
```

This preserves the given initial metric data and supplies the missing
bulk source. It need not yet be in harmonic gauge. For a harmonic
representative choose

```
A v=-F_h,   v|_Sigma=0,   nabla_n v|_Sigma=0,
R_phys=R_h+p_def+R_g v.                                  (P7)
```

Since F_h|_Sigma=0, the vector equation also gives its second normal
jet zero there; hence R_g v and its first normal metric jet vanish
on Sigma. E R_g v=0, and E_H R_g v=-D A v=D F_h. Thus

```
E_H R_phys=E R_phys=kappa K_C,
F(R_phys)=0,
p_def+R_g v=(1/2) D_H^ret[Theta_Sigma K_C].               (P8)
```

The last equality is uniqueness of the same zero-data harmonic
initial-boundary problem, not a new inverse identity on arbitrary
cut domains. A v chosen in (P7) must be admissible at the physical
boundary and its RT charges must be tracked. Its existence with
those conditions is not inferred from formal inversion. If F_h| is
nonzero, this gauge choice need not preserve the original full metric
Cauchy jet. Finite Ward/jump defects also obstruct the homogeneous
uniqueness step until included in the source and initial data.

Equations (P5)--(P8) explain why simply declaring E_H R_h=0 and
matching n.E on Sigma is insufficient. They also show that a separate
conserved-defect particular plus gauge completion and the full
harmonic sourced particular are two representations of ONE evolution,
not two corrections to add.

## 3. Canonical origin, not an optional response

The [accepted canonical action dictionary](holographic_bulk_physical_action_review_20261004.md),
equations (1)--(7), fixes H_I=-integral h:T/2. Evolving the metric
observation as well as the scalar insertion gives the Yang--Feldman
operator contribution

```
h_H(X)=h_h(X)+(1/2) integral_0^t dY C_H(X,Y) T_0(Y)+...,
t=time(X),
i<[h_H(X),Q_12(s)]>_metric-evolution
       =+(1/2) integral_0^t dY C_H(X,Y) K_C(Y;s).          (P9)
```

For forward evolution the integral is the retarded initial-value
solution normalized in (P8). The physical coefficient is +1/2,
fixed by h:T/2 and the causal jump; it is not a freely appended
term intended to fix a target. The original real-fold insertion
contribution is

```
R_fold,h(X;s)=-(1/2) integral_0^s dY C_H(X,Y) K_C(Y;s),
R_fold,moving=R_fold,h+(1/2) integral_0^t C_H K_C
             =-(1/2) integral_t^s C_H K_C.              (P10)
```

The first line is a homogeneous fixed-fold extension. The last line
includes the observation's evolution. Internal imaginary preparation,
geodesic rows and initial constrained algebra remain separate pieces
of the same source; (P10) alone does not claim to contain them.
For backward evolution retain the oriented integral 0 to t and the
same causal difference, equivalently the backward initial-value
advanced solution. Never replace both signs by a forward retarded
integral with unsigned limits.

Every zero-Cauchy particular in (P5), (P8), (P9) has

```
Omega_Sigma(M,p)=0.                                     (P11)
```

This holds for the local covariant and minimal currents and for the
accepted fixed-face corner conversion when the embedding/frame data
are unchanged. The current depends on metric values and first jets;
all these slots of p vanish on Sigma. A new initial Omega cannot be
claimed from its nonzero second normal jet or its later stress source.
An independent initial edge or constraint correction is different and
must be fixed by the original source/gluing, not by (P11).

## 4. Keep the cap leg's open-Lorentzian source distinct

For the cap-first insertion define the matter stress attachment by its
operator order,

```
K_M,b(Y)=<Q_b T_matter(Y)>_0,connected.                   (P12)
```

It uses the original same-b normal/cap/heat rows and free scalar Wick
contractions. It is not the completed Euclidean metric vertex
K_E,b=K_bulk,E,b-P_bb=-T_bb. The preparation P is inserted on its
actual imaginary branches, once. On an open Lorentzian observation
patch away from ordered/path contacts, the physical operator equation
instead requires

```
E M_b=kappa K_M,b.                                      (P13)
```

The same homogeneous-plus-sourced construction applies to M_b, with
its OWN initial constraint and source. A fixed cap-first convolution
M0=+D_W K_E,b/2 is not, merely by its notation, the complete sourced
continuation or its globally matched initial data. A zero-data
particular cannot repair an unmatched initial cap constraint either.

For the action +lambda JQ, define the physical state derivative
Mhat=partial_lambda<h> and tau_J=partial_lambda<T_matter>.
At fixed-background free scalar order,

```
tau_J=-integral dJ(b) K_M,b
     =-sqrt(2) integral dJ(b) S(L_b,L_b),                 (P14)
```

with the same ordered reflected-source continuation understood.
S is bilinear, not a conjugated norm; the reflected weights occur
once. The minus is the action-source sign. The full Euclidean vertex
T_bb=-sqrt(2)S+P_bb is DIFFERENT because P belongs to the preparation.
In particular neither Mhat=M0 nor tau_J=T_bb is asserted. If the
parent's finite scalar modular identity gives K_C,mod=Lie_xi tau_J,
then E commuting with the background Killing Lie derivative gives
E Lie_xi Mhat=kappa Lie_xi tau_J ONLY once E Mhat=kappa tau_J is
established. Identification with the full gravitational modular
response, its initial data and RT charges is still a separate test.

## 5. The sourced Green identity has TWO volume terms

Keep the project's ordered covariant EH current,
omega_EH(1,2)=delta_2 theta[h1]-delta_1 theta[h2], and
delta L_EH=-(E:h)epsilon/(2kappa)+d theta. Commuting two
variations gives the off-shell quadratic identity

```
d omega_EH(M,R)=[M:E R-R:E M]epsilon/(2kappa).             (P15)
```

If the physical legs obey E R=kappa K_C and E M=kappa K_M,
the right side is (M:K_C-R:K_M)epsilon/2. On a regulated right
spacetime slab V_r[0,t], with future-oriented slices and the lateral
face carrying its outward spacetime orientation,

```
Omega_r_t(M,R)-Omega_r_0(M,R)+Phi_lateral(M,R)
   =(1/2) integral_V [M:K_C-R:K_M].                      (P16)
```

The measure in V is N dSigma d lambda. Phi_lateral includes the
outer face and regulated RT/interface face; no vanishing-lapse
shortcut discards it. Both terms on the right are required. An
initial constraint alone cannot replace E R or E M throughout V.
If epsilon_R=E R-kappa K_C and epsilon_M=E M-kappa K_M are not yet
controlled, the exact extra volume is
integral_V[M:epsilon_R-R:epsilon_M]/(2kappa).

In the minimal/harmonic current, E_H replaces E, so the corresponding
source volume also contains
-integral_V[M:D F(R)-R:D F(M)]/(2kappa). The exact corner improvement
and gauge-flux conversion in
[the frozen join review](holographic_bulk_harmonic_join_review_20261025.md),
J6/J10/J12, transport this to (P16) in the covariant or action-segment
polarization. They are not extra copies of the volume. Artificial
sewing and physical boundary counterterms retain their own prescribed
boundary forms.

If both metric corrections are zero-Cauchy particulars, then
Omega_r_0(M+p_M,R+p_R)=Omega_r_0(M,R), including the fixed-face
conversion with unchanged edge data. Thus sourced evolution is
necessary for (P16), but cannot by itself change the initial selected
residual in C12 of the
[original cut assignment](holographic_bulk_original_source_cut_assignment_20261025.md).
It neither proves Xi_Sigma=0 nor repairs unmatched initial constraints.

## 6. Exact selected E/L placement and the other source volume

Use the actual vertex positions, not the positions of the external
Q insertions, to label a diagram. Denote the parent's cap-first
Euclidean-vertex component by

```
M_E(Y;b)=M0(Y;b)=(1/2) integral_E dX K_E,b(X) D_W(X,Y),
D0(b;12,s)=-(1/2) integral_0^s dY M_E(Y;b):K_C,12(Y;s).
```

The second equality follows directly from its two canonical half
vertices; it does not use a whole-slice cutting identity. Consequently
the component of the first source volume in (P16) on the SAME fold is

```
V_E/L,selected=(1/2) integral_0^s M_E:K_C=-D0.             (P17)
```

Equivalently, substituting M_E yields +1/4 times the original
K_E D_W K_C contraction. The fixed initial current still contains
the parent's Xi_Sigma and its precise polarization corrections.
Equation (P17) gives a direct local allocation of this volume; it
does not assert that all of (P16) has been evaluated or that its
other faces vanish.

The retarded observation term (P9), when cut against M_E at a later
slice, realizes this real-vertex evolution. It is an alternative
representation of the original real-fold interaction and its
boundary/Green terms. Appending the same +D_H^ret K_C/2 as a second
independent E/L graph, while retaining the original full Dyson
observation, would double count. At the ORIGINAL initial slice it
is zero by (P11), so it supplies no new initial Omega.

Now retain the second volume in (P16). For example, insert the
original real-fold homogeneous component R_L,h=-C_H(w_s K_C)/2:

```
-(1/2) integral_(Y in V_r) R_L,h(Y;s):K_M,b(Y)
 =+(1/4) integral_(Y in V_r) integral_(Z in real fold)
                   K_M,b(Y):C_H(Y,Z):K_C,12(Z;s).        (P18)
```

Both gravitational interaction vertices Y and Z are Lorentzian.
The b scalar contractions reach the original Euclidean Q_b, but
that does not move the Y interaction vertex onto its cap. This is
L/L support at the bare two-h:T-vertex level. It is not the selected
E/L term (P17). Replacing R_L,h by its moving-observation version
changes the integration triangle, not the branch labels.

The following allocation summarizes the open-face terms, before
contact/edge limits:

| Factor in the Green volume | Locations of metric interactions | Allocation |
| --- | --- | --- |
| M_E,b : K_C,c on the real trunk | b vertex on original E cap; c vertex on L | Selected E/L, exactly (P17) |
| M_L,b : K_C,c, where M_L is metric observation evolution | b vertex on L; c vertex on L | L/L |
| R_L,c : K_M,b | c vertex on L; b vertex on L | L/L, e.g. (P18) |
| R_im,c : K_M,b, for an explicit imaginary-preparation metric vertex | c vertex on its imaginary branch; b vertex on L | Crossed imaginary/L placement; not selected b-E/c-L |
| Original b-cap metric vertex paired with a c imaginary-preparation vertex | Both vertices on their declared imaginary branches | E/imaginary-preparation sector; not the open real trunk |

For the local source contour of the primary paper, the regular/excess
split identifies T1 as E/E, T2 as the selected b-E/c-L exchange, T3
as the opposite assignment, and T4 as L/L after the specified
continuation. See the archived
[2512.11754v2, section 4.3, 4.41--4.44](../data/derived/holographic-model-audit-v1/2512.11754v2.txt).
Its figure 4 and equations 4.30--4.38 explicitly cut only the selected
one-E/one-L contribution. For the actual two-angle preparation, the
internal complex branches and geodesic rows retain their own original
positions. Calling a component imaginary/L or E/imaginary does not
prove that its entire deformed path is the paper's single local-source
T3 or T1 domain. That identification requires the parent's actual
ordered contour map. In particular, the paper's cancellation of its
bare crossed diagram is not imported as cancellation of dressed,
interlaced preparation contacts.

The preparation tensor P_bb already in M_E contributes to (P17)
once, at its Euclidean source-variation vertex. It must not also be
put into the Lorentzian matter stress K_M or tau_J. This is the
specific reason the completed Euclidean metric vertex cannot replace
the free matter source in (P13)--(P18).

The subtraction D F_h in T_def is a constraint/gauge representation,
not a new freely placed h:T interaction. F_h inherits the full
source Ward tree: real trunk, both imaginary segments, both geodesic
rows, root and lateral/regulator remainders. Their source positions
remain attached when this functional is propagated into the bulk.
Support of D F_h at a real observation point does not turn all those
antecedents into real-fold vertices. Therefore (P5) alone determines
the differential correction but cannot assign its entire value to
the selected E/L graph. The unambiguous new selected statement is
(P17); the remaining terms require those already specified branch tags.

## 7. A useful paired-volume check, with a narrow domain

There is a simple analytic check on why both volume sources are
necessary. On the same real slab 0<t<s take just the two canonical
real-vertex components, suppressing tensor/spatial integrals:

```
M_L(t)=(1/2) integral_0^t du C_H(t,u) K_M(u),
R_L,moving(t;s)=-(1/2) integral_t^s dv C_H(t,v) K_C(v;s).
```

Assume the matched causal transpose identity
C_H(t,u)=-C_H(u,t)^T and justified exchange of these regulated
integrals. Then

```
(1/2) integral_0^s dt M_L(t):K_C(t;s)
 =-(1/4) integral_(0<u<t<s) K_M(u):C_H(u,t):K_C(t;s),
-(1/2) integral_0^s dt R_L,moving(t;s):K_M(t)
 =+(1/4) integral_(0<t<v<s) K_M(t):C_H(t,v):K_C(v;s).      (P19)
```

They cancel by relabeling the identical triangle. This is a check
of these two terms in the sourced Green volume, with the same domains
and half vertices. It is NOT a proof that the full L/L Witten diagram
vanishes: it is neither that diagram's entire SK expansion nor its
ordered source/initial/edge completion. A projected kernel violating
the transpose relation, unequal windows, retained coincidence terms
or different branch prescriptions keeps the corresponding defect.
Using R_L,h instead of R_L,moving changes the triangle and cannot
use this cancellation unchanged. Omitting the M-source term would
lose even this elementary paired-volume identity.

## 8. The sourced stress term in the gauge/Noether cut

The same issue appears in the gauge conversion used near primary
equation (4.68). In the project's current and charge conventions the
off-shell identity from the
[accepted gauge-source review](holographic_bulk_gauge_source_review_20261004.md),
equations (3)--(6), is

```
omega_EH(M,R_g zeta)
 =-d chi_zeta(M)-(1/kappa) zeta_b(E M)^ab epsilon_a,
Omega_r(M,R_g zeta)
 =-integral_boundary_r chi_zeta(M)
                         -integral_r zeta_b K_M^ab epsilon_a, (P20)
```

where the second line uses E M=kappa K_M. For the physical state
derivative Mhat the source in this line is tau_J, with its action
minus, rather than the Euclidean vertex T_bb. On a future slice
epsilon_a=-n_a dSigma, the displayed stress term is
+integral_r dSigma n_a zeta_b K_M^ab. With boundary r=B-X,
the charge term is -Q_B+Q_X. These signs follow the existing project
conventions; the primary paper's printed X orientation/current cannot
be copied independently of its source sign.

For a not-yet-physical cap leg, retain (E M)/kappa in (P20), or the
explicit defect epsilon_M, rather than substituting the desired matter
stress by assertion. The formula has no assumption that zeta is Killing
or that its bulk support is confined to RT. Its dependence on the
stress throughout r is precisely why an initial constraint or a pure
boundary target does not settle this term.

The archived primary
[section 4.4, 4.66--4.73 and the paragraph following 4.73](../data/derived/holographic-model-audit-v1/2512.11754v2.txt)
retains this sourced stress-volume term and leaves its cancellation
by other matter diagrams to future work. That is a limitation of the
published processing, not permission to define the missing matter
entropy by subtracting it from a desired boundary result. This review
derives its coefficient from the action and identifies the source
which belongs there; it does not perform that cancellation.

## 9. Parent modular shortcut and exact remaining limits

With the parent's finite scalar identity and its original outer minus,
the integrated scalar source is

```
K_C,mod=-integral dJ(c) dmu_c(1)dmu_c(2) ds
                         W_midpoint(s) K_C,12(.;s)
        =Lie_xi tau_J.                                  (P21)
```

Here dmu_c is the unchanged endpoint density and xi is the specified
normalization of the background modular Killing field. No extra
ket/bra factor or replacement by a source-center angle is made. This
note uses the finite scalar/geometric identity conditionally as the
parent's separately handled input, not as a proof for the physical
graviton algebra or a finite-cutoff geometric Ward identity. Weighted
continuum limits still require their original ordered/combined bounds.

If a full response with these SAME weights obeys E R_mod=kappa K_C,mod
and a full metric state derivative obeys E Mhat=kappa tau_J, then

```
E(R_mod-Lie_xi Mhat)=0.                                  (P22)
```

This follows because xi is a background Killing vector. It is a
homogeneous EINSTEIN equation for the difference, not equality of
the legs. Only with an additional matched harmonic gauge condition
does it become a homogeneous E_H problem. Initial Cauchy data,
physical boundary charges and the RT/normal-frame domain must match
to eliminate the difference. The scalar identity alone supplies none
of those graviton identifications. Time-reflection simplifications
of the integrated scalar source do not delete the source before
its original weights have been applied.

The parent's source regularity estimate for the integrated geometric
momentum density and its own RT trace concerns the SOURCE. It does
not supply the metric response's trace or the bilinear-current limit
needed above. Likewise the auxiliary maximal/conformal constraint
blocks can have zero ADM pairing: the mean metric block is pure trace,
the modular extrinsic-curvature block is tracefree, and the other two
forced blocks vanish. That is the already known restricted pairing,
not a new full mean-graviton vanishing result. TT data, slicing,
charges/edges and the matter dictionary remain outside those blocks.
This restriction also differs from the zero-Cauchy statement (P11).

The constructive result is therefore (P5)--(P10): the same admissible
initial data acquire a uniquely normalized sourced evolution, or an
explicit initial-flux/boundary/Ward obstruction to that construction.
The selected-placement result is (P17), with the cap source retained
in (P16), its different interaction placements in (P18)--(P19), and
its required Noether stress volume in (P20). None of these zero-data
particulars provides an extra initial symplectic contribution. They
do not establish a physical full-cut kernel, remove Xi_Sigma, evaluate
the original residual, or supply a missing entropy term by subtraction.

Verification was analytic: the defect's divergence and initial flux,
the gauge map's first three Cauchy jets, the action-normalized
observation evolution, the two-variation Green identity, the two
canonical half vertices in P17/P18, and the explicitly paired
triangle domains in P19. The old root, free-mode and source numerical
checks were not rerun. Local primary text was read for the actual
regular/excess contour and sourced Noether term; its printed diagram
normalizations were translated using the already accepted action
dictionary. Only this new review was written.

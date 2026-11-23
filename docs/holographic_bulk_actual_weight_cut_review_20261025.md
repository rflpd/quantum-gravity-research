# Actual-weight charged conversion: initial cut and RT charge

2026-10-25, interval 8. Completed bounded independent sidecar; only this
new file is owned. No agents, numerical campaigns, changes to
frozen reviews, or repeats of old mode/current checks.

**Central result:** the forward proper conversion in T17 has exactly
ZERO covariant EH cut contribution at its initial time, including the
RT endpoints in the common regulated initial-slice prescription. Its
normal metric first jets change, but the resulting minimal-current
change equals the gauge-fixing current. The improvement, GHY face
curvature and area/boost contribution of this conversion are zero
there individually. This statement must not be confused with the
generally nonzero modular compensator of the charged representative.

## 1. Fixed construction, actual weights, and orientation

Use [Banach's reflecting-domain review](holographic_bulk_reflecting_tensor_domain_review_20261025.md),
T17--T20, the latest
[integrated-response results](holographic_bulk_integrated_response_results_20261025.md),
and section 6 of the
[boundary-mode modular review](holographic_bulk_boundary_mode_modular_review_20261024.md).
The actual normalized source coefficient on each prescribed bank and
chirality obeys

```
I(E)=O(E^(3/2)),       G I(E)=O(E^(3/2)(1+|log E|)), E<=1,
I(E)=O(E^(-7/2)),      G I(E)=O(E^(-5/2)),           E>=1. (AW1)
```

These are complete-source coefficients, including preparation once.
Use their original bank pairing: a lower-bank coefficient multiplies
the positive-frequency observation mode, and an upper-bank coefficient
its Lorentzian conjugate, as fixed in the
[half-cap review, section 5](holographic_bulk_halfcap_source_review_20261024.md).
No extra conjugation, reflected-source factor, or change to the
bilinear current is made. For brevity b denotes either matched I or
G I and h_chi[b] its charged mode superposition with measure dE/(2pi).
The normalized metric mode is O(sqrt(kappa) E^(3/2)) times a fixed
polynomial of degree at most two in Ez times exp(-Ez), including its
normal components. Its PBH vector coefficient has magnitude
sqrt(2kappa) E^(-3/2); a unit-f mode cannot replace this normalization.

Initially use smooth spectral cutoffs bounded away from E=0 and
infinity. Write

```
S_b=F(h_chi[b]),
A v_b=-S_b,       A=Box_vector-2,
v_b|_0=0,         partial_t v_b|_0=0,
H_b=Lie_(v_b) g,  h_H[b]=h_chi[b]+H_b.                    (AW2)
```

The vector realization and its actual-weight extension are the
separate [conversion-domain review](holographic_bulk_actual_weight_conversion_review_20261025.md).
This note does not duplicate that finite-slab existence proof. The
initial jets below follow already on every admitted spectral band and
extend with the explicit initial trace bounds in section 3.

On the original RT curve use

```
x=a tanh u, z=a sech u, a=tan(pi/8),
n=z partial_t,
m=(z^2/a)partial_z+(zx/a)partial_x,
e=-(zx/a)partial_z+(z^2/a)partial_x,
epsilon=z^-3 dt wedge dz wedge dx, epsilon(n,m,e)=+1.      (AW3)
```

Here m points out of the disk, e is its induced RT tangent, and the
positive cross-section X in boundary r=B-X has tangent -e. At the
finite outer regulator z=epsilon the RT endpoints are
x=+/-sqrt(a^2-epsilon^2). Keep the exact same curve and regulator in
the current, charge, source volume and joint. The induced RT length
measure is du.

## 2. Initial jets and the exact zero, before taking limits

All spatial derivatives of v_b and partial_t v_b vanish at t=0.
Hence the FULL first covariant jet vanishes there. The vector equation
fixes its second normal jet. For the following two displays suppress
the coefficient label and write v,H,S for that one converted leg:

```
v_a=0, nabla_a v_b=0,
nabla_n nabla_n v_b=S_b,
H_ab=0,
nabla_n H_ab=-n_a S_b-n_b S_a.                          (AW4)
```

Equivalently, in an orthonormal normal/spatial frame,

```
dot H_nn=2 S_n,   dot H_ni=S_i,   dot H_ij=0,
F(H)|_0=-S.                                             (AW5)
```

Thus initial gamma and K are unchanged, while normal metric first jets
generally change. Coordinate second vector jets satisfy
partial_t^2 v_a=S_a/z^2; the O(1/z) behavior in T20's warning is real.
It does not contradict (AW4), nor does it introduce a first vector jet
at the initial surface.

For a fixed-vector charge chi_v(M)=delta_M Q_v-i_v theta(M), both v
and nabla v enter, but no second vector derivative enters. Consequently

```
chi_(v_b)(M)|_0=0,
v_b . (E M)|_0=0,
Omega_EH,r_0(M,H_b)=0.                                  (AW6)
```

This is exact for any smooth regulated M, sourced or unsourced. The
last equality follows either pointwise from the sourced Noether
identity, or from unchanged ADM data and the face identity below.
It is not obtained by assuming M solves a homogeneous equation.
In particular the source-volume term vanishes HERE because v_b=0,
not because the cap's stress is removed.

The distinction between current polarizations is essential. At the
future slice epsilon_a=-n_a dSigma, (AW5) gives the exact densities

```
Omega_min,r_0(M,H_b)
 =-(1/(2kappa)) integral_r dSigma n_a bar M^ab S_b,
Omega_gf,r_0(M,H_b)
 =-(1/(2kappa)) integral_r dSigma n_a bar M^ab S_b.        (AW7)
```

The second index b in the integrand is a tensor index; S is the
forcing in (AW5). Explicitly, trace(dot H)=-2 n.S and
M:S_trace_reverse(dot H)=-2 n_a bar M^ab S_b. This contraction in
the minimal current gives its factor -1/(2kappa); bar H=0 and
F(H)=-S give exactly the same gauge-fixing factor. This is the complete
coefficient/sign derivation of (AW7), without a new mode calculation.
These two forms need not vanish. The frozen
[join review](holographic_bulk_harmonic_join_review_20261025.md),
J6/J10/J12, gives instead

```
Upsilon(M,H_b)|_0=0,   B_Sigma(M,H_b)|_0=0,
delta_H A|_0=0,        delta_H eta|_0=0,   Omega_J(M,H_b)=0,
Omega_EH=Omega_min+integral Upsilon-Omega_gf=0,
Omega_action,phys=Omega_EH-integral B_Sigma+Omega_J=0.     (AW8)
```

The algebraic improvements vanish because H_b|_0=0. At fixed faces
the area and boost variations vanish for the same reason. Allowing
the embedding/frame to transform with this particular v_b gives the
same result since its value AND first vector jet are zero. No relative
frame boost has been added independently. The nonzero normal metric
jets are canceled by the gauge-fixing flux in (AW7), not by an
uncomputed RT charge or a compensating Hayward term.

Applying (AW6) to both converted legs yields

```
Omega_EH,r_0(h_H[b1],h_H[b2])
             =Omega_EH,r_0(h_chi[b1],h_chi[b2]),
Omega_action,phys,r_0(h_H[b1],h_H[b2])
             =Omega_action,phys,r_0(h_chi[b1],h_chi[b2]). (AW9)
```

The cross term between the two H's also vanishes. A comparison made
only with the minimal harmonic current would miss (AW7). The labels
b1,b2 can be the actual I and G I in their prescribed order.

## 3. Actual-weight initial limits, including both RT endpoints

Put ell(z)=1+|log z| for 0<z<min(1,a). The mode polynomials and
(AW1) give absolute estimates on bounded x,t intervals. At t=0,

```
|h_chi[I]|_frame+|nabla h_chi[I]|_frame <= C z^2 ell(z),
|h_chi[G I]|_frame+|nabla h_chi[G I]|_frame <= C z^2 ell(z),
|S_I|_frame+|S_(G I)|_frame <= C z^2 ell(z).               (AW10)
```

Here a frame is any uniformly related AdS orthonormal frame, including
(n,m,e) on RT. The bounds deliberately retain a harmless logarithm
for I. For example the coordinate metric integrals have UV weights
E^(3/2) I=O(E^-2) and E^(3/2)G I=O(E^-1), respectively.
One extra coordinate derivative has weights O(E^-1) and O(1);
exp(-Ez) bounds these by O(ell(z)) and O(1/z). Multiplication by
the geometric derivative and frame factors gives (AW10).

T18 is also explicit enough to bound the changed jets. After the
normalized PBH factor E^(-3/2), the coordinate gauge forcing has
forms

```
S_i ~ z integral dE E^(3/2) b(E) P_i(Ez) exp(-Ez+i p x),
S_z ~ z^2 integral dE E^(5/2) b(E) P_z(Ez) exp(-Ez+i p x).
```

Thus S_i[I]=O(z), S_z[I]=O(z^2 ell), while
S_i[G I]=O(z ell), S_z[G I]=O(z). Multiplying by the frame's z
factor proves the last line of (AW10), including the weaker GI radial
bound. It would be incorrect to extend the fixed-band S_z=O(z^2)
claim uniformly to the whole GI coefficient without this estimate.
The IR integrals converge with their allowed E^(3/2) log E behavior.

On the bounded initial disk, dSigma=z^-2 dz dx. The absolute densities
of (AW7), and of either original charged metric current, are bounded
by C z^2 ell(z)^2 dz dx. Their lower-face tails are consequently
O(epsilon^3 ell(epsilon)^2). This proves the common initial cut limit
for the actual weighted charged sector; it is stronger than citing
only coefficient L2 or graph-norm membership.

At every spectral and spatial regulator, the charge and corner terms
in (AW6)/(AW8) are IDENTICALLY zero on the whole initial RT curve,
including its regulated endpoints. Hence

```
lim_(spatial/spectral cutoffs) [conversion contribution at t=0]=0. (AW11)
```

There is no boundary-layer endpoint defect in this initial-first
prescription. Even for an arbitrary regulated full M0 whose individual
continuum cut is not yet established, the regulated DIFFERENCE is
zero. That does not prove the two individual unregulated cuts exist.
For the actual charged I/GI sector their existence follows from
(AW10) as just shown.

A different operation, taking z->0 on a positive-time family before
t->0, is not the definition of this initial cut. T20 explicitly
precludes silently interchanging those limits. The finite-slab energy
theorem alone is not continuity of a first-derivative codimension-two
charge. No unspecified positive-time corner defect is carried over
as a nonzero initial contribution; a proposed identification with that
other limiting procedure would require its own equality of limits.

## 4. Signed sourced charge and what the zero does not remove

The exact covariant identity on this oriented initial region is

```
Omega_EH,r(M,Lie_v g)
 =-integral_B chi_v(M)+integral_X chi_v(M)
       -(1/kappa) integral_r v_b(E M)^ab epsilon_a,
epsilon_a|_r=-n_a dSigma.                               (AW12)
```

If E M=kappa tau_M, the volume term is
+integral_r dSigma n_a v_b tau_M^ab. The normalization and orientation
are those of the
[accepted sourced Noether identity](holographic_bulk_gauge_source_review_20261004.md),
equations (3)--(6). For a cap-first physical correlator tau_M is its
ordinary Lorentzian matter attachment K_M; for the physical metric
state derivative it is tau_J with the original action-source minus.
The completed Euclidean preparation tensor T_bb, containing P, is
not substituted for this stress. For a bare leg without the physical
equation established, retain E M/kappa in (AW12).

For the T17 conversion, v and nabla v vanish on the ENTIRE initial
slice. Both the charge and the volume in (AW12) therefore vanish
separately, including the outer face. No sourced contribution is left
unassigned to this conversion. Properness at infinity alone would
not establish this; its full zero first vector jet does.

The modular-transport compensator of the original charged
representative, computed in M6 of the boundary-mode review, is a
different vector and need not vanish on RT. It retains (AW12), its
source volume, and its original bank/generator normalization. The
zero proved here does not erase that compensator, a charged initial
edge transformation, or the physical constrained part of M0,R0.
Likewise the sourced-propagation review's selected volume -D0 is
already allocated to the original E/L contraction. Nothing in
(AW6)--(AW12) appends another copy of it.

## 5. One concrete remaining physical datum in the selected residual

The conversion is now removed from the list of possible unknown
initial contributions. A minimal still-unassigned physical quantity
is the initial STATE/EDGE contribution to the original mixed
commutator and its canonical jet, after subtracting the already
included fold, preparation and constrained initial pieces. Denote
that unassigned contribution by delta R_Gamma. Its explicit entry
in the original residual is

```
-Omega_r_0(M0,delta R_Gamma).                            (AW13)
```

This identifies a specific term, not a proposed value for it. The
same initial sewing variation can also change the cap leg and produce
an associated original-contour contact: those belong to the existing
delta M and d_add slots of C12, including its cross term. They cannot
be discarded or counted again as a gauge-conversion correction.
Nor is (AW13) asserted to be the only uncomputed term in that ledger.

Its source-dependent Ward projection is already explicit in W21--W24
of the [ordered source review](holographic_bulk_ordered_source_ward_review_20261025.md):

```
B_Gamma[v]=delta_v I_Gamma+G_after I_Gamma-I_Gamma G_before,
I_Gamma=mu_Gamma exp(-I_joint) delta_matching,
Gamma_Gamma,c[v]=Z^-1 integral [P_c(y)-<Q_c>]
                                      U2 B_Gamma[v] U1,
P_c(y)=[(ell_eff,c y)^2+C_D,c-C0_cc]/sqrt(2).              (AW14)
```

All actual source rows, both endpoints, original J weights, and
shared metric/matter/ghost/edge variables are retained. The formula
must be used on the two appropriate ordered contours for the mixed
commutator. Its metric response, rather than a freely chosen surface
constant, supplies delta R_Gamma. Knowledge of the root's density
and momentum Ward charge fixes a constraint projection; it does
not determine this complete initial operator bracket or its RT
algebra. The separate actual-constraint-trace calculation is not
repeated here.

There is a precise distinction concerning whether this datum can be
fixed by a change of variables:

* For a FULLY specified, covariantly regulated global path integral,
  with its measure, original prepared state and all transmitted
  fields, an artificial cut has an induced sewing kernel. A matched
  change of variables determines its interface/state variation.
  At finite Gaussian level this is a Schur complement and determinant
  calculation. There is no independently adjustable extra edge term
  with which to fit the answer.
* This global identity does not itself define the physical RIGHT
  gravitational observable algebra and its state/trace. One must
  specify which dressed observables and surface charges belong to
  that algebra, and which shared variables are fixed, integrated or
  quotiented. The corresponding trace/sewing measure is then induced
  by that specification and the original theory. EH+GHY and the
  area/boost joint fix canonical coefficients and momentum matching;
  they do not alone select that subregion algebra or its edge trace.

Thus the necessary datum is independent of the local canonical-action
calculation, but need not be external physics or an arbitrary new
coupling: it can be CONSTRUCTED by identifying the actual right/edge
restriction of the original prepared theory and deriving its induced
I_Gamma. If the parent declares global transmission as its regulator,
it still needs that identification before its fully sewn Gaussian
identity is a proof of the selected physical right-cut identity.

The elementary state cancellation makes the dependency visible.
For an actually matched change of cut basis,

```
delta rho0=-[G_v,rho0],
Tr(delta rho0 Q_s)=+<[G_v,Q_s]>,                          (AW15)
```

which cancels the original open-root term -<[G_v,Q_s]>. This is
not available while holding that state/trace fixed, or before its
gravitational right/edge trace has been identified. For the particular
zero-first-jet conversion of this review the initial physical
ADM/matter/edge generator and joint variations are themselves zero.
The changed auxiliary harmonic momenta are accounted for by (AW7);
they do not manufacture the nontrivial physical root/state cancellation
in (AW15).

The next dependency is therefore concrete: identify the physical
right/edge algebra and induced I_Gamma for the original source;
differentiate that SAME sewing kernel with the conditional insertion
(AW14); obtain its initial metric commutator/canonical data; and place
their contributions in C12 once. This note neither inserts matter
entropy by target subtraction nor declares the remaining residual
zero. Its completed result is the exact initial-cut invariance
(AW6)--(AW11), with the source/edge term now separated from that
conversion unambiguously.

The derivations were analytic. The normal-jet contraction establishing
(AW7) is printed explicitly; no symbolic mode replay or numerical run
was used. The actual coefficient endpoint estimates control the
initial charged-sector current, while the global finite-slab map
remains the separate domain review's task. Only this new review was
written.

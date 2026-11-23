# Constraint Operator and the Interacting Cut

October 4, 2026. Completed bounded internal AI mathematical review, not
external peer review. Only this new sidecar is written. No parent numerical
tests or reports were executed, and no frozen files were modified.

## Bounded Conclusion

The proposed vacuum-to-two-scalar construction has the correct ordered-pair
normalization for the fixed canonical minimally coupled scalar and
`Q=:O^2:/sqrt(2)`. It gives a legitimate leading, weak matrix-element
realization of a matter-dependent constrained metric on the regular,
nonrotating, global axisymmetric domain. Agreement with the frozen `H[F]`
response would be meaningful independent evidence for that particular
prepared metric leg, not a new physical one-graviton amplitude.

There are two important domain qualifications: zero total angular momentum
alone does not exclude a local angular current, and normal ordering does
not turn a coincident stress tensor into a pointwise Hilbert-space operator.
The actual reflection-even source and its positive preparation gap address
these qualifications for the matrix elements considered here. They do not
construct the whole interacting operator algebra.

Appendix E does include interactions in the mixed response and distinguishes
Euclidean preparation from real-time insertions. Thus a nonzero constrained
metric is not by itself a contradiction of (4.37)-(4.38). The unresolved
step is whether the kernel and initial/boundary data used in (4.31)-(4.36)
reproduce that interacting response after imposing constraints. The next
discriminant is an explicit initial constraint commutator, stated below,
not another separated inverse test or another fitted normalization.

## Fixed Normalization

Use AdS radius one, global coordinates `(t,r,phi)`, and

```text
A=1+r^2,   g0=-A dt^2+dr^2/A+r^2 dphi^2,   phi ~ phi+2pi,
S_m=-1/2 integral sqrt(-g) [(nabla phi_free)^2+m^2 phi_free^2],
m^2=-3/4,   Delta=3/2,   [a_I,a_J^dagger]=delta_IJ.                (1)
```

The mass and quantization, minimal coupling, and unit boundary two-point
normalization are fixed inputs, not consequences of fitting the metric.
The [source argument](holographic_bulk_source_argument_20261001.md) and
[source implementation](../scripts/holographic_bulk_source.py) give

```text
phi_free(X)=sum_I [u_I(X)a_I+u_I(X)^* a_I^dagger],
I=(p,q), omega_I=Delta+p+q, ell_I=p-q,
u_I=e^(-i omega_I t+i ell_I phi) R_(min(p,q),abs(ell_I))(r),
c_pq=sqrt((Delta)_p (Delta)_q/(p! q!)),
sqrt(2pi) lim_(r->infinity) r^Delta R_I(r)=c_I.                    (2)
```

The Jacobi radial modes have unit Klein-Gordon norm. The boundary field
with the stipulated unit two-point coefficient is therefore
`O=sqrt(2pi) lim r^Delta phi_free`, not the unrescaled extrapolate.

For the actual compact source define

```text
M_c(E)=e^(-E/2) integral_0^2 exp(-(1+E)s-1/s-1/(2-s)) ds,
|psi_1> = 1/2 sum_(I,J ordered) K_IJ a_I^dagger a_J^dagger |0>,
K_IJ = -sqrt(2) c_I c_J M_c(omega_I+omega_J)
                         delta_(ell_I+ell_J,0).                  (3)
```

The minus sign is the derivative of the Euclidean source exponential.
The factor `sqrt(2)` uses the normalized composite `Q=:O^2:/sqrt(2)`.
Changing to the paper's unnormalized `:OO:` requires changing the source
or this factor consistently. The original `pair_kernel` helper uses the
older noncompact moment; this task must use `compact_moment`, as in (3).

The full shell at energy `3+2k` is
`I=(p,q), J=(k-p,k-q), 0<=p,q<=k`. This sums opposite angular momenta,
not just modes of zero individual angular momentum. The ket norm is
`||psi_1||^2=(1/2) sum_ordered |K_IJ|^2`. The positive gap implies
`M_c(E)<=C exp(-E/2)` and all polynomial energy moments of this norm
are finite. This is a continuum statement independent of a shell cutoff.

## The Stress Matrix Element

To avoid confusing tensor and oscillator indices, use `mu,nu` for tensors.
With parentheses denoting symmetrization with factor one half, define

```text
S_munu(u,v) = partial_(mu u partial_nu) v
             -g_munu/2 [(nabla u).(nabla v)+m^2 u v].             (4)
```

The annihilation-annihilation term of `:T_munu:` is
`sum_ordered S_munu(u_I,u_J) a_I a_J`. The two bosonic contractions
cancel the `1/2` in (3), so

```text
<0|:T_munu:(X)|psi_1> = sum_ordered K_IJ S_munu(u_I,u_J),
T1_munu(X) = d/dlambda <T_munu>_(lambda)|_0
           = 2 Re sum_ordered K_IJ S_munu(u_I,u_J).                (5)
```

There is no additional factor two for unordered distinct pairs on top of
this ordered sum. Explicitly, with normalized pair state
`|IJ>=a_I^dagger a_J^dagger|0>/sqrt(1+delta_IJ)`,

```text
<0|:T_munu:|IJ> = 2 S_munu(u_I,u_J)/sqrt(1+delta_IJ).              (6)
```

The coefficient of that state in an unordered expansion of (3) is
`K_IJ/sqrt(1+delta_IJ)`. Equations (5)-(6) check both distinct and
identical pairs. Vacuum normal ordering also makes the linear state
normalization correction zero in this leading scheme.

The differential identity

```text
nabla^mu S_munu(u,v)
 = 1/2 [(Box-m^2)u partial_nu v+(Box-m^2)v partial_nu u] = 0        (7)
```

holds for each pair. This is the conservation input for the time
constraint; conservation need not be inferred from agreement with `H[F]`.
The minimal stress operator is not generally traceless. Tracelessness of
the particular local double-trace source leg is a special matrix-element
identity, not an operator identity for all pairs.

### Same Modes Do Not Fix the Stress

Keeping the effective KG mass fixed while adding a nonminimal curvature
coupling changes the stress. On AdS3 an allowed conserved improvement has
the form

```text
Delta T_munu = xi (g_munu Box-nabla_mu nabla_nu-2g_munu)
                           :phi_free^2:.                        (8)
```

Its divergence vanishes because `R_munu=-2g_munu`. Such a change can be
obtained by a curvature coupling with a compensating bare mass shift.
It leaves the KG spectrum unchanged but changes (5) and the constrained
metric. Thus a check of frequencies or KG residuals alone cannot fix this
normalization/domain issue. The frozen minimally coupled action excludes
(8); it must remain explicit in the operator claim.

## Weak Domain and the Preparation Gap

`:T_munu(X):` is an operator-valued distribution. Vacuum normal ordering
removes the vacuum contraction, not every ultraviolet domain issue. A
precise initial domain consists of finite linear combinations of finite-mode
Fock states, with stress matrix elements interpreted as distributions, or
with spacetime test functions. The analytic source tangent in (3) permits
smooth vacuum-to-source matrix elements and their derivatives. This does
not assert that unsmeared `T(X)|0>` or `C[T](X)|0>` has finite norm.

Here the spatial integrals needed for these particular matrix elements
have a direct gap-controlled bound, without using `H[F]`. Let
`sigma=-tau_source in [1/2,5/2]`, and define the free mixed kernel

```text
B_sigma(X;phi_s)=sum_I c_I u_I(X) e^(-sigma omega_I-i ell_I phi_s)
 = (1/sqrt(2pi))
   [2(sqrt(A) cos(t-i sigma)-r cos(phi-phi_s))]^(-Delta).          (9)
```

The branch is the continuation of the positive-frequency sum, not a
new principal-branch choice at each time. The normalization is checked
at `r=0`: the sum is
`(1/sqrt(2pi)) e^(-Delta(sigma+it))
 (1+e^(-2(sigma+it)))^(-Delta)`. The expression in (9) is the regular
global scalar bulk-boundary solution with the extrapolate in (2).

For real `t`, `v=r/sqrt(A)` lies in `[0,1)`, and

```text
|cos(t-i sigma)-v cos(theta)| >= cosh(sigma)-1
                              >= cosh(1/2)-1 > 0.                (10)
```

For example, minimize
`(cos(t)cosh(sigma)-a)^2+sin(t)^2 sinh(sigma)^2` over `a in [-1,1]`;
its minimum is `(cosh(sigma)-1)^2`. This also gives a neighborhood for
time derivatives by decreasing the positive gap slightly. Writing (9)
as `A^(-Delta/2)` times a smooth bounded function of `v,t,theta,sigma`
proves, for `r>=1`,

```text
B_sigma, partial_t B_sigma, partial_phi B_sigma = O(r^-3/2),
partial_r B_sigma = O(r^-5/2).                                  (11)
```

The same weighted bounds hold for any fixed number of time derivatives.
The constants are uniform on the actual compact source support. Summing
the modes first on bulk compact sets is justified by the exponential
energy damping and polynomial mode/derivative bounds. The summed kernel
then provides the boundary estimate (11); no interchange of an unbounded
radial integral with a merely pointwise numerical shell limit is needed.

The stress in (5) can equivalently be written

```text
T1_munu = -2sqrt(2) Re integral d sigma j_c(-sigma)
                    integral d phi_s/(2pi) S_munu(B_sigma,B_sigma).
                                                                    (12)
```

This is just free Wick contraction, not a reconstruction from `H[F]`.
Equations (11)-(12) imply

```text
T1_tt=O(r^-1),  T1_rr=O(r^-5),  T1_tr=O(r^-4),
r T1_tt/A=O(r^-2),
r (T1_rr+T1_tt/A^2)=O(r^-4).                                    (13)
```

Thus the radial constraint integrals and the required time derivatives
converge for this source. Smooth Cartesian behavior and angular averaging
give `T1_tr=O(r)` at the center. There is no coincident boundary insertion
in this estimate: the preparation remains separated from the initial
Lorentzian slice by a fixed positive gap. It does not settle boundary
source collisions, interacting composite renormalization, or the original
six-dimensional contour common limit.

## The Constraint Map and Its Domain

Let `mathcal T` denote the angular average of the minimally coupled
normal-ordered stress, followed by the parity-even projection under
`phi -> -phi` (including the tensor-index transformation). Equivalently,
take its matrix elements in the actual reflection-even preparation.
Thus `mathcal T_tphi=mathcal T_rphi=0`; this is not the entire angular-
average operator. Below `T` is this restricted source. Define the
following linear maps as weak matrix-element integrals:

```text
a[T](t,r) = -16pi integral_0^r s T_tt(t,s)/A(s) ds,
b[T](t,r) = -8pi integral_r^infinity
                         s (T_rr(t,s)+T_tt(t,s)/A(s)^2) ds,
C_rr[T]=-a[T]/A^2,   C_tt[T]=-a[T]-2A b[T],
C_tr=C_phiphi=0.                                                (14)
```

These are the perturbations of
`ds^2=-(A+G a) exp(2G b)dt^2+dr^2/(A+G a)+r^2dphi^2`.
The fixed boundary conditions are `a(t,0)=0` (regular center) and
`b(t,infinity)=0` (fixed boundary clock). The angular equation is not a
license to choose `T_phiphi` arbitrarily: the source must satisfy all
components of stress conservation.

Stationary-background energy conservation gives exactly

```text
partial_t(T_tt/A) = (1/r) partial_r(r A T_tr),
a_t = -16pi r A T_tr,                                           (15)
```

where the lower-limit flux vanishes for a regular source. Thus imposing
only the two radial integrals but independently choosing `T_tr` can fail
the Einstein equations. For conserved, regular stress, (15) supplies the
mixed equation. Once the `tt,rr,tr` equations hold, the radial linearized
Bianchi identity fixes the remaining angular Einstein equation for `r>0`;
smoothness extends it to the axis. In these conventions

```text
E^(1)[C[T]]=8pi T.                                              (16)
```

In the diagonal vacuum problem `a_r=0` and (15) imply that the possible
homogeneous mass constant is time independent. Center regularity sets it
to zero. A homogeneous `b(t)` is removed by the fixed clock. This is the
relevant uniqueness statement for (14), not a global classification of
all gauges or all angular sectors.

There is a useful distinction between a homogeneous mass mode and a
sourced boundary mass. The normal-ordered free Hamiltonian is

```text
H0=2pi integral_0^infinity r :T_tt:/A dr,
a[T](infinity)=-8 H0.                                          (17)
```

Vacuum-to-two-particle matrix elements of `H0` vanish because
`H0=sum_I omega_I a_I^dagger a_I`; hence the actual first tangent has
`a_infinity=0`. General one-particle diagonal matrix elements have
nonzero `H0` and nonzero sourced `a_infinity`. Imposing zero boundary mass
on the *entire* operator map, in addition to regular center, would wrongly
exclude ordinary matter excitations. Equation (17) is not a free mass
oscillator and does not contradict the earlier sector review.

A number state `|n,ell>` with `ell!=0` has an angularly invariant stress
expectation but nonzero angular momentum. Its energy still tests the
mass relation (17), not a complete diagonal metric: the full rotating
response needs `g_tphi`. For a complete parity-even one-particle stress
example use `ell=0`, or the equal incoherent mixture of `+ell` and
`-ell` at fixed radial level. Their axial currents cancel while their
positive energies agree. This distinction is also required when
interpreting the parent's one-particle energy counterchecks.

### Rotation Alone Is Insufficient for Diagonal Areal Gauge

Consider `a_(n1,+ell)^dagger a_(n2,-ell)^dagger|0>`, with
`ell!=0` and `n1!=n2`. Its total angular momentum is zero, but

```text
S_tphi(u_I,u_J)=ell (omega_J-omega_I) u_I u_J/2                   (18)
```

need not vanish locally. A frame-dragging component would be required.
The actual source is also invariant under `phi -> -phi`; its pair
coefficients and radial modes pair each term with its reflected partner,
canceling `T_tphi` and `T_rphi`. This justifies (14) for this source.
It would be incorrect to obtain (14) for all `J=0` states by symmetry
alone, or to delete each nonzero-spin scalar mode before forming pairs.

## Which Operator Is Being Identified?

For a metric perturbation, not a canonically rescaled graviton, the
schematic reduced-variable expansion relevant to these matrix elements is

```text
g_hat-g0 = gamma h_free^can + G C[:T_free:]
           + gauge/boundary and other higher-field terms,
gamma=sqrt(32pi G),
h_can = h_free^can + gamma C[:T_free:]/(32pi) + ... .              (19)
```

The displayed `C` is only the nonrotating axisymmetric matter sector.
It is not a covariant formula for the full nonlinear metric operator.
Pure-gravity terms at the same formal order, state dressing, and other
angular sectors are not identified by (19). An interacting state/operator
split may redistribute contributions between these terms; it must not
count the same constraint response twice.

For the convention (1), variation of the matter action is
`delta S_m=(1/2) integral sqrt(-g) T^munu delta g_munu`.
The canonical cubic coupling is therefore
`gamma/2 integral sqrt(-g0) h_can_munu T^munu`, with consistent
Hamiltonian conventions. The paper writes `integral T^ab h_ab` in
(4.24) and normalizes modes with the gravitational symplectic form in
(4.32). One must translate its vertex/mode convention; that schematic
vertex alone does not determine a new factor for (19). The invariant
normalization test here is (16), equivalently
`E^(1)[delta g]=8pi G delta<T>` as in its (2.1).

The [global sector review](holographic_bulk_graviton_sector_review_20261004.md)
proves that the actual tangent has zero overlap with every regular free
global single-boundary-graviton mode. It does not set
`<0|C[:T:]|psi_1>` to zero. Equations (5) and (14) determine precisely
that different matrix element. If all individual pair matrix elements
are specified, they define the vacuum-to-two-particle block of this
weak operator. Agreement for only one smeared source verifies only that
smearing, not the other particle-number blocks, commutators, or dressing.

Even a successful independent Fock sum and constraint reconstruction
against the frozen `H[F]` metric would therefore not establish
`G_abcd=sum_physical_modes f_ab f_cd^*`, nor identify a Euclidean inverse
with the physical Hilbert-space projector or a complete SK contour.

## Appendix E: What Is Already Included

The local primary text is
[2512.11754v2](../data/derived/holographic-model-audit-v1/2512.11754v2.txt).
Its (4.31)-(4.33) use homogeneous free graviton modes to cut a bulk
propagator; (4.35)-(4.38) identify the resulting convolutions with mixed
Euclidean and causal metric responses. Appendix E explicitly explains
the first interaction correction to `<[h(0),Q(s)]>` for `s>0`:

1. Pull down an interaction on the real-time contour between `0` and `s`.
   The two fold branches and the two commutator orderings give a product
   of matter and graviton commutators.
2. Euclidean interaction insertions cancel for this causal expression
   in the perturbative construction given there.
3. They do not cancel in the mixed Wightman function. Euclidean
   preparation insertions must be retained for that function.

This is an interacting-field account, not a statement that the mixed
response is a zeroth-order free expectation. The Euclidean segments are
complex preparation, not an ordinary real-time interval `t<0` that can
be replaced by the same retarded integral without specifying a contour.

The archived extracted text writes the second factor in its informal
product as `<[h_ab(0),T_ab(t)]>`. Taken literally in the uncoupled free
Fock factors this would vanish. The contraction of a `T h` vertex and
equation (4.36) require the graviton commutator `<[h(0),h(t)]>` instead.
The domain issue here does not depend on treating that displayed label
as a substantive result; the meaningful intended convolution is the
matter commutator times the graviton commutator.

## The Initial Constraint Term to Match

An interaction-picture calculation makes the missing identification
precise. Define the cubic Hamiltonian by `H_int(t)=gamma V(t)` and
`U(s,0)=T exp(-i gamma integral_0^s V(t)dt)`. Then

```text
Q_H(s)=Q_0(s)+i gamma integral_0^s [V(t),Q_0(s)]dt+... .           (20)
```

At the initial slice, in reduced variables realizing (19), the leading
commutator of the *metric* with `Q` contains

```text
<[delta g(0,X),Q_H(s)]>
 = i gamma^2 integral_0^s
       <[h_free^can(0,X),[V(t),Q_0(s)]]>_0 dt
   + G <[C[:T_free:](0,X),Q_0(s)]>_0
   + operator/dressing/contact terms at this order.              (21)
```

Spatial integrations in `V` are understood. Equation (21) fixes the
commutator sign by (20); it does not presume that this reduced Hamiltonian
and the paper's gauge-fixed variables have already been matched. Its
first term is the usual post-initial interaction mechanism. Its second
term is initial constrained data. For a c-number linear map `C` with
the domain and boundary conditions of (14), that second term is

```text
R_con(0,X;s)=G C_X[ <[:T_free:(0,x),Q_0(s)]>_0 ].                 (22)
```

For the initial mixed Wightman leg the corresponding term is

```text
W_con(0,X;tau)=G C_X[ < :T_free:(0,x) Q_0(tau)>_0 ].              (23)
```

These are statements about unsmeared mixed matrix elements interpreted
distributionally, or their admissible smearings. The prepared-state
calculation (5) tests a Euclidean smearing of (23), not automatically (22).
In the reflection-even zero-angular-momentum projection the regular
physical free-graviton term is absent, while the constrained operator can
have vacuum-to-two-scalar matrix elements. Using only a physical free-mode
commutator and zero initial particular data then cannot represent a
nonzero (22).

A simple spectral diagnostic shows why (22) is real information. For a
normalized pair `|IJ>` of energy `E=omega_I+omega_J`, define
`c_IJ(X)=<0|C(0,X)|IJ>` and `q_IJ=<IJ|Q_0(0)|0>`. Its contribution to
the vacuum commutator is

```text
c_IJ q_IJ exp(i E s) - (c_IJ q_IJ)^* exp(-i E s).                 (24)
```

For real nonzero coefficients this is `2i c_IJ q_IJ sin(E s)`.
It may vanish at equal time while its time derivative is nonzero. Thus
matching an equal-time value alone does not match the initial commutator
jet or a causal response. This diagnostic needs no free `m=0` graviton.

Equations (22)-(23) specify a required **matching term**, not permission
to add a second copy to the frozen off-shell calculation. A constrained
or gauge-fixed propagator, instantaneous Hamiltonian term, boundary
dressing, or initial contour data may already encode it. In a genuinely
reduced description, (22) is explicit. In another description, the next
test is to locate its image with its sign and boundary data. Appendix E's
Euclidean cancellation cannot simply be reused to delete an initial
matter-dependent operator term without this change-of-variables check.

Nor is (22) by itself the full missing SK correction: the intrinsic
renormalized `Q` map, contact terms, and gauge/boundary completion in
(21) are not fixed by this review. The source's gap controls the prepared
Wightman matrix element; it is not a proof of all causal contour limits.

## Nonlocality and the Restriction After (4.48)

The map (14) is spatially nonlocal at equal global time. In particular
`C_tt=-a-2A b` contains the integral of
`T_rr+T_tt/A^2` from the observation radius to infinity. Its commutator
with another operator samples commutators over that radial support, not
only at the observation point. Angular averaging itself also broadens
support. Local microcausality of the free scalar is therefore insufficient
to infer pointwise spacelike commutator support for this reduced metric
component.

After (4.48) the paper restricts the complete initial slice to the homology
surface using spacelike vanishing of its mixed causal metric propagator.
One must not import that property into `C_tt` merely from equality of
one prepared leg. A physical field/gauge transformation, its constrained
brackets, and its boundary dressing must be matched before making that
restriction. Testing the original pointwise support also requires the
appropriate unprojected completion; an angularly averaged operator is
already a different smearing.

Nonlocal support of the defining integral is not by itself a proof that
the completed commutator is nonzero in a forbidden spacelike region.
Conservation, other components, dressing, or boundary terms could produce
cancellations. Conversely, such cancellations have not been established
by the prepared stress/metric comparison. This is an unresolved physical
operator-locality issue, not a demonstrated failure of the paper.
The finite boundary current and initial matter contribution (22) must
remain in the proposed field-map test. No new commutator computation is
undertaken here.

## Inhomogeneous Cuts and Surface Charges

For clarity, take physical metric perturbations `k_1,k_2` and the
Einstein-Hilbert current convention
`omega=delta_1 theta[delta_2]-delta_2 theta[delta_1]`. In the bulk,

```text
div omega_grav(k_1,k_2)
 = (k_2.munu E^(1)_munu[k_1]-k_1.munu E^(1)_munu[k_2])/(16pi G)
 = (k_2.munu T1_munu-k_1.munu T2_munu)/2                         (25)
```

when `E^(1)[k_i]=8pi G T_i`. Indices in these contractions are raised
with the background. The associated density/volume form is understood.
With the opposite convention for `omega` both signs reverse together.

Thus a homogeneous mode-completeness identity cannot be applied to two
particular sourced legs without the volume term in (25), their initial
data, and boundary fluxes. A finite surface where an areal-gauge vector
does not vanish can carry a charge even if the vector vanishes suitably
at conformal infinity. This remains true at the QES. Coincident normal
ordering does not fix those charges or the finite source-dependent
boundary counterterm scheme.

This explains the logical limit of the new comparison: leading operator
matrix elements can establish the prepared constrained geometry without
identifying the physical gravitational spectral cut. They cannot turn
the earlier ordered compact zero into a completed common-limit,
modular, or entropy calculation.

## Accepted, Conditional, and Open

**Derived here:** the factors and sign in (3)-(6), pairwise conservation,
the gap-controlled bounds (9)-(13), the time-constraint consistency and
mass distinction (15)-(17), the angular-current counterexample (18), and
the perturbative matching requirement (21)-(24). These use the explicit
minimal action, canonical normalization, and indicated weak domains.

**Conditional leading identification:** (14) is the unique regular,
boundary-clock-fixed diagonal axisymmetric constraint response to the
specified conserved, reflection-even source. Agreement of the parent's
independent Fock construction with its frozen response would qualify the
actual prepared vacuum-to-two-scalar metric matrix element. This review
does not independently validate that new numerical calculation. The
parent reports its seven gates and replay passed; those reported outcomes
are not premises of the derivations here. The one-particle qualification
above applies even when the energy counterchecks pass.

**Not established:** the full interacting state/operator map, equivalence
of reduced and covariant contour prescriptions, the projector identity
for the off-shell kernel, all contact and QES charges, the original
six-dimensional common limit, or the full modular/entropy sum. The
[constraints results](holographic_bulk_constraints_results_20261004.md)
and [next field-identification plan](holographic_bulk_constraints_next_20261004.md)
correctly keep these separate. The smallest subsequent discriminant is
to match (22), including its initial derivative, to the exact field and
boundary prescription in (4.36)-(4.38), without double counting (23) or
assuming the support property used after (4.48).
No subsequent calculation is started by this sidecar.

## Read-Only Provenance

Primary material was already archived locally. No external search or
download was needed. Inputs checked in this review include:

```text
data/derived/holographic-model-audit-v1/2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
scripts/holographic_bulk_source.py
ccd9dd03e780b6f910565c969a2dd3d1216b73be6d4b3ea597d1b3caa60c0803
docs/holographic_bulk_source_argument_20261001.md
d6b3293d93775bb08392a1bba78253c16c12c2ea9c53c80d97b2707f81fc7d18
docs/holographic_bulk_graviton_sector_review_20261004.md
615eb8d032832b00f619c50daa38a6955db53327d7b860b82f88e555c8f45dd4
docs/holographic_bulk_constraints_results_20261004.md
8545d09fdf0b8eb36907ad94ba2d9e2d01c258299bc6b005dd2851f4245ff162
docs/holographic_bulk_constraints_next_20261004.md
58c20f76c0fd6a76100dcf46bcf162fee1c9ec5a7ac901b55158ff9bff9eee07
```

The physics statements used are standard free-field contraction,
constraint, and interaction-picture identities. No novelty or external
expert validation is claimed.

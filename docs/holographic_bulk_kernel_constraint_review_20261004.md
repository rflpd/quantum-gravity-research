# Initial Scalar Constraint Kernel: Full Space and the Wedge

Completed bounded internal analytic review, 2026-10-04. This is an AI
challenge, not external peer review or a novelty claim. Only this new
document was written. No parent numerical calculation was run.

## Bounded Decision

The proposed sign and normalization are correct. For the spatial
conformal representative `s_ij=-u gamma_ij` on the initial hyperbolic
plane, the Hamiltonian constraint is

```text
L u=16piG tau_nn,        L=Delta_H2-2.
K(X,Y)=Q_1(cosh d(X,Y))/(2pi),        L_Y K=-delta_H2(X,Y),
u(X)=-16piG integral_H2 K(X,Y) tau_nn(Y) dSigma_Y.              (1)
```

For the actual smooth probe, `tau_nn=kappa Lq/(16pi)` with
`kappa=3/sqrt(2)`. The full-space inverse gives exactly `u=kappa G q`.
Its restriction to the original half-space wedge equals the Dirichlet
image inverse. This equality uses the special fact that `q` vanishes
on the entire left side and in a neighborhood of the RT surface; it
does not follow merely from the stress source being supported on the
right. A positive compact stress source is an explicit counterexample
to that more general assertion.

The actual Euclidean prepared leg has different boundary data: its RT
value is strictly positive in the probe half-space frame. Its scalar
wedge reconstruction requires the nonzero Poisson completion derived
below. The causal probe's zero RT data cannot be transferred to that leg.

This constructs a scalar Hamiltonian-constraint response with specified
spatial gauge and boundary domain. It does not identify a complete
metric propagator, its physical Hilbert-space covariance, all momentum
data, or the kernel intended in the paper's (4.31)-(4.38). Those require
an explicit reduced/covariant field map and its boundary terms.

## The ADM Equation and Domain

On global `t=0`, equivalently plane `t_P=0`, use

```text
gamma=dr^2/(1+r^2)+r^2 dphi^2=(dz^2+dx^2)/z^2,
dSigma=dx dz/z^2,
Delta_H2=z^2(partial_x^2+partial_z^2),
E_ab=G_ab-g_ab,             E^(1)_ab[h]=8piG tau_ab.
```

The future unit normal is `n`; `tau_nn=n^a n^b tau_ab` is an orthonormal
energy component, not the coordinate component `tau_tt`. On this
time-symmetric background, for arbitrary spatial initial perturbation
`s_ij`, the Hamiltonian projection is

```text
C_perp[s]=(D_i D_j s^ij-Delta_H2 s+s)/2,
s=gamma^ij s_ij.
```

Substituting `s_ij=-u gamma_ij` gives `s=-2u` and
`C_perp=Lu/2`, proving (1)'s constraint equation. This agrees with the
initial-data convention in the
[unprojected review](holographic_bulk_unprojected_cut_review_20261004.md).
It uses no second time derivative.

The inverse in (1) is the positive Friedrichs inverse of
`-L=-Delta_H2+2` on the complete hyperbolic plane. Initially it can be
defined on smooth compact tests and extended to `L^2` sources. Its
coercive form is `integral(|Du|^2+2|u|^2)dSigma`. In particular the
homogeneous problem has no nonzero `H^1` solution on the full plane.
On the wedge we use the corresponding Dirichlet form domain `H^1_0`.
These choices fix the inverse, rather than selecting a kernel by its
separated differential equation alone.

The decaying indicial branch is `u~z^2` at a fixed finite conformal
boundary coordinate; the other branch is `z^-1`. The actual solution
below decays faster, `q=O(r^-3)`, in the global compactification. The
domain excludes extra nonnormalizable boundary data. It does not exclude
all vacuum gravitational initial data: those need not be spatially
conformal in a proper gauge with the same boundary conditions.

## Independent Green Normalization

For `Z=cosh d>1`, define the real Legendre function explicitly:

```text
Q_1(Z)=Z/2 log((Z+1)/(Z-1))-1
      =sum_(j>=1) 1/((2j+1) Z^(2j)).                           (2)
```

For a radial function, `Delta_H2=partial_d^2+coth(d) partial_d`,
or `(Z^2-1)partial_Z^2+2Z partial_Z`. Substitution in (2) gives
`(Delta_H2-2)Q_1(cosh d)=0` away from the pole. Moreover,

```text
K(d)=-(log d)/(2pi)+(log 2-1)/(2pi)+O(d^2 |log d|),
2pi sinh(epsilon) partial_d K(epsilon) -> -1,
K(d)=2 e^(-2d)/(3pi)+O(e^(-4d))              as d->infinity.   (3)
```

The pole flux establishes `LK=-delta_H2`, including its sign and unit
normalization. The mass term has zero integrated contribution in a
shrinking disk. The series in (2) proves positivity, and

```text
Q_1'(Z)=atanh(1/Z)-Z/(Z^2-1)<0
```

proves strict decrease. There is no undetermined additive constant:
`L` does not annihilate constants. The growing homogeneous solution
`P_1(cosh d)=cosh d` is excluded by the inverse domain.
An additional exact normalization check is
`integral_H2 K(X,Y) dSigma_Y=integral_1^infinity Q_1(Z)dZ=1/2`.
Indeed an antiderivative is
`((Z^2-1)atanh(1/Z)-Z)/2`, with limits `-1/2` and `0`.

Thus the scalar density-to-spatial-metric response is

```text
s_ij(X)=+16piG gamma_ij(X) integral K(X,Y) tau_nn(Y) dSigma_Y,
gamma^ij s_ij=32piG integral K tau_nn dSigma.                  (4)
```

The plus sign in (4) and the minus sign in (1) are compatible; they are
not alternate causal conventions.

## Finite-Patch Identity and Orientation

Let `Omega` be a finite piecewise smooth domain containing the fixed
observation point `X`, with outward unit normal `nu`. For a smooth `u`,
Green's second identity is

```text
integral_Omega (K Lu-u LK) dSigma
 =integral_boundaryOmega (K partial_nu u-u partial_nu K) dS.
```

Excise a small geodesic disk about `X`. Its normal, as a boundary of the
punctured domain, points toward `X`. The small-circle integral tends
to `-u(X)`. Restoring the pole gives precisely

```text
u(X)=-integral_Omega K(X,Y) Lu(Y) dSigma_Y+B_Omega[u](X),
B_Omega[u]=integral_boundaryOmega
              (K partial_nu u-u partial_nu K) dS.              (5)
```

For `Lu=16piG tau_nn`, the finite-domain spatial metric is therefore
`s_ij=16piG gamma_ij integral_Omega K tau_nn-gamma_ij B_Omega[u]`.
Discarding the boundary expression at finite cutoff changes the
solution. The same identity applies with the image kernel below.

A precise admissible exhaustion for the actual source is as follows.
Take geodesic balls of radius `R` centered at `(x,z)=(0,1)`, and for the
wedge intersect them with `x>0`. Fix `X` in the interior. First remove
the pole disk at fixed `R`, then take `R->infinity`. In global variables
`r=sinh R`, the actual scalar has

```text
q, partial_R q=O(e^(-3R)),   Lq=O(e^(-3R)),
K(X,Y), partial_R K(X,Y)=O(e^(-2R)),
length(boundary B_R)=O(e^R).                                  (6)
```

The outer flux in (5) is `O(e^(-4R))`; the volume tail has the same
order. These estimates hold uniformly in direction for this fixed
smooth probe. They follow from its compact, smooth boundary smearing
and source-free initial collar, as detailed in the unprojected review.
No unsmeared point-source or observation-to-boundary uniformity is used.
They also hold with the reflected observation point in place of `X`.

At finite `R`, piecewise smooth RT/arc corners do not supply additional
codimension-two terms to this second-order scalar Green identity. The
face integrals are still mandatory. Smoothing the corners gives the
same limit. This chosen exhaustion controls both conformal endpoints
of the RT geodesic; an arbitrary independent multi-cutoff limit is not
silently substituted for it.

### Finite Weak Form With the Bottom Retained

The [strong protocol](holographic_bulk_kernel_constraint_protocol_20261004.md)
uses the finite rectangle `D={0<x<3.7, epsilon<z<1.4}`. Keep
`epsilon>0` fixed and take the observation strictly inside or strictly
outside its closure. All derivatives of `K` below act on the integration
point `Y=(x,z)`, not on the observation point. On this initial slice the
scalar KG equation gives

```text
H_tt[q]=partial_x^2 q+partial_z^2 q-2q/z^2,
I(X)=integral_D K H_tt[q] dx dz,
W(X)=integral_D [grad_E K.grad_E q+2Kq/z^2] dx dz.              (6a)
```

There is no missing hyperbolic volume factor: `Lq=z^2 H_tt[q]`
and `dSigma=dx dz/z^2`. In Euclidean coordinate measure the kernel
equation is `(Delta_E-2/z^2)K=-delta_E`.
One integration by parts, with Euclidean outward normal `nu_E`, gives

```text
I=integral_boundaryD K partial_nuE q dS_E-W,
B=integral_boundaryD (K partial_nuE q-q partial_nuE K) dS_E,
B-I=W-integral_boundaryD q partial_nuE K dS_E.                (6b)
```

For an interior pole, `K=O(|log eta|)` and `grad_E K=O(1/eta)`
on a small Euclidean circle of radius `eta`. Its contribution to the
single integration by parts, `integral K partial_nuE q dS_E`, tends
to zero as `O(eta |log eta|)`. The weak volume integrand is locally
absolutely integrable, so no principal value or additional pole term
is needed. The value `q(X)` comes from the delta in the full Green
identity (5), not from a second added contact in (6b).

The actual source has `q` and all its jets zero on the top and sides,
because these faces are outside its support with a positive margin.
On the bottom `z=epsilon`, neither `q` nor `q_z` may be discarded.
The outward Euclidean normal there is `-partial_z`. Consequently

```text
B=integral_bottom (q K_z-K q_z) dx,
I=-W-integral_bottom K q_z dx,
B-I=W+integral_bottom q K_z dx
   =q(X)  for X inside D,
   =0     for a reflected observation IX outside D.           (6c)
```

This proves the sign and the exact finite-domain equivalence proposed
in the [weak protocol](holographic_bulk_kernel_constraint_weak_protocol_20261004.md).
The Dirichlet expression follows by subtracting the reflected kernel;
its bottom term uses the same difference of source-coordinate derivatives.
There is no cutoff removal in (6c).

For the final weak boundary expression, zero *values* of `q` on a face
would suffice: the `K partial_nuE q` terms have canceled between `B`
and `I`. Omitting that face from the original strong `B` would also
require its normal derivative contribution to vanish or to be retained
elsewhere. The actual source supplies the stronger all-jet vanishing,
so both finite protocols have the stated boundary reduction.

The equivalence is to the boundary-completed strong quantity `B-I`,
not to the truncated volume integral `-I` by itself. Replacing second
derivatives by first derivatives may improve conditioning, but is not
a convergence theorem for a quadrature. It uses the analytic KG and
source identities; a successful weak computation would test this weak
representation, not retroactively qualify the strong stress quadrature.

At this amendment the frozen
[strong v1 report](../data/derived/holographic-bulk-kernel-constraint-v1/report.json)
remains **FAILED**, with three of seven gates passing: radial equation,
delta normalization, and boundary decay. Actual full and wedge fields,
reflected zero, and refinements fail. The subsequently frozen
[weak v1 report](../data/derived/holographic-bulk-kernel-constraint-weak-v1/report.json)
also **FAILED**, with none of its four gates passing at the retained
192-point spatial order. Reported full reconstruction errors are about
`4e-5` and `1.6e-5`; source refinement does not establish spatial
convergence. The bulk quadrature branch is stopped, not promoted by
the exact weak identity. Neither report supplies a qualified actual
convolution or a complete paper kernel, and no further quadrature is
undertaken in this review.

## Actual Source and Exact Convolution

The probe is the real, nonnegative smooth function supported in
`s in (.7,1.3)`, `b in (1.7,2.3)` from the prior review, with the
minimal free scalar stress and the correct plane-to-cylinder source
weight. The all-angle free Wick identity gives

```text
tau_ab=i<[T_ab,Q_j]>=kappa H_ab[q]/(16pi),
H_ab[q]=nabla_a nabla_b q-g_ab q,   (Box-3)q=0,
kappa=3/sqrt(2),                  H_nn[q]=Lq.                 (7)
```

These are leading weak matrix-element statements. They are not inferred
from the unqualified high-mode reconstruction: the parent explicitly
retained the failed v1 convergence report. No numerical convergence
claim is needed in this review.

By (5)-(7),

```text
integral_H2 K(X,Y) tau_nn(Y) dSigma_Y
 =-kappa q(X)/(16pi),
u=kappa G q,             s_ij=-kappa G q gamma_ij.             (8)
```

The logarithmic pole is locally integrable against the smooth source;
the infinity estimate (6) proves absolute convergence. Equivalently,
`q` belongs to the normalizable form domain, so uniqueness of the
coercive inverse proves the same statement. Generic sources can
produce a leading `e^(-2R)` response. Its absence in (8) is a property
of the derivative source `Lq`, not a general stronger decay bound for
the Green operator.

## Wedge Image and the Special Equality

Let `W={x>0,z>0}` and `I(x,z)=(-x,z)`. This reflection is an isometry of
the complete initial hyperbolic plane, fixing the RT geodesic `x=0`.
Define

```text
K_D(X,Y)=K(X,Y)-K(X,IY),
cosh d(X,Y)=1+((x_X-x_Y)^2+(z_X-z_Y)^2)/(2z_X z_Y).            (9)
```

For `X,Y in W`, the reflected distance has a larger `cosh d` by
`2x_X x_Y/(z_X z_Y)`. Thus `0<K_D<K`, `K_D=0` on the RT boundary,
and `L_Y K_D=-delta_W(X,Y)`. It is the Dirichlet inverse of `-L` on
the stated wedge domain, not a newly chosen boundary condition for
the full spacetime graviton.

For a finite half-ball use (5) with `K_D`. On the RT face the outward
normal is `nu=-z partial_x`, and the boundary term becomes

```text
B_RT[u]=-integral_RT u partial_nu K_D dS
       =integral_RT u P_D dS,       P_D=-partial_nu K_D>0.     (10)
```

In particular no sign is hidden in the RT orientation. If the RT
point is `Y=(0,zeta)` and `Z=cosh d(X,Y)`, its Poisson kernel is

```text
P_D(X;zeta)=x_X/(pi z_X)
 [Z/(Z^2-1)-atanh(1/Z)],            dS=dzeta/zeta.             (11)
```

Nonzero boundary data contribute (10). Merely using a Dirichlet Green
function does not authorize discarding them.

For the actual probe, the exact earlier-time plane scalar is supported
where `sqrt(z^2+(x-b)^2)=s-t_P` for some point in the probe support.
At `t_P=0` it follows that `x>=.4`, `x<=3.6`, `z<=1.3`.
In fact its distance from RT is at least `asinh(4/13)`, since
`distance_H2((x,z),RT)=asinh(x/z)` on the right.
The same positive separation from `x=0` holds in a small open time
collar. Hence `q` and its time and spatial derivatives vanish on the
left and in an open neighborhood of RT. This eliminates the RT term
in (10), and (6) eliminates the outer half-ball flux. The result is

```text
integral_W K_D(X,Y) tau_nn(Y) dSigma_Y
 =-kappa q(X)/(16pi)
 =integral_H2 K(X,Y) tau_nn(Y) dSigma_Y,       X in W.         (12)
```

There is an independent way to see exactly why the image term vanishes.
The source is zero outside `W`, and the full-space formula (8),
evaluated at the left point `IX`, gives

```text
integral_W K(X,IY) tau_nn(Y) dSigma_Y
 =integral_W K(IX,Y) tau_nn(Y) dSigma_Y
 =-kappa q(IX)/(16pi)=0.                                     (13)
```

Equation (13) is an exact cancellation in a sign-changing commutator
source. It is not pointwise vanishing of the image kernel. Although
the boundary probe is positive, `tau_nn` is not a positive energy
expectation. Indeed strict positivity of `K`, nonzero `tau_nn`, and
(13) force this real source to have both signs.

### Counterexample and Missing-Assumption Test

Take any nonzero nonnegative smooth `tau_nn` compactly supported in
`W`. Then its full-space integral against `K` is strictly positive
at every left point, and the image integral in (13) is strictly
positive. The full and Dirichlet wedge responses differ. Right-sided
source support alone therefore does not prove (12).

Also, a wedge scalar with zero Dirichlet value but nonzero normal
derivative cannot be extended by zero to the left without an interface
delta in `Lq`. The actual open vanishing near RT excludes this hidden
surface source. A boundary condition only on `q`, with no regular
extension or interface accounting, would not suffice for the full-space
argument (13).

### The Actual Euclidean RT Edge Is Nonzero

The prepared field must be evaluated in the same probe half-space frame.
The embedding used by
[join.source_jet](../scripts/holographic_bulk_join.py) is, on its
time-symmetric slice,

```text
b=BALL=tan(pi/8),
alpha=(1+b^2)/(2b)=sqrt(2),   beta=(1-b^2)/(2b)=1,
u=alpha rho cosh Y+beta sqrt(rho^2-1),   v=0.                 (13a)
```

Here `rho` is the Rindler radial coordinate. On RT, `rho->1`, so
`u_RT=alpha cosh Y` and the preparation-frame global radius obeys
`R^2=u_RT^2-1=alpha^2 cosh^2 Y-1`. In particular `R=1` at `Y=0`,
not zero. Substituting `R=|sinh Y|` would silently use a different
preparation frame. The derivative implementation rejects `rho=1`
because its coordinate derivatives are singular there; the scalar
boundary value below is its regular analytic limit.

With the actual positive continuum profile
`w(s)=exp(-s-1/s-1/(2-s))`, `0<s<2`, put
`a_s=u_RT cosh(s+.5)`. The two conjugate preparation banks coincide on
this slice and give

```text
F_RT(Y)=2 integral_0^2 ds w(s)
             (2 a_s^2+R^2)/(16 (a_s^2-R^2)^(5/2)),
a_s^2-R^2=1+alpha^2 cosh^2 Y sinh^2(s+.5)>0.                 (13b)
```

This checks the factor of two and the denominator branch directly
against `source_jet`, before discretizing the source. The numerator is
strictly positive. Thus `F_RT(Y)>0` for every finite `Y`. The fixed
preparation gap `.5` also gives
`F_RT(Y)=O(cosh(Y)^-3)`, with the same bound for any fixed number of
`Y` derivatives. The discrete positive weights in the implementation
approximate this continuum integral; they do not define a new source.

For `X=(x_X,z_X)` in the right half-space, the RT coordinate is
`zeta=exp(Y)`, so `dS=dY`. Equations (10)-(11) give the required scalar
boundary completion

```text
E(X)=integral_R P_D(X;Y) F_RT(Y) dY,
P_D(X;Y)=-x_X/(pi z_X) Q_1'(Z),
Z=(z_X^2+x_X^2+exp(2Y))/(2 z_X exp(Y)).                       (13c)
```

The sign is positive because the outward normal on RT is
`-zeta partial_x` and `Q_1'<0`. For fixed interior `X`,
`P_D=O(e^(-3|Y|))`; (13b) makes the integrand
`O(e^(-6|Y|))`. Hence `E(X)` is finite and strictly positive.
Differentiation under this integral on compact interior observation
sets is justified by the same tail bounds, and `L_X E=0` there.

The kernel normalization can also be derived without numerical input.
Write `h=x_X/z_X=sinh eta>0`, `c=sqrt(1+h^2)`, and
`y=Y-log(sqrt(x_X^2+z_X^2))`. Then `Z=c cosh y`, and

```text
integral_R [c cosh y/((c cosh y)^2-1)] dy=pi/h,
integral_R atanh(1/(c cosh y)) dy=pi atan(1/h),
integral_R P_D(X;Y) dY=1-h atan(1/h).                         (13d)
```

The first integral follows by `v=sinh y`. For the second, differentiating
`J(a)=integral atanh(a sech y)dy` gives
`J'(a)=pi/sqrt(1-a^2)` and `J(0)=0`; use `a=1/c`.
The total mass tends to `1` as `eta->0+`, is strictly between zero and
one in the interior, and behaves as `1/(3 sinh^2 eta)` at large `eta`.
It must not be renormalized to one away from RT: the deficit is required
by the `-2` term in `L`. Positivity, this mass limit, and concentration
at `Y=log z_X` as `x_X->0+` give the usual boundary trace
`E|RT=F_RT`. They also imply
`0<E(X)<=sup(F_RT)[1-h atan(1/h)]`.

Applying the finite Green identity to the actual prepared scalar and
then retaining its RT term gives

```text
F(X)=-integral_W K_D(X,Y) L F(Y) dSigma_Y+E(X).               (13e)
```

The outer flux vanishes under the same geodesic exhaustion: at initial
time the preparation frame differs by a fixed spatial AdS isometry,
so its gapped-source `O(e^(-3R))` falloff holds uniformly in the probe
frame as well. Equation (13e) is not the zero-boundary formula for `q`.
Omitting `E` computes the homogeneous-Dirichlet scalar representative
`F-E`, not the actual Euclidean leg. At finite outer cutoff its outer
Green term must still be retained.

This establishes a required, nonzero *pointwise scalar edge completion*.
It does not show that every subsequent integrated two-leg pairing is
nonzero, or fix its gravitational coefficient, surface charge, entropy,
or remainder. The full tensor/current and contour identification remains
unperformed. In particular no cancellation or complete-kernel conclusion
is inferred from either the positivity of `E` or the vanishing of
`q_RT`.

## Momentum, Gauge, and Operator Qualifications

The Hamiltonian inverse determines one scalar part of the spatial
metric, not all initial data. With extrinsic-curvature perturbation
`k_ij`, the momentum constraint remains

```text
C_i=D_j k^j_i-D_i k=8piG tau_ni.
```

If one additionally uses the spacetime conformal representative
`h_ab=-u g_ab` in a static slicing with lapse `N`, it has

```text
k_ij=-u_t gamma_ij/(2N),
C_i=Di(u_t/N)/2.                                             (14)
```

For (7)-(8), `tau_ni=kappa Di(q_t/N)/(16pi)`, so (14) matches the
momentum source. It is also consistent with
`E^(1)[-kappa G q g]=kappa G H[q]/2` in every component.
For a general stress, its momentum one-form need not have the exact
gradient form in (14). Additional extrinsic-curvature/shift data,
boundary conditions, and evolution equations are required. Even for
a conserved source, solving only (1) is not a complete Einstein inverse.

The spatially conformal ansatz is a specified representative. It is
not a proof that every admissible initial metric can be put in that
form by a diffeomorphism proper at both infinity and RT. For this
particular descendant the needed relation is explicit:

```text
h_TT=kappa G H[q],
V=-kappa G grad(q)/2,
h_TT+Lie_V g=-kappa G q g.                                   (15)
```

The falloff makes `V` proper at conformal infinity. In this probe leg,
the open vanishing near RT also makes `V` and its jets vanish there
initially. This special fact cannot be transferred to the Euclidean
prepared leg, whose source field generally does not vanish at RT, or
to arbitrary later contour surfaces. It does not remove all charges
from a two-leg gravitational Green identity.

At the level of a reduced weak operator, the constructed block can
be written schematically as

```text
(h_ij)_constraint(t,X)
 =16piG gamma_ij(X) integral K(X,Y) :T_nn:(t,Y) dSigma_Y.      (16)
```

Its matrix element against `Q_j` is (4). Equation (16) specifies only
the scalar Hamiltonian block with the chosen domain; it is not a
definition of the entire bare metric operator. Unsmeared coincident
operator products, composite renormalization, and other particle-number
blocks need their own domains. No new local subtraction is required
for the smooth, separated weak matrix element used here.

As a response kernel written with measure `dt' dSigma_Y`, (16) is
instantaneous, proportional to `delta(t-t') K(X,Y)`. With spacetime
volume measure `N(Y) dt' dSigma_Y` the kernel instead includes `1/N(Y)`.
This is the possible equal-time/reduced constraint sector being traced.
It is not itself a Wightman or Pauli-Jordan two-point function, and
its spatial nonlocality does not prove physical acausality. Conversely,
the special causal support of (8) does not make this inverse spatially
local for arbitrary sources.

## Primary Literature and the Unidentified Map

The archived primary
[2512.11754v2](../data/derived/holographic-model-audit-v1/2512.11754v2.txt)
declares the transverse, traceless condition in (4.29), describes causal
Lorentzian contractions, and in (4.31)-(4.33) cuts with homogeneous
Einstein modes normalized by the gravitational symplectic form. It then
identifies (4.36) with the mixed commutator (4.38). These are stronger
claims than constructing the scalar inverse (1).

In particular (16) is spatially conformal, while its full spacetime
conformal completion is not TT. The special matrix element can be
converted to TT using (15); that does not supply a general two-point
kernel conversion with both legs, their contacts, and their boundary
currents. Nor does a trace block in this reduced gauge automatically
equal a trace block of a covariant Euclidean propagator.

Reference 52,
[1404.5625v1](../data/derived/holographic-exchange-audit-v1/1404.5625v1.txt),
section 3.4, explicitly discards derivative terms only in integrations
against conserved traceless currents in its traceless-spin reduction;
it separately retains structures
coupling to current traces. Its massless spin-two formula (124) combines
a spin-two harmonic resolvent, a scalar trace resolvent, and derivative
terms, with a warning that the latter diverge in the massless limit.
These local primary passages do not give an ADM reduction with the RT
Dirichlet prescription (9). In particular the spacetime AdS3 scalar
trace resolvent discussed there is not the spatial H2 operator
`Delta_H2-2`; equality cannot be inferred from calling both scalar.
The earlier
[Spinning review](holographic_bulk_spinning_review_20261004.md)
records the separate dimension-limit and finite-boundary qualifications.

Appendix E of 2512.11754v2 includes real-time interactions between the
initial slice and the probe and explains a Euclidean cancellation for
the causal leg, not for the Wightman leg. The present result does not
deny that interaction calculation. It identifies the scalar initial
constraint contribution that a homogeneous-only initial response lacks.
Endpoint, lapse/shift, contact, or reduced-operator terms could account
for it. They must be specified, rather than identified with (16) solely
from a gauge label or a reference to a massless propagator.

## Remaining Gates

Established here are the scalar inverse normalization, finite-patch
boundary signs, convergence for the fixed actual source, and equality
of the full and wedge Dirichlet convolutions for that source. No angular
projection, new high-mode limit, or numerical fit enters these results.

The smallest next field-identification test is to extract the initial
Hamiltonian constraint of the specific proposed causal kernel, including
its endpoint and lapse/shift prescription, and compare its scalar block
to (4) on compact tests. Then derive its mixed initial-data Green
identity with the Euclidean preparation, retaining finite boundary
currents and the momentum sector. A homogeneous-mode sum alone has zero
constraint; a completed kernel must explicitly supply the nonzero right
side of (1). This remains a domain/representation test, not a refutation
of the full paper.

No full tensor kernel, selected-diagram value, original contour common
limit, modular integral, or complete entropy reconstruction is claimed.
The actual preparation gap and continuum smoothness remain necessary
inputs to subsequent two-leg work; the present fixed-slice inverse does
not perform that work.

## Read-Only Provenance

Inspected local inputs and SHA-256 digests:

```text
docs/holographic_bulk_unprojected_cut_review_20261004.md
cfefeda2739fde5b0df482befadfa96f2c807c3f291155a9974e053294bd5fe0
docs/holographic_bulk_constraint_operator_review_20261004.md
3da06d78fd49df246dfc95a2f97cf1d28688e729e4d38267059d2fc3f3cd6284
docs/holographic_bulk_spinning_review_20261004.md
3c77fbcdd49c2286197da1e5edd2f26dc37b192324702ab465f5be76461610f3
data/derived/holographic-model-audit-v1/2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
data/derived/holographic-exchange-audit-v1/1404.5625v1.txt
296d020f8be02a71f1ecf3cc04a8aab0d4ffdc3d4e116adfa3b5b2a9892b100d
docs/holographic_bulk_kernel_constraint_protocol_20261004.md
8e954e517d01117e2ddfbb28718109fccc7a7fd84e6bb4a1fb4d11b36a39b7c1
docs/holographic_bulk_kernel_constraint_weak_protocol_20261004.md
565fe0ad51f3a20dce7474a3347aa8944f7638ef16099e7a37ce8c19b81e01b8
data/derived/holographic-bulk-kernel-constraint-v1/report.json
5fce9120a2a8a2ffa1285ae3bfd74cd81069a74ff230a97c56ad8b3ed486e324
scripts/holographic_bulk_join.py
8ce64cde1ad079391e4f499af6421c4ae2a667293359f7252d9a413e6a69da7f
data/derived/holographic-bulk-kernel-constraint-weak-v1/report.json
0856ef9df396b898502fd2415b583644b860485db826d7672b88989f2e5035ed
```

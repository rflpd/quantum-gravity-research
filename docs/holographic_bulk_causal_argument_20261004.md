# Causal Continuation, Modular Pole and a Failed Cut

October 4, 2026. Progress under the unchanged
[bulk reconstruction goal](holographic_bulk_reconstruction_goal_20261001.md).
Read the [prospective protocol](holographic_bulk_causal_protocol_20261004.md)
and [independent review](holographic_bulk_causal_review_20261004.md).
The following separates a conditional canonical identity, actual interior
AdS identities, and a falsified representation of the uncontracted kernel.
It does not claim the selected diagram or its surface term is calculated.

## Canonical Sign and State Preparation

Fix signature (-,+,+), C_AB=i<[A,B]>, and S_int=+(g/2) integral h T.
Using free canonical momenta in the first-order Legendre transform gives
H_I=-(g/2) integral N sqrt(gamma) h0_ab T0^ab. In a canonical realization
with independent free matter/metric algebras and anchor h(0)=h0(0), Dyson
expansion gives

```text
Q_H(s) = Q0(s) - (i g/2) integral_0^s dV h0(u)[T0(u),Q0(s)] + O(g^2),
partial_g C_hQ(0,s)|0
    = -(1/2) integral_0^s dV C_hh(0,u) C_TQ(u,s).
```

The second line also requires factorization of the commutator product:
a product zeroth-order state suffices, as does a central free metric
commutator. Negative s uses the oriented integral, not its absolute length.
The minus sign comes from two bare commutators, each equal to -i times C.

The first state correction rho1 contributes zero because [h0,Q0]=0 as
an operator. This does not remove first-order dressing or constraint
corrections to the operators at the anchor. Nor does it remove state
preparation from a Wightman product, whose zeroth-order operator need not
vanish. Identifying this canonical h0 with the covariant TT kernel is a
separate requirement, and fails for a naive homogeneous-mode-only choice.

The script tests the identity with finite oscillators of dimensions 5,8
at frequencies 1.3,.8, H=H0-g A Q/2, and Q=q_phi^2-I/(2 omega_phi).
Exact matrix diagonalization in free/prepared ground and thermal states
is compared with an independently integrated free fold. These finite
matrices are sign/state controls, not a continuum stability assertion or
a regulator of the constrained gravitational phase space.

## Actual Interior Modular Distribution

At a bulk AdS-Rindler point (t,rho,Y), rho>1, the metric and scalar are

```text
ds^2 = -(rho^2-1)dt^2 + drho^2/(rho^2-1) + rho^2 dY^2,
A=2rho cosh(Y), B=2sqrt(rho^2-1),
f_E(t;tau) = [A-B cos(tau-i t)]^-3, 0<tau<2pi.
```

Positive Euclidean relative time epsilon+i(t-s) defines the physical
Wightman order. With D=A-B cosh(t-s), the distributional identity for
(D+i0 sign(t-s))^-3 gives

```text
C_f(t,s) = pi sign(t-s) delta''(D),
C_hQ^continued = 3G (nabla nabla-g) C_f.
```

This uses the previously qualified Euclidean bulk response for Q=:OO:.
Unit T2=Q/sqrt(2) divides the metric by sqrt(2). The minus sign from a
source insertion is not part of this vacuum commutator. Wick rotation of
covariant time indices and derivatives is included through the Lorentzian
Hessian, not just a continued scalar denominator.

The two causal roots are s=t+/-acosh(A/B). They are separated from s=t
at every fixed interior point. Set W_tau(s)=1/[4sinh^2((s+i tau)/2)],
r(d)=acosh((A-d)/B), and R(d)=sqrt((A-d)^2-B^2). Then

```text
I = integral ds W_tau(s) C_f(t,s)
  = -pi partial_d^2 [(W_tau(t+r(d))-W_tau(t-r(d)))/R(d)] at d=0.
```

The bracket simplifies algebraically to
-i B sin(tau-i t)/[A-d-B cos(tau-i t)]^2. Thus

```text
I = 6pi i B sin(tau-i t)/[A-B cos(tau-i t)]^4
  = 2pi partial_t f_E = Lie_xi f_E, xi=2pi partial_t.
```

The Hessian operator commutes with this Killing derivative. Applying the
full covariant Hessian to both sides therefore proves the corresponding
interior tensor identity. The implementation independently differentiates
the root expression and the closed pole using the actual Christoffel
symbols. Three nonsymmetric cases and a nonzero-norm guard are frozen.

A separate integral uses
pi delta_epsilon''(d)=2epsilon(3d^2-epsilon^2)/(d^2+epsilon^2)^3
and integrates over the entire interval (-infinity,A-B), with both tails
and upper endpoint retained. The three cutoffs converge toward the
distributional result. Pointwise evaluation of an integer-power cut as
zero, or reversing the order without changing conventions, fails.
No rho=1 limit, horizon charge, source-contracted fold or interacting
counterterm follows from this interior identity.

## Actual Projector Obstruction

The complete trace-reconstructed Euclidean inverse obeys
L G2=P2, L=-Box-2. Its canonical covariance is G_E=32piG G2, with
linearized Einstein operator E=L/2. P2 is a spacetime-nonlocal projector,
not an assumed canonical equal-time projector.

The checked radial equation from
[D'Hoker et al., hep-th/9902042v1](https://arxiv.org/pdf/hep-th/9902042v1)
has the complete radial projector contraction

```text
S(r)=n^a n^b n^c' n^d' P2_ab,c'd'
    =[2cosh(r)^2-3cosh(r)+1]/[pi sinh(r)^5].
```

At timelike-separated global-center points continue r=epsilon+i theta,
0<theta<pi. Four temporal Wick factors multiply to one; four geodesic
unit vectors leave no residual square-root branch. The analytic limit is

```text
i Disc S = 2[2cos(theta)^2-3cos(theta)+1]/[pi sin(theta)^5].
```

This is generally nonzero. The independent review derives it directly
from both source terms and gives the exact witness theta=pi/2: 2/pi.
The isolated zero at theta=pi/3 does not make the distribution zero.
The parent numerical implementation tests three other fixed angles.
Independently it continues the complete radial inverse

```text
x=(1+cosh(r))/2,
g=3(2x-3)/(32pi x^(5/2) sqrt(x-1))
    -3/(10pi) hypergeometric(2,4;7/2;1-x),
S=(2/3)[g''+6coth(r)g'+8g],
```

applies the operator before taking the discontinuity, and compares with
the source. This is not a test that defines its left side to equal its
right side, nor does it isolate just the scalar branch of the inverse.

A distributionally valid sum solely of homogeneous Einstein TT modes
would satisfy E C_G=0 away from contacts. Instead the actual continued
covariance satisfies E C_G=16piG C_P with a nonzero separated timelike
component. Therefore that uncontracted homogeneous-mode-only
representation of this same covariance is rejected.

This is not a failure of GR or proof that the published selected diagram
is wrong. Compact interior conserved traceless sources can annihilate
projector gradients under integration by parts. Our actual source is
boundary-supported and non-L2; its Euclidean boundary pairing is known
to survive. Windowing a conserved source in time also creates endpoint
terms. The required source-contracted cancellation or completion has
not been calculated. Adding more homogeneous modes or an equal-time
contact cannot erase a smooth separated residual componentwise.

## Smallest Defensible Next Calculation

Retain the projector rather than assume a source-free slice cut. The
independent review derives the raw bilinear tensor Green identity

```text
J^a(U,V)=U^bc nabla^a V_bc-V^bc nabla^a U_bc,
div J=V.(L U)-U.(L V).
```

For a continued covariance U with L U=32piG P_W and causal covariance
V with L V=32piG C_P, the boundary integral of J equals
32piG integral(V.P_W-U.C_P). For a windowed causal covariance, retain

```text
L(Theta C)=32piG Theta C_P+J_jump,
J_jump=-2(nabla Theta).(nabla C)-(Box Theta) C.
```

These are differential identities, not an evaluated gravitational cut.
Use outward oriented normals and the common contour regulator before
forming sharp products. Derive the relation to the action's canonical
symplectic current, including constraint/auxiliary and counterterm
currents; exact-divergence improvements can change subregion charges.

The next concrete discriminator is the source-contracted projector-volume
defect on a finite regulated slab. Track its time-join, radial and
subregion-surface terms and recover the Euclidean finite boundary pairing
as a consistency check. Only then compare with the unfitted 3G H_L C_f
and carry a corrected cut into the modular integral and HW charge.

[Skenderis and van Rees, 0805.0150v2](https://arxiv.org/pdf/0805.0150v2)
provides the general field/action-stationary momentum matching principle,
not this constrained graviton derivation. The archived v2 date is
July 23, 2008; the PDF's later internal compilation date is not its
publication date. The source bytes and extracted text are pinned.

## Failure and Scope Ledger

The initial tensor implementation accidentally used a callable matrix
constructor unsupported by mpmath, yielding zero matrices and a
zero-denominator exception. It was replaced by an explicit nested list;
a constant-function H=-g regression guard was added. No thresholds or
physics formulas were changed to accommodate that failure.

The canonical finite control, interior modular identity and projector
falsifier are separate evidence. None supplies the missing physical AdS3
canonical joins, surface term, complete same-order matter ledger or
state matching. The active goal remains open. No replica fitting, new
particle, empirical observation, string completion or unification is
claimed. The independent reviewer checked algebra and qualification,
not a second run of the parent's numerical suite.

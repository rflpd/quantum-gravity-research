# Particular Metric, Horizon Profile, and Local Surface Gauge

October 4, 2026. This is progress under the unchanged
[bulk reconstruction goal](holographic_bulk_reconstruction_goal_20261001.md),
not a complete physical metric or an entropy calculation.
The [protocol](holographic_bulk_metric_protocol_20261004.md) records the
original checks and the timing of two prospective addenda.

## Canonical Local Equation

With radius one, g_ab=delta_ab/z^2, R_ab=-2g_ab, Lambda=-1, and
u=z/(z^2+|x-b|^2), define f=u^3. The elementary identities are
n=d(log u), n^2=1, nabla_a n_b=-g_ab+n_a n_b. Consequently

    Box f=3f,
    H_ab=(nabla_a nabla_b-g_ab)f=4f(3n_a n_b-g_ab),
    trace H=0, nabla^a H_ab=0.

For k=u^(3/2)/sqrt(2pi), the Wick contraction with Q=:OO: gives
K_ab=2 d_a k d_b k-g_ab[(d k)^2-(3/4)k^2]=3H_ab/(16pi).
The stress definition follows the canonical real-scalar action. Its metric
vertex is (1/2) integral sqrt(g) T^ab h_ab, with the action/continuation
sign handled consistently; silently replacing this vertex by a unit
coefficient doubles the leg.

For E_ab=G_ab-g_ab, linearized diffeomorphism covariance gives
E^(1)(nabla nabla f)=0, since nabla nabla f=Lie_(grad f/2) g.
For a conformal perturbation f*g, direct connection variation yields

    delta R_ab=-(nabla_a nabla_b f+g_ab Box f)/2,
    delta R=6f-2 Box f=0,
    E^(1)(f*g)=-H/2.

Thus E^(1)(H)=H/2 and h_Q^part=3G H solves E^(1)h=8pi G K.
The runnable check independently differentiates the connection variation
for the conformal metric, verifies the Lie identity, and checks the
canonical stress, trace and divergence as exact rational identities in
general interior coordinates. It does not invert a boundary-value operator.

For the unit composite T2=Q/sqrt(2) and the full ket-plus-bra source,

    FJ=integral d^2b J_unit(b) f(X|b),
    h1_part=-C (nabla nabla-g)FJ,  C=3G/sqrt(2).

Here h1=partial_lambda g at zero source. The source-action minus sign and
unit-composite division are each applied once, with no entropy fit.

## Horizon Integration

The code uses the actual compact source and the smaller interval prescribed
in the source review. Its full integration weight is Omega^3 Jcyl, not
Omega Jcyl alone: two powers come from the boundary measure. The reflected
bra is included through twice the real ket integral.

With p=x+, m=x-, r^2=1+pm, the background components are

    g_pp=-m^2/(4r^2), g_mm=-p^2/(4r^2),
    g_pm=(2+pm)/(4r^2), g_YY=r^2.

The cross component at X is POSITIVE 1/2. On m=0, g_pp=0 and every
Gamma^a_pp=0, so h1_pp=-C partial_p^2 FJ. The independently checked
Poincare embedding reduces each scalar kernel to a^3/(A+Bp)^3,
with A real positive and Im B=-a eta. The gapped compact source satisfies
abs(eta)>=tanh(1/4)>0, hence the kernel derivative tends uniformly to zero.
This gives the LOWERED candidate surface-gauge component

    Vplus_part/G = (1/2) integral_0^infty (h1_pp/G) dp
                 = 3/(2sqrt(2)) partial_p FJ(0).

The infinite integral is separately performed after p=t/(1-t); it is not
defined by this endpoint value in the numerical code. For a cutoff L>0,
an absolute tail bound follows from abs(A+Bp)>=a abs(eta) p:

    abs(tail in Vplus/G)
      <= 9/(sqrt(2)*a^2*L^4) integral W abs(B)^2/abs(eta)^5.

This justifies the limit and interchange for the specified compact source.
It is not an outward-rounded numerical certificate. At X, raising a normal
index exchanges plus/minus and multiplies by two. The sign or magnitude
of this coordinate component is not itself a gauge-invariant observable.

## Independent Global-Coordinate Check

Angular uniformity allows an independent one-dimensional calculation. In
global coordinates at time zero, c=cos(chi), C_s=cosh(s+1/2), and

    FJ(c)=integral_0^2 ds j(s)
          c^3(2C_s^2+1-c^2)/[8(C_s^2-1+c^2)^(5/2)].

This uses the exact angular mean of (C_s-q cos(phi))^-3. Differentiating
this radial expression and the global-to-Poincare map, with time derivative
zero by reflection, gives a second endpoint prediction. Both the scalar
value and the shift agree with the two-dimensional source integration.
This tests the chart, Jacobian and source normalization but still uses the
same particular-solution ansatz. It is not an independent full propagator.

## Local Hollands-Wald Vector

For the particular metric, choose V^a=(C/2) nabla^a FJ. Exactly,

    h_part+Lie_V g=C FJ g.

Since the boost xi is Killing and vanishes at X,
Lie_xi(C FJ g)|X=0. The lowered Vplus agrees with the horizon expression.
The generic scalar Taylor-jet check verifies both normal derivative
conditions partial_+ V^-=-h_++ and partial_- V^+=-h_--, and both mixed
conditions partial_+/- V_Y+partial_Y V_+/-=-h_+/-Y at X. A smooth cutoff
identically one in a neighborhood of X preserves this local jet.

This supplies more than the displacement value alone. It is nevertheless
only a candidate HW jet for h_part. It does NOT evaluate the Iyer-Wald
charge chi_[xi,V], establish the full metric response, or prove cancellation
of the extra stress-volume term in the selected modular diagram. A gauge
transformation cannot discard that matter term or its accompanying change
of the matter-state description.

## Outstanding Physical Gates

The independent [boundary review](holographic_bulk_metric_boundary_review_20261004.md)
is the authority for the current completion assessment. Brown-Henneaux
boundary modes are not removed by the absence of local gravitons in AdS3.
At source support FJ~pi J/(2z), although it falls as z^3 near the gapped
preparation cut. Euclidean irrelevant-source contacts, the renormalized
composite prescription, regularity and causal gluing must be fixed before
identifying this solution with the paper's mixed correlator. A boundary
Ward test constrains the answer but is not by itself a uniqueness proof.

The selected result is discussed in the archived primary paper
[arXiv:2512.11754v2](https://arxiv.org/html/2512.11754v2), especially
Sections 3.3.3, 4.4 and Appendix D. Our horizon computation and conformal
jet are local derivations, not claims that the paper already evaluated
this specific compact source. Earlier review records retain printed
normalization/sign cautions; no baseline has been silently changed.

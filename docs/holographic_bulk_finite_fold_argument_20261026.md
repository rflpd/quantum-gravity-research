# Exact finite-fold contour and regular-frame metric bound

26 October2026. Parent construction for the bounded finite-fold interval.
This retains the original assembled matter vertex, same-c source rows,
both endpoint phases and the full MINIMAL scalar stress. It is not the
selected E/L graph relabelled and not yet its physical entropy value.

## 1. Keep the full finite-distance scalar jets

Let r=s-t>=0 on the positive fold, epsilon=exp(-2v), R=exp(-v),
q=exp(r-v), E=exp(i alpha), alpha=theta_A-theta_B, and k=exp(-t-v).
For any original source Q define the exact physical wave, as in HP4,

```text
F_v,Q(z)=c_* int dmu_opt Q(Y)
 [(a_v,- - psi_v(z))^(-1/2)-(a_v,+ - psi_v(z))^(-1/2)],
a_v,+/-=coth(v)cosh(v')cosh(u-u') +/- sinh(v'),
psi_v(z)=(z+epsilon/z)/(1-epsilon), c_*=1/(4pi sqrt(2)). (FF1)
```

For q>=R its two real banks give the causal wave through Disc F/i.
The ordered thermal waves are F_B(Eq) and F_A(E^-1 q). At the actual
vertex their coordinate jets are the following operators on F_v(z):

```text
J_t=-z partial_z,
J_v=partial_v|z-z partial_z,
J_u=partial_u.                                         (FF2)
```

They commute with a fixed rotation z->E z, including the parameter
derivative. Physical frame jets multiply these by sinh(v), sinh(v),
tanh(v), respectively. No derivative of the metric is involved.
The field and negative mass term remain in the minimal stress as well.
In regular null coordinates the exact jet is
U partial_U=q partial_q-(1/2)partial_v|q. The second term may be small
in a limit but cannot be dropped from this exact calculation.

## 2. The exact modular kernel aligns both cuts

Changing r to q in the original W, without its large-s approximation,
gives

```text
W_theta(t+r) dr = k exp(-i theta) dq/[q-k exp(-i theta)]^2.
                                                        (FF3)
```

Fix the actual real t,v,u and metric H(t,v,u). Let B_H(z) be its full
bilinear minimal-stress contraction with F_A(z) and F_B(Ez), using
FF2 and the fixed spatial lapse/frame factors. The first cut's weight
is L_A(z)=k exp(-i theta_A)/[z-k exp(-i theta_A)]^2. On the rotated
second cut, z=E^-1 q and dz=E^-1 dq give

```text
L_A(E^-1 q) E^-1 = k exp(-i theta_B)/[q-k exp(-i theta_B)]^2.
                                                        (FF4)
```

Thus the full two-term r integral, not just its null leading term,
is a sum of the two outward discontinuities of L_A(z) B_H(z), with
the common coefficient 1/(2i sqrt(2)) per Wick assignment. All original
source/angular integrals and the other Wick assignment remain once.

## 3. Use a circle strictly outside the modular pole

Choose a fixed b>1 and circle |z|=b R. Its pole has modulus
k=exp(-t)R<=R, so its distance from this circle is at least (b-1)R,
even at t=0. This avoids an artificial small-t singular estimate.

For v>V_C+log(b), where v'<=V_C on the actual source, the full kernel
is analytic in an annulus containing that circle. To see this, its
branch points solve

```text
z^2-[(1+epsilon)cosh(v')cosh(u-u')
                +/- (1-epsilon)sinh(v')]z+epsilon=0.  (FF5)
```

The outer roots are at least exp(-V_C), and the inner roots at most
epsilon exp(V_C). Both bounds follow by minimizing cosh(u-u') at1;
at that minimum the roots are exp(plus/minus v') and their epsilon
partners. Therefore the interval between the original lower cut
endpoint q=R and q=bR contains no discontinuity. Rotating the second
cut preserves these radial bounds. The branches are those of FF1,
not a new choice on each ray.

At infinity the two images together give F=O(z^-3/2), with the same
order for FF2 jets. The outer circle vanishes. Cauchy's theorem on
the exterior slit annulus consequently gives the exact paired integral

```text
I_pair(t,v,u)=1/(2i sqrt(2)) integral_(|z|=bR, CCW)
                                      L_A(z) B_H(z) dz. (FF6)
```

The spatial volume N^3 cosh(v) is outside I_pair. The outward cut
discontinuities equal the COUNTERCLOCKWISE inner-circle integral;
the boundary of the exterior domain itself traverses that circle
clockwise. This sign is to be audited independently. No value of H
at a complex time is introduced: H(t,v,u) stays fixed throughout.

## 4. What the scalar circle estimate must supply

The exact weight has the uniform circle bound

```text
integral_(|z|=bR) |L_A(z) dz|
                       <= [2pi b/(b-1)^2] exp(-t).     (FF7)
```

The circle corresponds to r=log(b)+i gamma. The source is separated
from these observation points when v is sufficiently large. Direct
image estimates, including the FF2 jets, are expected to bound the
full physical-frame scalar stress by C exp(-3|u|) times the original
row norms, uniformly on the circle. The domain review must certify
this statement and any extension to large |u| with small v. It is
not inferred by continuing the metric or by the leading-profile zero.

If that estimate holds, FF6 gives an integrable horizon metric criterion

```text
int_(v>v0) dt dv du exp(-t-2v-3|u|) |H_static(t,v,u)| < infinity.
                                                        (FF8)
```

Unlike the earlier absolute r-integral, FF8 estimates the SIGNED pair
after its exact contour assembly. The contour has retained the initial
fold contribution; it has not set it to zero.

## 5. Regular Poincare metrics and the actual cap obligation

The exact tetrad in causal CG7 bounds
|H_static|<=C min(exp(2t),exp(2v+2|u|)) |M_Poincare|.
For bounded regular Poincare-frame M, the t integral of this bound
times exp(-t) is at most C exp(v+|u|). Hence the remaining density
in FF8 is bounded by C exp(-v-2|u|), which is integrable.

A useful weaker metric hypothesis on this horizon region is
M_Poincare in L^q(dV_g) for q>2. Indeed the weight
W=exp(-t-3|u|) min(exp(2t),exp(2v+2|u|)) belongs to L^p(dV_g)
for1<=p<2, since dV_g is comparable to exp(-2v)dt dv du and
its t integration leaves exp((p-2)v-2p|u|). Holder then applies.
These are explicit sufficient regular-frame criteria. They are not a
proof of membership of the actual noncompact homogeneous cap.

The prior cap result gives its recombined initial Y2 traces. A full
reflecting finite-energy propagation estimate for those actual data
must be checked before inferring a spacetime L^q norm. Initial Sobolev
regularity alone is not an unbounded modular-time estimate. In
particular the sourced mean cannot replace the homogeneous cap in
this slot. The actual cap, remaining spatial region, negative fold,
source rows and EH/GHY/RT/state comparison remain explicit obligations.

# Finite-fold inner circle: actual-source domain and geometric action bound

26 October 2026. Completed bounded independent domain review in the
10:08:40--10:28:40 UTC interval. Only this new file is owned. No agents,
numerical/source campaign, changed source, or edits to frozen inputs.
The exact contour/action identification is independently assigned;
this note proves the uniform source and action bounds for its inner circle.

**Core result.** Enlarge the inner circle from exp(-v) to b exp(-v),
with fixed b>1, outside neither a source cut nor the kernel pole.
For v>V_C+log(b)+a fixed positive margin, this deformation is uniform
in both original endpoint angles. Its rational-weight L1 norm is at
most C_b exp(-t), including t=0 by the positive-t limit. The full
minimal-action density on that circle is bounded by
exp(-2v) cosh(u)^(-3) times the static-frame metric and the two original
L2 row norms. The resulting tail is integrable for a bounded Poincare-
frame metric. Membership of the actual cap in that class remains separate.

## 1. Original rows and exact finite-v analytic kernel

Use [the actual optical source OS1--4](holographic_bulk_optical_source_domain_20261026.md),
[the finite-v kernel, parent HP3--4](holographic_bulk_horizon_profile_argument_20261026.md),
and [the domain review HP1--2 and HP12--15](holographic_bulk_horizon_profile_domain_review_20261026.md).
The common closed source rectangle has 0<=v'<=V_C and |u'|<=U_C.
No Dirichlet condition is imposed on the raw row Q at v'=0. Write

```text
delta=exp(-v), epsilon=delta^2, lambda=(1+epsilon)/(1-epsilon),
A0=cosh(v')cosh(u-u'), B=lambda A0, b_Y=sinh(v'),
psi_v(z)=(z+epsilon/z)/(1-epsilon), c_*=1/(4pi sqrt(2)),
H_(lambda,Q)(zeta,u)=c_* int dmu_o Q(Y)
          [(B-b_Y-zeta)^(-1/2)-(B+b_Y-zeta)^(-1/2)],
Phi_Q(z;v,u)=H_(lambda,Q)(psi_v(z),u).                 (FD1)
```

The symbol b_Y is a source coordinate factor; b below is a fixed circle
radius ratio. The earlier sqrt(N') cancellation is already included
in FD1: Phi is a PHYSICAL scalar field, not an optical field requiring
another N^-1/2 factor. The root branches remain the original positive
Euclidean branches continued through the source-free region.

The two original thermal arguments are z and E z, E=exp(i alpha),
alpha=theta_>-theta_<. Everything below is uniform for 0<=alpha<=2pi.
The metric remains at its real vertex coordinates (t,v,u), independent
of this scalar contour variable. No complex-time metric evaluation is
introduced by these estimates.

## 2. A common cut-free annulus, with a quantitative source gap

Fix b>1, eta>0 and v>=v0:=V_C+log(b)+eta. On
delta<=|z|<=b delta, and equally for E z,

```text
|psi_v(z)| <= (b+b^-1)delta/(1-delta^2),
min_Y (B-b_Y) >= (exp(-V_C)+delta^2 exp(V_C))/(1-delta^2).
                                                               (FD2)
```

For the second inequality set u'=u to minimize A0, and then increase
v' to V_C; monotonicity holds since v>V_C. Let h0=delta exp(V_C).
The difference of the two numerators, multiplied by exp(V_C), is

```text
1+h0^2-(b+b^-1)h0=(1-b h0)(1-h0/b)>0,
b h0<=exp(-eta).                                      (FD3)
```

Thus every square-root argument has strictly positive real part
throughout this CLOSED annulus. There is a uniform gap depending only
on C,b,eta. In particular no source cut, including a rotated second
cut or an endpoint-angle coincidence, crosses the annulus. The branch
of each field and all its displayed jets is single-valued there.
Because A0 grows like cosh(u) for source u' in the fixed compact set,
one also has the stronger useful denominator bound

```text
Re(B+s-psi_v(z)) >= c_(C,b,eta) A0,
                      -b_Y<=s<=b_Y.                  (FD4)
```

One way to obtain FD4 is to use FD3 on a bounded A0 interval and use
B>=A0 with bounded b_Y and psi on its complement. No restriction to
compact observation u is made. These are bounds for the ORIGINAL
source, not for spectrally truncated rows.

## 3. The apparent t=0 pole problem is removed without a new prescription

The exact positive-fold weight in the z variable is

```text
K_theta(z) dz = k exp(-i theta) dz/(z-k exp(-i theta))^2,
k=exp(-t-v)=delta exp(-t), t>=0.                      (FD5)
```

For t>0 its pole is inside the original radius delta and remains inside
the enlarged circle b delta. There is no pole in the annulus. Whenever
the assembled action contour has reduced to its inner-circle integral,
Cauchy's theorem therefore permits this enlargement with the SAME value
and orientation. The source cuts are excluded by FD2--3. This statement
does not itself rederive the independent action contour identity.

On z=b delta exp(i gamma), put rho=exp(-t)/b<1. Direct angular
integration (the elementary Poisson denominator) gives

```text
int_(|z|=b delta) |K_theta(z) dz|
 =2pi rho/(1-rho^2)
 =2pi b exp(-t)/(b^2-exp(-2t))
 <=[2pi b/(b^2-1)] exp(-t).                           (FD6)
```

The bound is independent of theta, alpha, v and t. In contrast the
original-radius absolute integral is asymptotic to pi/t as t goes to
zero. That is an artifact of estimating the circle through the nearby
pole, not an established action divergence. At t=0 define the enlarged
representation by the original t>0 limit: it stays a positive distance
from the pole. No arbitrary half-residue or deletion of an initial
contact is inferred; matching that endpoint to the original action is
still the contour convention. For b=2, v>V_C+1 provides a fixed positive
margin eta=1-log(2).

## 4. Source-specific field and jet estimates on the enlarged circle

Keep the image difference. For any zeta in the FD2 region,

```text
(B-b_Y-zeta)^(-1/2)-(B+b_Y-zeta)^(-1/2)
              =(1/2) int_(-b_Y)^b_Y (B+s-zeta)^(-3/2) ds. (FD7)
```

FD4, Cauchy--Schwarz on the finite-volume source rectangle, and
A0>=c_C cosh(u) give, with L=cosh(u),

```text
|H_(lambda,Q)|+|partial_u H_(lambda,Q)|
                              <= C ||Q||_2 L^(-3/2),
|H'_(lambda,Q)|               <= C ||Q||_2 L^(-5/2),
|partial_lambda H_(lambda,Q)| <= C ||Q||_2 L^(-3/2).     (FD8)
```

For the transverse derivative, |partial_u A0|<=A0. For the last bound
use the exact identity partial_lambda H_(lambda,Q)=-H'_(lambda,A0 Q)
inside the integral, keeping the A0 factor rather than assuming it is
uniformly bounded in u. The source factor sinh(v') in FD7 is bounded
and vanishes at v'=0. Thus no new lower-collar singularity appears.
These bounds require only the original compact L2 source, not a new
uniform high-energy moment or derivatives of Q. The stronger actual
C1 result from the preceding interval is compatible but unnecessary here.

Differentiate at FIXED z before restricting to the circle:

```text
z partial_z psi_v=(z-epsilon/z)/(1-epsilon),
partial_v psi_v|z=-2epsilon(z+z^-1)/(1-epsilon)^2,
partial_v lambda=-4epsilon/(1-epsilon)^2.             (FD9)
```

On |z|=b delta these imply

```text
|Phi_Q|+|partial_u Phi_Q| <= C ||Q||_2 L^(-3/2),
|z partial_z Phi_Q|      <= C ||Q||_2 delta L^(-5/2),
|(partial_v Phi_Q)_z|
 <= C ||Q||_2 [delta L^(-5/2)+delta^2 L^(-3/2)].        (FD10)
```

The original coordinate jets at the real action vertex are
J_t=-z partial_z, J_v=partial_v|z-z partial_z and J_u=partial_u.
Multiplication by the physical static-frame factors N^-1=sinh(v)
and tanh(v) yields

```text
|E_t Phi_Q|+|E_v Phi_Q|
       <= C ||Q||_2 [L^(-5/2)+delta L^(-3/2)],
|E_u Phi_Q|+|Phi_Q| <= C ||Q||_2 L^(-3/2).             (FD11)
```

This includes the time/radial chain-rule terms and holds for the
second argument E z with the same constants. Differentiating only the
limiting profile, or adding a second observation-lapse conversion,
would give a different and invalid bound.

## 5. Full minimal-action density, before any physical-cap assertion

Use all stress components from [FA3--4, lines 60--89](holographic_bulk_compact_fold_action_review_20261026.md).
In the physical static frame the derivative terms are products of
FD11; the mass term is m^2 Phi_A Phi_B with m^2=-3/4. The Lorentz
trace/shift signs and canonical action coefficient are unchanged.
The real-coordinate volume is

```text
sqrt(-g)=N^2 coth(v) <= C_(v0) delta^2,
|sqrt(-g) H_ab S^ab(Phi_A,Phi_B)|
 <= C delta^2 L^(-3) |H_hat(t,v,u)| ||Q_A||_2 ||Q_B||_2. (FD12)
```

Here H_hat denotes ALL static physical orthonormal metric components.
No derivative of H or conformal improvement was used. FD6 then bounds
the enlarged inner-circle action contribution, pointwise in (t,v,u),
by

```text
C exp(-t-2v) cosh(u)^(-3)
                 |H_hat(t,v,u)| ||Q_A||_2 ||Q_B||_2.   (FD13)
```

The finite original Wick/contour factors stay those of the independently
matched action. This is a bound, not a new normalization. Actual
endpoint/source integration is exactly CF2:
int dtheta_A dtheta_B ||Q_c,theta_A||||Q_c,theta_B||<=2pi I_c,
followed by int |dJ(c)| I_c<infinity. It is uniform as the angles
coincide, including both original angular triangles.

## 6. Transverse spatial exhaustion, including the AdS endpoint

There is a second uniform region: |u|>=U0, with U0 fixed sufficiently
large from C,b and a positive separation margin, and ANY v>0. On the
same enlarged circle the relative scalar time is r=log(b)+i gamma.
It is clearer here to write its denominator as

```text
B +/- b_Y - psi_v(z)
 = coth(v) A0 +/- sinh(v') - csch(v) cosh(r).          (FD14)
```

For large |u|, A0 is uniformly large and comparable to cosh(u).
Since |cosh(r)|<=cosh(log(b)), the right side has real part at least
c coth(v) A0, uniformly for ALL v>0. Both original endpoint rotations
only shift gamma. The same bound holds throughout the annulus of
radius ratios from 1 to b. Thus no source cut crosses this deformation
in the transverse region either. Geometrically the observation is at
optical distance greater than log(b) plus a margin from C.

Let T_v=tanh(v). The image integral FD7 now gives

```text
|Phi_Q| <= C ||Q||_2 T_v^(3/2) cosh(u)^(-3/2),
|all first physical static-frame jets of Phi_Q|
        <= C ||Q||_2 T_v^(3/2) cosh(u)^(-3/2).         (FD15)
```

Here are the nontrivial derivative factors. The time derivative of
the denominator is csch(v) sinh(r), which becomes bounded after the
sinh(v) frame factor; its kernel power is (coth(v)A0)^(-5/2).
The radial derivative at fixed r has factors
-csch(v)^2 A0+csch(v)coth(v)cosh(r). After its frame conversion their
bounds are

```text
csch(v) T_v^(5/2) A0^(-3/2)
 +T_v^(3/2) A0^(-5/2)
 <=C T_v^(3/2) cosh(u)^(-3/2),                         (FD16)
```

because csch(v)T_v=sech(v). The transverse derivative of A0 costs at
most A0, and its frame factor tanh(v) improves the bound. These
calculations retain the v derivative of the exact finite kernel;
they are not large-v formulas applied at v=0.

The volume cancellation is exact:

```text
N^2 coth(v) T_v^3=sech(v)^2.
```

Combining the large-v region of FD13 with this transverse region gives,
outside a fixed CLOSED optical compact set, the single bound

```text
|assembled positive-fold density| <=
 C exp(-t) sech(v)^2 cosh(u)^(-3)
                  |H_hat(t,v,u)| ||Q_A||_2 ||Q_B||_2. (FD17)
```

This is a bound AFTER the signed r integration has been represented
by the exact inner circle, not absolute convergence of the unintegrated
real-r stress. It includes the v->0 transverse ends. There is no
new boundary source, changed radial profile, or dropped mass term.

## 7. Bounded regular-frame metrics and the sharper Holder criterion

Let M be the metric tensor in the physical Poincare orthonormal frame.
Use the exact boost [CG6--7](holographic_bulk_causal_fold_argument_20261026.md).
If A=cosh(v)cosh(u) and B=cosh(t), its Lorentz factor is

```text
Lambda_00=(1+A B)/(A+B)<=min(A,B),
||Lambda||_Euclidean <=2 Lambda_00,
|H_hat|<=4 min(cosh(t)^2,cosh(v)^2 cosh(u)^2) |M|.     (FD18)
```

The second inequality follows from the singular values of a Lorentz
boost with spatial rotations; equivalently it follows from the rows
of CG7 and their Lorentz-orthogonality identities. These are positive
component norms used for bounds, not a positive gravitational measure.
In particular the upper envelope exp(2 min(t,v+|u|)) is valid.

For bounded M, integrating exp(-t) exp(2 min(t,v+|u|)) in t gives at
most 2 exp(v+|u|). FD17 is therefore integrable in both spatial tails:
at large v it is O(exp(-v) cosh(u)^(-2)), and at v=0 with large |u|
it is bounded by C cosh(u)^(-2). This proves a spatial-tail estimate
for bounded Poincare-frame metrics; it is stronger than the failed
absolute real-r criterion of the previous interval.

The remaining closed optical compact region can be handled for bounded
M by the preceding causal-domain theorem: the boost is bounded there
uniformly in real t, and its Hardy estimate includes v=0. A partition
of unity in real (v,u) uses no derivatives of the metric in the action.
Thus, once the exact contour identification is included, these arguments
admit the whole positive-fold assembled matter vertex for this bounded
regular-frame metric class. They do not identify the actual cap with it.

There is a useful strictly weaker sufficient metric norm for the TAILS.
With dV_g=N^2 coth(v)dt dv du, define the nonnegative scalar weight

```text
W(t,v,u)=exp(-t) T_v^3 cosh(u)^(-3) ||Lambda||^2.
                                                               (FD19)
```

Then the tail pairing is bounded by C int dV_g W |M| times the
original row norms. For p>0, direct integration in t gives

```text
int_0^infinity exp(-p t) exp(2p min(t,v+|u|))dt
                                      <=C_p exp(p(v+|u|)).
```

At v=0 the remaining radial integrand is O(v^(3p-3)); at v=infinity
it is O(exp((p-2)v)); its u factor is O(exp(-2p|u|)). Therefore

```text
W in Lp(dV_g) for 2/3<p<2,
int W |M| dV_g <= ||W||_Lp ||M||_Lq, 1<=p<2, 1/p+1/q=1.
                                                               (FD20)
```

In particular any q>2 suffices for the spatial-tail pairing, and q=6
uses p=6/5. The endpoint p=2 is NOT supplied by this bound. FD20 does
not replace the separate compact-region metric test norm by Lq without
an additional local continuity argument. Its proved use is the tail.

## 8. Audit of the proposed actual-cap finite-energy route

The old actual initial estimates are sufficient at time zero:
[D11, lines 234--249](holographic_bulk_actual_prepared_domain_review_20261025.md)
with w=z_P^(-1/2), and [AF1--2, lines 9--46](holographic_bulk_assembled_fold_domain_20261026.md)
give the weighted full-bank Cauchy data and their compact-approximation
convergence. For Poincare frame components m=z_P^2 h define the positive
regularity energy

```text
E_T(m)=int dx dz_P [z_P^-1(|partial_T m|^2+|partial_x m|^2
                 +|partial_zP m|^2)+z_P^-3 |m|^2].    (FD21)
```

Those initial norms control E_0, including the fixed connection/lapse
terms. They are not gravitational positivity statements.

The EXACT further estimate needed for the proposed route is, for
the SAME reflecting full tensor evolution and compact cap approximants,

```text
sup_(|T|<=T0) E_T(m_n-m_l) <= C_(T0) E_0(m_n-m_l),    (FD22)
```

or another uniform estimate strong enough to give the T1 spacetime
H1 component norm. If FD22 held on a slightly larger finite Poincare
slab, integrating it in T would give that norm. To apply a global
three-dimensional Sobolev inequality one can first cut off in x,z_P
outside a bounded coordinate box containing the wedge, and in T on
the larger slab. The wedge has z_P<=a, so these added derivatives
are controlled by FD21; they introduce no unweighted upper-radial
L2 requirement. The resulting positive Riemannian H3 H1 norm controls
L6, which would imply FD20 for the actual homogeneous cap tails.

However **FD22 is not established in the saved inputs**:

- [T1, lines 42--59](holographic_bulk_reflecting_tensor_domain_review_20261025.md)
  declares the regularity weights and discusses compact-source kernel
  branches. It is not an evolution estimate on all actual Cauchy data.
- [T14 and its scope, lines 327--431](holographic_bulk_reflecting_tensor_domain_review_20261025.md)
  identify the compact-tested causal/Laplace kernel in its declared
  form class. They explicitly withhold uniform actual noncompact-source
  bounds; no Cauchy-propagator bound of FD22 follows just from that identity.
- [CB7--8, lines 101--166](holographic_bulk_continued_cap_argument_20261025.md)
  prove the actual cap as a compact-tested distribution using dual
  Cauchy seminorms. That construction deliberately avoids assuming a
  new global energy theorem. It does not upgrade distributional convergence
  to the time-slab H1 or L6 norm.

Thus the Lq tail criterion is a concrete viable next route, but actual-cap
membership remains conditional on a matched tensor energy/regularity
estimate or a direct Lq proof. Euclidean coercivity, the stronger initial
Y2 norm, and the mere existence of a normally hyperbolic principal symbol
do not supply this missing uniform boundary evolution bound by themselves.
The homogeneous cap must not be replaced by the later sourced analytic
mean to obtain it. No new global-wave programme is undertaken here.

## 9. Parent disposition, order of limits and final receipt

Read [parent FF1--8 and its metric-domain discussion](holographic_bulk_finite_fold_argument_20261026.md)
in full at 10:22 UTC. Concrete dispositions:

1. FF1--2 have the correct physical field and jets. The partial_v term
   is taken at fixed z before the -z partial_z chain-rule correction;
   adding an optical lapse conversion would be wrong.
2. FF5's root bounds hold when v>V_C. At u'=u the outer roots are
   exp(plus/minus v'), with their epsilon partners inside; increasing
   cosh(u-u') pushes the outer root outward and the inner root inward.
   FD2--4 provide a quantitative common annulus for every angle.
3. FF7 is a valid, slightly coarse, weight bound. FD6 gives its exact
   L1 value and the sharper constant 2pi b/(b^2-1), with no required
   normalization correction to the parent's inequality.
4. FF8's scalar premise is now proved by FD7--13. FD14--17 add the
   missing transverse spatial tails including the conformal endpoint.
5. The parent's bounded-Poincare-frame and q>2 horizon criteria are
   valid. FD19--20 extend the tail weight through small v in the
   large-|u| region. They remain sufficient domain criteria; actual
   noncompact cap membership has not been proved from the old data.

The [independent action review FF1--11](holographic_bulk_finite_fold_action_review_20261026.md)
retains the full minimal stress and the correct CCW inner-circle
normalization 1/(2sqrt(2)i), including the real spatial volume outside
the contour. Its circle/source estimates agree with FD1--17. The
inner-circle contribution need not vanish: the modular pole and inner
source cuts are enclosed. This domain result bounds that contribution;
it does not set its value to zero or equate it with a missing contact.

The construction uses the original continuum kernel reached by the
already justified compact-test assembly, with actual source rows and
their inherited branch prescription. One must NOT assign this kernel's
cut-free annulus, or causal support, to an arbitrary finite spectral
truncation. The exact contour identity is applied in its matched
continuum/source domain at fixed real vertex coordinates; spatial
exhaustion then uses FD13/17. Circle pairings are continuous in the
original compact L2 row norm and uniformly dominated by CF2. These
bounds do not by themselves prove every possible simultaneous
matrix/spectral/spatial regulator limit.

This completes the assigned inner-circle and actual-source domain
calculation. The negative fold, actual cap propagation/membership,
both geodesic source rows, ordering/reference terms and physical
EH/GHY/RT/state identification remain separate. No numerical value,
vanishing full response, selected E/L identity or physical entropy
correction is asserted.

Input hashes checked at 10:22 UTC:

```text
holographic_bulk_finite_fold_argument_20261026.md
f8b94590cc73c2386f995d709e9803611633d0bcc20fc786e9de1e4b2b724f96
scope: parent FF1--8 and its bounded/Lq metric-domain qualifications,
entire 153-line version read at 10:22 UTC.

holographic_bulk_finite_fold_action_review_20261026.md
cc37c4e44ad7558625050ba102800932442b1bb7495f9c4a0236d91beca55554
scope: saved FF1--11, including exact contour coefficient and pole bound.

holographic_bulk_horizon_profile_argument_20261026.md
b3c9f3c184f343ecdfaa24c635c46e9a00d46cda0ec6a84355d217679c69face
scope: exact image kernel and finite-v substitution, not a new limit replay.

holographic_bulk_horizon_profile_domain_review_20261026.md
59f6bd710730a84afd123681a065d20d3baeccf6efae35469cd606e3943d1b84
scope: actual source class and original fixed-bank first-jet dictionary.

holographic_bulk_reflecting_tensor_domain_review_20261025.md
42a57f0129001a8c6e7b932695f26cab81e7a8634130020392ad11cba8ba05c0
scope: T1 weights and T14 compact-tested/causal-form limitation.

holographic_bulk_continued_cap_argument_20261025.md
190b0a2cda2f6655b8f2bbe54068b9db5f47d99eaa7c4792c35cf4e0c87dd4f9
scope: CB7--8 actual cap as a compact-tested distribution, not FD22.

holographic_bulk_assembled_fold_domain_20261026.md
979889a74acdcb4e540bd82da446273863afad521c2a032820b86302304a1882
scope: AF1--2 actual initial Y2 convergence, not a propagation theorem.
```

Only this owned review was written. All estimates are analytic; no
old source calculation, numerical campaign or independent programme
was launched. The mandatory weekly reserve remained above its stop
threshold throughout this bounded review.

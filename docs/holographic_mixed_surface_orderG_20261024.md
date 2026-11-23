# Mixed surface ledger after the null-force calculation

2026-10-24. Feasibility/accounting supplement; no order-G number is claimed.
The new [null-force argument](holographic_mixed_null_force_argument_20261024.md)
supplies s_a for the actual affine one-particle wavepacket. Its conditional
entropy interpretation and common-free-algebra premise remain explicit.
This note reuses the GENERAL geometric expansion already established in
[the October4 finite-shape review](holographic_bulk_finite_shape_review_20261004.md),
equations(3),(5)-(10). It does not reuse that review's pure-source metric.

## Quantities to compute in the same state

Use epsilon for mixing probability here, reserving p,m for null coordinates.
Let

```
g(epsilon)=g0+epsilon G hhat+O(epsilon^2),
X^a(epsilon,Y)=epsilon G vhat^a(Y)+O(epsilon^2),
S_bulk(epsilon,X)=S_bulk(0,X)+epsilon S1(X)+O(epsilon^2),
s_a=delta S1/dX^a,
fhat_a=(1/2)partial_a hhat_YY-partial_Y hhat_aY,
J=1-partial_Y^2.
```

The stress sourcing hhat is the MIXED state's number-state contraction
delta W=v(X)v*(X')+v*(X)v(X'), including all coherent radial cross terms.
The old pure-source Hessian metric and its F_a endpoint relation do not
describe this state. The same mass, reflecting boundary condition,
boundary metric and time normalization must be held fixed. An added
normalizable homogeneous metric solution must be fixed by the actual
Einstein constraints/state, not tuned to the replica coefficient.

Subtract generalized entropy at the fixed reference curve X0 in the SAME
metric and state. With fixed or decaying endpoints, the coefficient of
epsilon^2 G in this shape-dependent difference is

```
C_shape[vhat] = (1/8) integral (vhat^p vhat^m+vhat'^p vhat'^m)dY
              +(1/4) integral fhat_a vhat^a dY
              +integral s_a vhat^a dY.                       (1)
```

Define F_a=fhat_a+4s_a. The Euler-Lagrange equations and decaying solution
are

```
J vhat^m=-2F_p,   J vhat^p=-2F_m,
(J^-1 F)(Y)=(1/2)integral exp(-|Y-Y'|)F(Y')dY'.              (2)
```

The factor eight in J vhat^m=-2fhat_p-8s_p follows from g_pm=1/2.
It cannot be replaced by a Euclidean orthonormal-frame factor without
transforming the components. The +1 in J is the AdS curvature term;
using -partial_Y^2 would change the problem.

If these fields and their first derivatives have the needed decay,
integration by parts and (2) give

```
C_shape,on=-(1/8)integral(vhat^p vhat^m+vhat'^p vhat'^m)dY
          =-(1/2)integral F_p J^-1 F_m dY.                   (3)
```

For the time-reflection-even spatial sector F_p=F_m, this is nonpositive.
It is a stationary Lorentzian normal functional, not a general minimum
under timelike deformations. Its second epsilon derivative is twice the
displayed coefficient. Finite-endpoint terms from hhat_aY vhat^a and the
Jacobi integration by parts must be retained until their limits are proved.

## Why a matter-only convolution is insufficient

Computing J^-1 s alone would omit fhat, which occurs at the SAME order.
It would therefore be a useful algebraic control at most, not the actual
mixed QES displacement. Likewise, integral vhat.s is one mixed term in
(1), not the full on-shell shape correction. No numerical value for
(2)-(3) should be reported as physical before the actual metric force is
available and checked independently.

A coordinate transformation shifts both hhat and the reference curve.
The isolated difference from a coordinate-fixed X0 is not automatically
a gauge-invariant observable. The fixed-X second metric/state terms,
counterterms and gravitational-entropy terms must use the same gauge and
cut prescription before the complete entropy is compared with replicas.
The vacuum matter shape Hessian enters only at higher order in G after
the renormalized area coupling is fixed; this does not authorize dropping
its divergent area counterterm and then counting it again in matter.

## Next decision and verification requirements

The existing angularly averaged operator constraints give an explicit
starting point, without guessing a metric. In diagonal areal gauge write
ds^2=-(A+epsilon G a)exp(2epsilon G b)dt^2
+dr^2/(A+epsilon G a)+r^2dphi^2, A=1+r^2. With the normalized wavepacket v,

```
T_tt=|v_t|^2+A^2|v_r|^2+A m^2|v|^2,
T_rr=|v_r|^2+|v_t|^2/A^2-m^2|v|^2/A,
T_tr=2 Re(v_t conjugate(v_r)),
a(t,r)=-16pi integral_0^r ds s T_tt(t,s)/(1+s^2),
b(t,r)=-8pi integral_r^infinity ds s[T_rr+T_tt/(1+s^2)^2],
hhat_rr=-a/A^2, hhat_tt=-a-2A b,
partial_t a=-16pi r A T_tr.                                 (4)
```

Regularity sets a(t,0)=0, and fixed boundary time sets b(t,infinity)=0.
The global limit must obey
a(t,infinity)=-8 sum_n (D+2n)|b_n|^2/Z, independent of t. In particular
it is NOT zero as for the older vacuum-to-pair tangent. For the primary
the independent known limiting potentials are
a=-8D[1-A^(1-D)], b=-4D A^(-D), so hhat_tt=8D. These are checks of
the first metric response, not a choice of a higher-order mass shift.
Equation(4) is inherited from the established constraint construction;
its actual finite-T evaluation and full Einstein-component checks are
still pending. The spatial force fhat must be obtained by transforming
this metric and its derivatives to the same null frame used for s_a.

The next bounded computation is the affine state's leading Einstein
constraint solution and fhat on the same reference geodesic. Reuse the
already normalized mode stress, solve its radial constraints with fixed
boundary time, and check the remaining Einstein equations/energy flux.
Use the static primary only as a known limiting control; finite T has
time-dependent radial cross terms even though its preparation is
time-reflection symmetric. No pure-source selected diagram is relabeled.

Then evaluate (2)-(3) only if the metric and entropy premises pass.
Check the inhomogeneous Jacobi equation and compare the stationary
functional to a direct normal-graph area expansion at fixed finite
endpoints before taking the endpoint limit. A gauge transformation must
be tracked through the corresponding fixed-X ledger, not just the shift.

This would supply ONE surface-dependent coefficient. It would not compute
the fixed-X second metric, interacting matter/reference response, or
counterterms. The separate [mixed interacting interface](holographic_mixed_wavepacket_orderG_20261024.md)
still needs its complete four-leg contour; free Wick factorization does
not factor an interacting exchange. The selected published PURE-source
graviton volume AND surface benchmark, including its uncancelled bulk
stress/matter term, remains open. Do not restart the dense production
merely because this free-field check passed.

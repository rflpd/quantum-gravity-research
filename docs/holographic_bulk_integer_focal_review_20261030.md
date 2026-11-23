# Independent integer-replica focal obstruction

2026-10-30. FINAL negative gate; sole owned file; stop08:22 UTC. No agents.

## F1. Exact interior rank loss at n=2

Keep a=tan(pi/8)=sqrt(2)-1, g=tanh(1/4)/2, radial R=2/5,
epsilon=1/25, and y_*=13/100. Since tanh(1/4)<1/4, g<1/8<y_*.
Set x_*=sqrt(a^2-y_*^2)>0 and z_*=4y_*/sqrt(3)=13/(25sqrt(3)).
Then R/2<z_*<R (indeed0.300<z_*<0.301), strictly inside the original
transition collar. For zeta_*=x_*+i y_*,
|a^2-zeta_*^2|^2=4a^2 y_*^2, and the inherited exact Schwarzian gives
|S_2(zeta_*)|=3/(8y_*^2), k=z_*^2 |S_2|/2=1.
Hence the two eigenvalues of z_*^2 g_ij are0 and4; g_zz=z_*^-2,
g_zi=0, and det g=z_*^-6(1-k^2)^2=0. The full pullback has rank2.
This is an exact identity, not a small numerical eigenvalue.

The Roberts map is smooth here: on the upper original bank0<Im w<pi,
f_2=a tanh(w/4) and f_2' are finite, with f_2'!=0. Its denominator
4|f_2'|^2+z_*^2|f_2''|^2 is strictly positive and its target height is
positive. Since the target hyperbolic metric is positive definite, rank2
of the pullback is rank2 of the developing-map differential. This is a
local focal failure of the boundary-normal coordinate congruence, not a
tanh coordinate pole or a curvature singularity of the smooth target.
Postcomposition by any smooth target isometry has invertible differential
and therefore cannot repair this rank loss.

## F2. Actual radial and cap factors are nonzero

The actual CollarWeight.raw uses w=e^(-z/epsilon)c(t)/(epsilon Z_w),
t=2z/R-1 on R/2<z<R, c(t)=1-10t^3+15t^4-6t^5.
Here c(t)=(1-t)^3(1+3t+6t^2)>0 and
c_z=-(60/R)t^2(1-t)^2<0. Thus
tau(z)=-w'(z)=e^(-z/epsilon)[c/epsilon-c_z]/(epsilon Z_w)>0
at z_*, since Z_w is positive. Both the continuum normalization and
the implemented positive-node quadrature normalization have that sign.

In cap_filter the code's GAP=tanh(1/4)=2g and default sign is MINUS.
At positive y_* use the BRA cap_filter(y_*,+1), not its default.
Its transition coordinate t_cap=(y_*-g)/g is strictly between0 and1:
g<y_*<2g. The expit exponent1/(1-t_cap)-1/t_cap is finite, so the
bra cap is strictly positive, however small. The reflected KET point
(z_*,x_*,-y_*) uses cap_filter(-y_*,-1) with the same positive value.
The opposite cap is zero at each point; no mixed-bank replacement is made.
For an elementary strict lower bound, tanh(1/4)>=1/4-(1/4)^3/3
=47/192>13/100, proving y_*<GAP without a floating-point comparison.

## F3. Positive heat and compact-center weights

ContinuumCollar uses CollarWeight(.04,.4) and heat length ell=.16;
its constructor includes both original negative-y centers and their
positive-y reflections. For any finite admitted bra center c,
H_ell(X-c)=exp(-|X-c|^2/(2ell^2))/(2pi ell^2)>0.
Thus F_c(z_*,X_*)=tau(z_*) cap_filter(y_*,+1) H_ell(X_*-c)>0.
The invariant scalar dual sqrt(2pi) z_*^(5/2)F_c is also nonzero.

The ORIGINAL source_grid has s in(0,2), angular parameter chi on the
circle, z_c=exp(-s-.5+i chi), center b+i eta=i(z_c-1)/(z_c+1),
omega=2|z_c|/|1+z_c|^2>0 and j(s)=exp(-s-1/s-1/(2-s))>0.
Its center density is proportional to omega^3 j(s)>0 on an open set;
all interior Gaussian quadrature weights are positive as well.
For example s=1 and chi=pi give a finite ket center (0,-coth(.75)),
with strictly positive density and a positive neighborhood of centers.
Reflection gives a bra center. This proves positive continuum weight;
it does not depend on a single discrete quadrature node carrying mass.

In particular the same-center bilocal preparation kernel also has a
positive weight when this focal label is paired with ANY other interior
label on the same nonzero cap. No conclusion about the sign of a tensor
stress, final graph cancellation, or a physical observable is inferred.

## F4. Small direct implementation check (not the proof)

Read-only in-memory execution used AST-extracted EXACT definitions of
CollarWeight, cap_filter and _source_grid with their declared dependencies;
no report main, model replay, or disk-writing import was run. Python bytecode
writes were disabled. At the point above, the implementation returned
z_*=0.3002221399786054, x_*=0.3932847254265159, k=1.0,
Z_w(order36)=0.9991528223929708, tau=0.30033016914905836,
cap_filter(y_*,+1)=cap_filter(-y_*,-1)=2.5698889858909474e-7.
The adverse default-sign call cap_filter(y_*) returned0 as expected.
One positive _source_grid(4,8) weight was0.008362523086900442;
its reflected center was(0.5966734331154273,1.5748949375063295),
with heat5.419810006190923e-18 and tau*cap*heat4.183091710433384e-25.
These decimals only illustrate the exact sign proof and the smallness.
They are not a lower-bound quadrature certificate or an observed anomaly.

## F5. Exact failure and limits of the negative gate

REJECT extending the near-one source-coordinate diffeomorphism/inverse
assumption to the entire unchanged source support at n=2. The focal label
is strictly interior to nonzero actual source support, with an open
neighborhood of nonzero weight. Removing a measure-zero focal surface
does not produce a smooth globally invertible chart over that support.
In particular a smooth single-inverse density formula dividing by the
Jacobian cannot be justified there by the earlier near-one estimates.

This does not refute the previous near-one interval, the smooth g_n
vacuum filling, its regular atlas, or the target H3 inverse. It does not
prove that an individual boundary-normal geodesic ceases to exist or that
every possible direct label-space distributional source is undefined.
Such a source could require a different pushforward/domain analysis;
that analysis and its physical interpretation are not supplied here.
No quantum-state invalidity, measured anomaly, entropy sign, or full
replica impossibility follows. The obstructed step is precisely the
claimed global FG normal-coordinate/source-inverse construction at n=2.

## Initial receipt

Full frozen FG1--6 read at SHA256
f3f33cf4131a89f0a4eb05dae0c3febfe2520ab158923182028be1ce0d7012be.
Read actual CollarWeight, cap_filter, ContinuumCollar constructor, and
source_grid definitions; positive center/heat receipt follows below.
Fresh direct08:11:39.327550 UTC:61%; direct08:12:05.836930:61%.
Watcher88170 confirmed live08:11:47.742332:61%; polled08:12, no new output.

## Provenance and operational closeout

Actual implementation SHA256 receipts:
- CollarWeight, scripts/holographic_bulk_collar_smear_transport.py:
  c36c449073fba64ba25f56c5be6d2ffe174d1fb71749c7aac0f7e8b5f7bc8478.
- cap_filter, scripts/holographic_bulk_heat_preparation.py:
  8c4369400f98e8f251448141e8167a01be0b9bfcf68c5b229fcdd90e9a2edfd7.
- ContinuumCollar, scripts/holographic_bulk_continuum_collar.py:
  28f870692e5511e02cdd1b6f724338d2cd4f058d088d0c94c2985f5aa96b8c72.
- source_grid, scripts/holographic_bulk_metric.py:
  49b405c232941d0334082f2c866b1a84cb96d3da34b95004c955856b999c1dd9.
These are targeted implementation reads, not reviews of their unrelated
campaign code. Checkpoint heads, occupied-bank fixed-profile definitions,
and the prior mixed-row radial regularity passage were also consulted.
No external literature was needed; FG's already-reviewed metric was used.

Direct guards additionally08:13:38.516879,08:15:05.803769 and
08:16:38.672514 UTC:all61%/continue. Successive direct gaps through here
26.509380,92.679949,87.286890,92.868745 seconds, all below120.
Watcher samples08:12:33.824335,08:13:19.896223,08:14:05.914368,
08:14:51.959830 were inspected, all61%/continue.
Mathematical review complete; final shutdown record follows.

Final direct08:17:25.426804 UTC:61%, gap46.754290 s; maximum gap92.868745 s.
Watcher88170 stopped with confirmed exit130 before08:17:25. Remaining samples
08:15:37.963597,08:16:23.952034,08:17:09.850405 inspected, all61%.
No pause/unknown, no agents, and no owned running monitor remain.
Review closed before08:22; no further mathematical work after closure.

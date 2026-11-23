# Smooth-replica transport: independent source-domain review

2026-10-28. Only this new file is owned; no nested agents. Reviewed parent
`holographic_bulk_smooth_replica_transport_argument_20261028.md` at SHA256
f8b22a54ef8b38a576d56aaf03db5245837a609def2e6bfae51e0b7a47740f67.
Scope: fixed physical COORDINATE density relative to the reference dmu3,
transported scalar domain, and scalar covariance form. The actual metric-
dependent geodesic-density derivative is independently assigned elsewhere.
Initial live quota76% at18:44:39UTC; watcher60921 confirmed18:44:40UTC.

## 1. Finite-n map, Jacobian and physical field factor: accepted

For v_n=arccoth(n coth(v)), direct differentiation gives
partial_v v_n=n/E_n^2, cosh(v_n)=n cosh(v)/E_n, with
E_n^2=n^2 cosh(v)^2-sinh(v)^2. Combining the two angular/transverse
factors1/n yields dmu3(F_n X)=E_n^-3 dmu3(X), exactly ST3.
On the chosen neighborhood n>tanh(V), E_n has a positive lower bound;
all source images lie in a common enlarged rectangle. The map is smooth
at v=0 by sinh(v_n)=sinh(v)/E_n and preserves that boundary.

Starting with O=int s(X)phi(F_n X)dmu3(X), the scalar pullback is
phi(F_n X)=N(X)^(-1/2)E_n(X)^(-1/2)U(F_n X). Thus changing variables
to Y=F_n X gives precisely

```text
(T_n Q)(F_n X)=E_n(X)^(5/2)Q(X), Q=N^-1/2 s,
||T_n Q||_2^2=int E_n^2|Q|^2 dmu3,
A Q=-V Q+(5/2)cosh(v)^2 Q,
V=-sinh(v)cosh(v)partial_v-theta partial_theta-u partial_u. (SD1)
```

No independent conformal-primary assumption is used. Differentiating
E_n at1 gives cosh(v)^2; differentiating the inverse map gives -V.
The checks div_mu3 V=-3cosh(v)^2 and V(log N)=cosh(v)^2 agree.
For real Q, 2<Q,AQ>=2 int cosh(v)^2 Q^2 dmu3 matches the derivative
of the exact squared norm, including its sign and coefficient.

## 2. Original source H1, including the angular derivative: accepted

With the parent's original F=tau(z)f_c(X), write
Q=sqrt(2pi)(2a)^(-5/2)P^(5/4)F. The displayed Killing vector K obeys
K(P)=2yP/a. Therefore

```text
partial_theta Q=sqrt(2pi)(2a)^(-5/2)P^(5/4)
                         [K(F)+(5y/(2a))F],
int dmu3 |partial_theta Q|^2
 =pi/(2a^2)int dx dy dz P|K(F)+(5y/(2a))F|^2.           (SD2)
```

The source measure is the original (2a)^3 P^-3/2 dx dy dz. Thus ST6's
constant and lower-z power are correct. K(F) uses tau' and first f
derivatives only; bounded C1 tau, its compact upper collar and the
Gaussian/cap factors make every polynomial moment finite uniformly
for the actual bounded centers. The first weak derivatives at upper
radial joins have no delta. CS1--2 plus SD2 prove the three-dimensional
optical H1 norm, not a forbidden Dirichlet spectral H1 source norm.

The nonzero trace at v=0 is retained. The chart-infinity singular point
lies on that boundary; integrability of the function and its classical
interior derivatives gives H1 on the open half-space. Source support
avoids the angular seam, so zero extension across that seam adds no
distribution. On the fixed spatial support, optical and flat H1 norms
are equivalent. Center differences have the same finite-moment bounds.

## 3. Strong L2 first derivative with boundary trace: accepted

Use an even H1 extension of Q across v=0, followed by smooth even
approximation with common outer and angle support. This is a source
extension only; the scalar covariance still uses its odd field domain.
The radial component V^v=O(v) is tangent to the boundary, so the flow
does not create a moving characteristic function or a boundary delta.
Extend the vector field smoothly beyond the common support neighborhood
if a complete auxiliary flow is desired; no actual trajectory is altered.

The chain rule and SD1 give uniform H1->H1 and L2->L2 transport bounds,
and the smooth-source fundamental theorem of calculus gives
||(T_n-I)Q/(n-1)||_2<=C||Q||_H1. Since A:H1->L2 is bounded there,
the approximation error in the difference quotient minus A is bounded
by C||Q-Q_j||_H1, uniformly in n. Take n->1 at fixed smooth Q_j, then
j->infinity: ST8 follows strongly in L2. No trace-zero approximation
is used and no quadratic Taylor error for an H1 source is asserted.

## 4. Bounded local covariance form and ST10: accepted

For0<=tau<=beta the exact n=1 multiplier is
C_1(p,tau)=[exp(-p tau)+exp(-p(beta-tau))]/[2p(1-exp(-beta p))].
On p>=1 it is uniformly bounded, including tau=0. Spectral calculus
and angular Cauchy--Schwarz bound the high part by C||Q||_2||R||_2.
On0<p<=1 its absolute value is O(p^-2), uniformly in tau. On the
COMMON closed spatial rectangle e_p^D(X,Y)=O(p^2), including v=0,
by the explicit smooth reflected cosh-distance formula. The integrated
low kernel is bounded; finite-area Schur and the finite angle interval
give the same bilinear bound. The omitted band below mu is O(mu).
This proves ST9 on the stated local support class and supplies no
global h^-2 source-vector theorem or added zero mode.

Both transported endpoints and their first difference quotients stay
in that common support class. By ST8 write T_n Q=Q+(n-1)AQ+o_L2(n-1).
Substitution into the bounded bilinear form yields

```text
d/dn B(T_n Q_c,T_n Q_d)|1=B(AQ_c,Q_d)+B(Q_c,AQ_d).       (SD3)
```

The product of the two first increments is O((n-1)^2); each remaining
error is o(n-1) by ST9. Thus ST10 needs no differentiated point kernel
or assumed cancellation of a boundary flux. Uniform center H1 bounds
dominate the difference quotients, so finite-variation center measures
and same-center approximations preserve the derivative.

## 5. Required branch, domain and source qualifications

Keep RS5--6's FULL transported scalar domain and noncompact transverse u.
No fixed RT wall or compact-u identification is allowed. For n<1 the
coordinate map need not extend to the whole reference horizon end;
its uniform source-neighborhood restriction is enough because the
global Green identity is supplied on the transported replica domain.
These are different assertions and neither replaces the other.

Use the original unwrapped positive-sheet angle. The chosen n interval
keeps all images strictly between0 and beta. Crossing pi is harmless;
independently wrapping or re-reflecting one bank would change the source.
The local boundary-tangent flow is not a globally periodic smooth vector
field on the circle. The source gap justifies its local use; RS7's seam
and full-action/interface contributions have not been declared zero.

ST10 holds for the density s fixed relative to REFERENCE dmu3. It does
not hold the invariant scalar source amplitude or the actual geodesic
operator fixed under arbitrary metric changes. For an actual s_n the
conditional replacement AQ -> AQ+N^-1/2 dot s requires strong L2
differentiability in this SAME common-support/seam-gap source topology.
Bare global L2 control without that localization is not what ST9 proves.
The existence and value of that geodesic derivative are not reviewed here.

Keep C0 fixed, both endpoint terms and the original source normalization.
Geometry and period are already combined in the exact pullback; adding
the isolated fixed-background period derivative again double counts it.
No full metric/cut kernel, selected E/L, surface term or entropy follows.

Final disposition18:48UTC: ACCEPT parent ST3--ST10 in the fixed-coordinate-
density/transported-scalar-domain scope at the unchanged hash above.
The conditional actual-source extension has the qualifications in section5;
its metric-dependent geodesic derivative was not audited here. Core saved
18:47UTC, before the18:49 checkpoint. Last guard76% at18:48:28UTC; own
watcher stopped18:48UTC. Direct-guard interval18:44:39--18:47:05 was146s,
exceeding120s; watcher sampling does not excuse that cadence failure.

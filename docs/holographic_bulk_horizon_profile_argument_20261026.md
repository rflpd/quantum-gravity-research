# Original scalar horizon kernel and the signed leading flux

26 October2026. Parent construction for the bounded horizon-profile
interval. Original scalar m^2=-3/4, Delta=3/2, same-c source rows,
fixed collar/heat/cap and minimal metric stress are retained. This is
not yet the full cap/fold limit or the physical entropy correction.

## 1. Use the actual Dirichlet image propagator

The scalar image propagator from [B1](holographic_bulk_integrated_charge_bounds_20261025.md)
can be written in terms of the AdS invariant Z as

```text
F(Z)=1/(4pi sqrt(2)) [(Z-1)^(-1/2)-(Z+1)^(-1/2)].        (HP1)
```

Its short-distance singularity is 1/(4pi distance); the image subtraction
selects the Delta=3/2 boundary branch. The analytic square roots are fixed
by the positive Euclidean values and the original thermal strip. This
uses the conformal simplification of the free equation at this mass;
the action variation remains the MINIMAL stress of the prior calculation.

For observation (r,v,u), source (0,v',u'), and angle alpha=2d in (0,2pi),
the scalar covariance T_B(r;d)=W0(r+i alpha) has

```text
Z=[cosh(v)cosh(v')cosh(u-u')-cosh(r+i alpha)]
                                               /[sinh(v)sinh(v')]. (HP2)
```

The physical contracted wave is int dmu_opt(Y) sqrt(N') Q(Y) F(Z).
This follows because the optical covariance is sqrt(N N') times the
physical covariance and the observation wave is multiplied by N^-1/2.
In particular the raw Q, not a creation amplitude, is the source here.

Put q=exp(r-v), zeta=q exp(i alpha), and

```text
a_-(Y;u)=cosh(v')cosh(u-u')-sinh(v'),
a_+(Y;u)=cosh(v')cosh(u-u')+sinh(v'),
H_Q(zeta,u)=1/(4pi sqrt(2)) int dmu_opt(Y) Q(Y)
 [(a_--zeta)^(-1/2)-(a_+-zeta)^(-1/2)].                 (HP3)
```

The factor sqrt(N') cancels the sinh(v') factor of HP1 exactly. Thus
HP3 has no omitted singular source lapse. Since v' is in the original
common compact C, a_->=exp(-v')>=exp(-V_C)>0. For fixed compact u all
a_+ are bounded as well. H_Q is analytic off the positive real cut
starting at this strictly positive threshold. For real Q it obeys
H_Q(conjugate zeta)=conjugate H_Q(zeta).

## 2. The actual moving-horizon limit and its branches

The exact finite-v kernel after the same lapse cancellation replaces
a_+/- and zeta in HP3 by

```text
a_v,+/-=coth(v)cosh(v')cosh(u-u') +/- sinh(v'),
zeta_v=[q exp(i alpha)+exp(-2v) q^-1 exp(-i alpha)]
                                                   /[1-exp(-2v)]. (HP4)
```

For q in a compact positive interval, u compact and alpha separated
from0 and2pi, this converges with its fixed first jets to HP3 at
O(exp(-2v)) times ||Q||_L1(C). The denominators are uniformly separated
from zero because a_+/- is positive and zeta is off its cut; alpha=pi
is harmless. Source integration is consequently legitimate without
an unproved global h^-2 vector. This is an actual radiation limit on
separated-angle compact patches, not just a formal mode asymptotic.

Using the original sign/thermal dictionary, the prospective profiles
in causal-action CA9 are

```text
b_B(q,u)=H_QB(q exp(i alpha),u),
c_A(q,u)=H_QA(q exp(-i alpha),u),
f_Q(q,u)=[H_Q(q+i0,u)-H_Q(q-i0,u)]/i
 =1/(2pi sqrt(2)) int dmu_opt Q(Y)
 [(q-a_-)_+^(-1/2)-(q-a_+)_+^(-1/2)].                  (HP5)
```

The last line is the causal sin(rh)/h convention, not i times that
wave. Its boundary values initially mean locally integrable functions
and distributional derivatives. The threshold kernels in the last
line are integrable; a derivative may NOT be replaced by an ordinary
nonintegrable power without its distributional definition. Endpoint
angles, first-jet convergence on the cut, and strong flux estimates
for the actual source are the separate domain review's task.

## 3. A contour identity for the actual horizon profiles

Fix u and two original compact L1 source rows Q_A,Q_B. Set A=H_QA,
B=H_QB and E=exp(i alpha), with0<alpha<2pi. Image subtraction gives
H_Q(zeta)=O(|zeta|^-3/2) and H_Q'(zeta)=O(|zeta|^-5/2), uniformly on
large circles, since their radii exceed every a_+. Both are analytic
near zero. Apply Cauchy's theorem to

```text
P(zeta)=A'(zeta) B'(E zeta).                            (HP6)
```

Its only cuts are the positive ray for A and the ray E^-1 times the
positive ray for B. They are distinct at this fixed alpha. Their
oriented discontinuities, including the second ray's Jacobian, obey

```text
int_0^infinity dq Disc A'(q) B'(E q)
+E^-1 int_0^infinity dq A'(E^-1 q) Disc B'(q)=0.         (HP7)
```

The outer circle vanishes by P=O(|zeta|^-5); the inner circle vanishes
by analyticity. Boundary derivatives are distributions inherited from
HP3. Equivalently integrate by parts on each cut so that Disc H, whose
thresholds are locally integrable, multiplies the derivative of the
other analytic factor. For example the first term becomes
-E int Disc A(q) B''(E q) dq. This fixes the contact/finite-part meaning
from the analytic kernel rather than adding an adjustable subtraction.
The second factor is smooth on that cut for fixed nonzero alpha.

The leading signed scalar flux in causal-action CA11 is

```text
I_alpha(u)=int_0^infinity dq [
 exp(-i theta_>) f_A'(q,u) b_B'(q,u)
+exp(-i theta_<) c_A'(q,u) f_B'(q,u)].                  (HP8)
```

Here theta_>=theta_<+alpha, b_B'=E B'(E q), and
c_A'=E^-1 A'(E^-1 q). Substitution converts HP8 into exactly
exp(-i theta_<)/i times HP7. Thus I_alpha(u)=0 in the declared
distributional cut pairing for every fixed separated endpoint pair.
It is NOT a pointwise cancellation of the density. Both original
endpoint phases and the derivative chain rules are essential.

The leading horizon metric factor H_VV(0,V,u) is independent of q.
Therefore its pairing with this fully q-integrated leading scalar
coefficient vanishes on compact V,u tests within this profile-level
scope. No special value, gauge choice or fitted amplitude for the
actual cap was used. The result holds for its original source rows,
not only for specially selected modes or a changed source state.

## 4. What is still needed for the original noncompact response

HP7--8 do not justify exchanging the large-v limit with all q, source
angles, V and u, nor multiplying coincident boundary distributions at
alpha=0. The actual source's boundary regularity may strengthen those
statements; the domain review must establish it before use. A nonzero
finite remainder, horizon distribution or source-row/contact term is
not set to zero by cancelling only the leading radiation coefficient.

In particular one still needs an integrable remainder in the moving
regions, the negative-s/past horizon with its actual orientation, both
ordered geodesic source rows and reference contacts, and the cap's
physical trace/current/state matching. Neither the selected published
E/L graph nor its complete volume-plus-surface answer is obtained by
renaming this assembled matter-vertex cancellation. The full goal is
ACTIVE and incomplete; no new physics or full entropy value is claimed.

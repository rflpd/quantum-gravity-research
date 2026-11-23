# Actual compact source support in the modular contour

2026-10-24. Analytic continuation of the
[mixed modular kernel](holographic_mixed_modular_kernel_20261024.md) to the
specified source geometry, at the level of insertion locations. This does
not compute a correlator, conformal source weight, or gravitational term.

## Fixed interval and conformal maps

Keep the boundary interval |phi|<pi/4 on the global cylinder. With
zeta=exp(tau+i phi), choose the already used rotated Cayley chart

```
w=i(zeta-1)/(zeta+1),  R=tan(pi/8),
eta=(R+w)/(R-w).
```

At tau0 the interval maps to -R<x<R; phi orientation is reversed.
The ket source tau=-T-s<0 maps to Im w<0 and Im eta<0. Define
theta_abs=-arg eta in(0,pi), a=theta_abs/(2pi), b=1-a. The reflected
bra is at angle2pi a and the ket at angle2pi b on the thermal circle.
This matches R_ab in the modular-kernel supplement; interchanging the
operator labels without changing the ordering is not permitted.

For |zeta|<=exp(-T), elementary Mobius bounds give

```
m=tanh(T/2) <= |w| <= 1/m,
Re eta=(R^2-|w|^2)/|R-w|^2,
Im eta=2R Im w/|R-w|^2 <0.
```

If m>R, then Re eta<0, so a>1/4 uniformly. The threshold is

```
Tcrit=2 atanh(tan(pi/8))=0.8813735870195429... .
```

This is sufficient for every pair of source locations to obey a+a'>1/2,
the positive interpair-power condition derived earlier. A conservative
uniform lower bound on that power follows from
theta_abs-pi/2=atan[(|w|^2-R^2)/(-2R Im w)]:

```
a+a'-.5 >= atan[m(m^2-R^2)/(2R)]/pi >0,   T>Tcrit.
```

The lower estimate is used only when its numerator is positive; no
negative-numerator division bound is inferred for T<Tcrit. Each source
also has b-a>0 uniformly, since its closed support is compact and its
image stays away from the real eta axis. Thus all four gaps in the
particular four-insertion representation are positive.

| T | All-source positive-gap condition | Conservative interpair lower bound |
|---|---|---:|
| 0.5 | Fails | Not supplied |
| 1 | Passes | 0.007452546376888158 |
| 2 | Passes | 0.11434005343505196 |
| 3 | Passes | 0.1960404545645139 |

Failure at T0.5 is concrete, not merely failure of our bound. At phi0
(the ANGULAR COORDINATE zero, not the interval half-width) and sufficiently
small positive s, w=-i tanh((T+s)/2) has |w|<R, giving a<1/4. The bump
j(s) is strictly positive on such an open set. Two such insertions have
negative interpair power. This does not prove that the physical Hessian
diverges: alternative contour/domain analysis could still be possible.

## Interpretation and next calculation

The T1,2,3 wavepacket pilots therefore pass this SOURCE-SUPPORT condition.
They are still exact mixtures of finite-T wavepackets, not exact primary
states. Their reported state trace distances do not bound entropy error.
As T tends to infinity, the circle images approach eta=(R-i)/(R+i), so
a approaches3/8 and the interpair gap approaches1/4. The source amplitudes
and conformal weights must be treated together in that limit.

Next write the full conformally transformed, normalized source measure
and insert the leading generalized-free four-point function into the
derived modular kernel. Use an unfitted calculation at T1,2,3, preserving
this state definition. Prove the real-modular-time tail/domain control,
check the primary limit separately, then decide what order-G matter and
graviton terms can be represented on the same contour. Positive angular
gaps alone are not full UV/IR, gravitational gauge, or renormalization
control. The published pure-source volume/surface benchmark remains a
separate requirement of the active goal.

# The crossed real-scalar source requires a trace sector

2026-10-24. Apply the project's existing canonical trace decomposition to
the newly identified crossed two-stress block. This is a physical input
qualification, not a new gravitational law or a completed propagator.
The original argument and numerical pilot remain frozen.

For the global Euclidean kernel write

```
f_b(X)=sqrt(1+r^2)cosh(tau-tau_b)-r cos(phi-phi_b),
B_b=(2 f_b)^(-3/2)/sqrt(2*pi),
R_bc=cosh(tau_b-tau_c)-cos(phi_b-phi_c).
```

Direct differentiation with metric diag(1+r^2,1/(1+r^2),r^2) gives
grad f_b . grad f_c = f_b f_c-R_bc. Both B legs solve KG with m^2=-3/4.
The canonical bilinear stress is

```
S_ab(u,v)=partial_(a u partial_b) v
           -g_ab[(grad u).(grad v)+m^2 u v]/2.
```

Its trace in three dimensions is therefore

```
tr S(B_b,B_c) = (9/8) R_bc B_b B_c/(f_b f_c).
```

For b=c this vanishes, explaining the special traceless mean-source leg.
For the actual opposite caps |tau_b-tau_c|>=1, hence
R_bc>=cosh(1)-1>0. Also f_b,f_c and B_b,B_c are strictly positive at
every finite Euclidean bulk point. Consequently the crossed block obeys

```
g_X^ab g_Y^cd M_cross,ab,cd
 = 8 tr S_X(B_b,B_c) tr S_Y(B_b,B_c) > 0.
```

Integration with the original nonnegative, nonzero ket/bra source preserves
strict positivity on fixed bulk compacts. Thus this block is not a TT tensor
source in either leg in general. Projecting it onto TT and omitting the
rest cannot be justified by the old same-point source's tracelessness.
This assertion concerns this block; it does not assert positivity of the
full two-stress response or of a gravitational/entropy contraction.

## Required trace completion

The previously derived product identity for any two KG solutions is

```
tr S(u,v) = -(Box-3)(uv)/4.
```

Use the existing Einstein convention E[h]=8*pi*G*S. For h_conf=2 psi g,

```
E_ab[h_conf]=-Hess_ab psi+g_ab Box psi-2 g_ab psi,
tr E[h_conf]=2(Box-3)psi.
```

The explicit particular choice psi=-pi*G*u*v supplies the required trace.
Its conserved traceless remainder is

```
S_rem = S - E[2 psi g]/(8*pi*G)
      = S + (g Box-Hess-2g)(uv)/8.
```

This is an algebraic split of the SAME minimally coupled stress and metric
equation. It is not a switch to a conformally improved matter action.
The tensor response must change with this split; keeping an old TT response
unchanged double counts or omits terms. The particular conformal field does
not fix homogeneous solutions, boundary/source data, the allowed gauge,
or the metric covariance that contracts the other stress vertex. Those
conditions still require the action-selected common prescription.

This applies the trace identity in
holographic_bulk_cap_constraint_results_20261013.md to a different,
crossed matter contraction. It does not redo the earlier finite-heat source
calculation or establish global/domain control for this new source.

## Prospective saved-tensor check

Before creating trace-check.json, contract the saved finest time48/angle96
mean and crossed arrays with the exact diagonal inverse metrics for the
two original bulk pairs. Independently integrate the positive closed trace
formula over every source pair at those settings, using a blocked direct
sum. Require relative agreement with the crossed tensor double trace <1e-10,
strict positivity, and |mean double trace|/|cross double trace|<1e-12.
Retain both values, differences and input hashes. This checks canonical
stress normalization and trace handling; it is not an integrated graviton,
counterterm or modular-surface test.

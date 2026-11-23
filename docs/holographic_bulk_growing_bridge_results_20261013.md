# Growing metric closes the nonlocal raw-remainder gap

## Full radial action, not a fitted boundary term

The [induced raw bridge](holographic_bulk_induced_bridge_results_20261013.md)
left3|P|^3/256 after volume subtraction. The missing contribution is now
derived from the existing wall-fixed metric q=z^2 C2+C0+R, not inferred
by defining it to equal that gap. Keep q(w)=0 and a trace probe v=2aI
with a0=a(0) allowed nonzero and vanishing upper-end data.

The [EH/GHY/area reduction](holographic_bulk_gravity_hessian_argument_20261013.md)
cancels the lower algebraic endpoint before boundary conditions are
imposed. Its radial Hessian is

```
G_full=-integral a'(s)*tr q'(z)/(16pi*z) dz.
```

Thus C0 contributes nothing, while z^2 C2 contributes
a0 trC2/(8pi). This remains valid for a boundary-metric derivative, even
though v is no longer a Dirichlet tangent. q(w)=0 also independently
eliminates the mixed lower-area term. Tangential integrated curvature
drops with the stipulated support/periodicity; no extra local J was
inserted into the gravitational action density. No lapse or shift is
missing within this genuinely radial-gauge subspace. A patched metric
with normal components would require them again.

## Independent constraint and remainder data

Use the [finite-heat metric](holographic_bulk_heat_outer_argument_20261013.md),
Q=r+t, D=rt-k.l, E=exp[-ell^2(u^2+p^2/4)], C=16pi^2/sqrt2. Its
wall constraint and independently integrated remainder derivative give

```
tau=tr q'(w)=2CE*(1-wQ/2+w^2 D),
tr R'(w)=CE*(-4rt*w/Q+2),
tr C2=(tau-tr R'(w))/(2w)=CE*[wD-(r-t)^2/(2Q)].
```

After dividing the gravitational Hessian by sqrt2*pi, the growing
contribution is therefore

```
Gbar_grow=a0 integral_loop E*[wD-(r-t)^2/(2Q)].
```

It is nonzero precisely because integral a'=-a0. The earlier a0=0
calculations legitimately did not see it; their conclusion cannot be
extended to a boundary-varying probe.

## Exact finite-regulator cancellation

The scalar DN minus raw-remainder coefficient is -(r^2+t^2)/Q.
Subtracting the newly retained growing piece gives

```
-(r^2+t^2)/Q-[wD-(r-t)^2/(2Q)] = -Q/2-wD.
```

Adding both heat legs yields the exact plane identity

```
delta F_scalar,heat-Gbar_full = a0*(H+C_conformal-wB).
```

The right side is the old physical graph response kernel, despite the
different metric probe. It depends only on induced data a0, not the
remaining radial profile. Numerical evaluation independently integrates
the growing kernel and the graph expression. At w=0 its renormalized
finite part is +3|P|^3/256, exactly cancelling the previous nonlocal gap.
At finite w it also carries the required wall-dependent terms. Nothing
has been fitted and no nonlocal counterterm was added.

## Important counterterm extension correction

Equality to the graph RESPONSE is not permission to vary its old
extrinsic-curvature functional unchanged. On a fixed-wall trace probe,
delta K=-2w*a1*omega, whereas on the physical graph
delta K=w^2*p^2*a0*omega. Direct reuse would introduce a1 dependence
into a combined response that has none.

A linear induced-only representative for the combined divergence is

```
Fdiv_boundary=integral sqrt(g0) J [
 1/(8sqrt(pi)ell^3)+R0/(64sqrt(pi)ell)
 -w*R0/(32pi*ell^2)
 +w*Delta0 R0*log(1/(mu*ell))/(256pi)].
```

Its variation at flat g0 is a0 times

```
1/(4sqrt(pi)ell^3)-w*p^2/(16pi*ell^2)
 +p^2/(32sqrt(pi)ell)-w*p^4*log(1/(mu*ell))/(128pi).
```

This is equivalent to replacing K-2 by w^2 R0/2 in the graph divergence
representative, ONLY at this linear trace level. Separate symbolic
tests verify it and the erroneous a1 dependence of direct extrinsic reuse.
It is a subtraction of the COMBINED response; do not automatically assign
it as the complete independent scalar counterterm or a nonlinear joint
action. Radial contacts remain removed in the previously declared order.

With this stated linear subtraction, heat-first removal at fixed wall
leaves -a0*w*p^4/(256pi)*[log(16mu^2/p^2)-EulerGamma-3]. Its subsequent
fixed-momentum w->0 limit is zero. Full tensor covariance, nonlinear
completion, global gauge/state selection, arbitrary cap/QES domains and
the interacting reference are not proved by this trace identity.

## Verification and review

Five production gates, fresh full replay/six input hashes and three
focused tests pass. Independent graph/growing comparison discrepancy
is at most1.48e-12; angular96/144 refinement is below2.55e-13.
At w=0,p=1, subtracting the growing divergence -1/(32sqrt(pi)ell)
gives .01180476205,.01176777060,.01174477577,.01173214310 for
ell=.1,.05,.025,.0125, approaching3/256=.01171875. The finest relative
error is.001143; no finite-cutoff value is called the exact limit.

Report: `data/derived/holographic-bulk-growing-bridge-v1/report.json`.
SHA256: `f0701d7c41ff4b774f27e3daf0af01346559e6812991433344402e6770d2c40f`.
The induced-only subtraction tests are a separate supplement, not
retroactively added to the production report provenance. Both supplement
tests pass; test SHA256 is
`1b3716745b76683596b99ad83b07d5049e76af61728cad79df7160b9218a4c9e`,
protocol SHA256 is
`27d73143a052f9e9da873f0b1778c16e75b02498298acebf6eca9d4903fdcebd`.
All command sessions terminated; no failed gates in this batch.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_growing_bridge.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_bulk_growing*.py' -v
```

Poincare (01a135be-c147-71c0-bf7c-24e63dd9e312) independently checked
the action domain, lower-area cancellation, growing normalization and
exact trace identity. The reviewer identified the crucial distinction
between reusing the graph kernel and varying its extrinsic functional.
Read-only analytic review; no numerical rerun. Completed and closed;
no external peer review or novelty claim.

Next establish the induced-boundary functional on the remaining tensor
directions and identify how the same finite-regulator representative
transforms to the physical modular gauge with its boundary and surface
terms. Do not repeat the raw-gap search: it is closed in this radial
trace domain. The full selected diagram and entropy remain unfinished.

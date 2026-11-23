# Finite assembled fold: exact contour and integrable spatial tails

26 October2026. Physical interval10:08:40--10:28:42 UTC,1202seconds;
reassessment recorded two seconds past the1200second ceiling. No automatic
renewal. Both completed reviewers were closed. Full reconstruction goal ACTIVE/incomplete. This result
controls the assembled matter volume vertex for a stated regular-frame
metric class. It does not yet prove that the actual cap belongs to that
class, identify the selected E/L graph, or compute physical entropy.

## What changed

The [parent FF1--8](holographic_bulk_finite_fold_argument_20261026.md)
and [action review FF1--14](holographic_bulk_finite_fold_action_review_20261026.md)
combine the two original terms before estimating them. The FULL minimal
scalar stress, exact modular weight and parameter derivatives become a
counterclockwise inner-circle integral. Its coefficient is
1/(2sqrt(2)i) per ordered Wick assignment, with the spatial volume
retained. Both endpoint phases and the second-cut Jacobian are essential.

Action FF15 also identifies the actual fixed-v cut products and their
coincident-angle limits using L2 first jets; the uniform circle estimates
then provide spatial and angular domination. Arbitrary simultaneous
spectral/spatial limits are not inferred.

The circle is not set to zero: it encloses the modular pole and inner
source cuts. Moving it within the proved cut-free annulus from exp(-v)
to b exp(-v), b>1, gives the exact absolute kernel bound

```text
2pi b exp(-t)/(b^2-exp(-2t)) <= 2pi b exp(-t)/(b^2-1).
```

This is uniform even at t=0. It retains the initial-fold contribution
and avoids an artificial divergent bound at that endpoint.

The [domain review FD1--20](holographic_bulk_finite_fold_domain_review_20261026.md)
controls all physical scalar jets and the mass term on this circle.
Outside a fixed closed optical compact region, the resulting density
is bounded by

```text
C exp(-t) sech(v)^2 cosh(u)^(-3) |H_static(t,v,u)|
                                           ||Q_A||_2 ||Q_B||_2.
```

This includes large v, large |u| and the AdS endpoint v=0. The exact
frame transformation makes this integrable for bounded Poincare-frame
metric fields. The remaining compact region uses the prior causal and
Hardy theorem. Thus the whole positive-fold assembled volume vertex
has a controlled spatial extension for that metric class, with the
original source integration and inherited iterated cutoff order.

The action review additionally derives the negative fold: reverse the
time pullback on the tensor, replace theta by 2pi-theta and E by E^-1.
The fold orientation and odd causal-wave sign cancel; mixed time-space
metric components change sign. The same bounds then apply on that half.
The domain review's independent proof is for the positive fold; the
parent checked the action review's explicit negative-fold sign map.

## The remaining actual-cap requirement is explicit

For spatial tails an even weaker sufficient condition is
M_Poincare in L^q(dV), q>2. The dual weight belongs to L^p for
2/3<p<2, with the conjugate Holder choice p>=1. This tail criterion
does not replace the compact-region continuity requirement by arbitrary L^q.

The actual cap has the required initial weighted Cauchy regularity.
However the saved inputs do NOT establish the uniform reflecting
tensor propagation bound FD22 needed to turn those data into the
spacetime regularity norm. Euclidean coercivity and a compact-tested
causal kernel do not by themselves provide that estimate. The actual
homogeneous cap cannot be replaced with the later sourced mean metric.

Next derive or disprove FD22 for the ORIGINAL full tensor realization,
or prove its actual cap's L^q/compact-region bounds directly. This is
the specific remaining metric-domain test; do not repeat the scalar
horizon cancellation or infer cap membership from smooth sampled data.
Both geodesic source rows, reference/order contacts, the physical
EH/GHY/RT current and actual-state/selected-graph comparison remain open.

## Checks and scope

[Six mechanical gates](../data/derived/holographic-finite-fold-20261026/checks-v1.json)
from [the script](../scripts/holographic_bulk_finite_fold_checks.py) pass.
They check the exact fold measure, ray rotation, full null derivative,
circle weight and orientation. Removing the finite-v parameter derivative
gives error0.048; removing the ray Jacobian gives error0.79; reversing
the contour changes the known control by relative error2. These controls
check algebra and signs, not actual tensor evolution or physical entropy.

The exact [action core read by the domain reviewer](../data/derived/holographic-finite-fold-20261026/action-core-domain-reviewed.md)
is preserved with its matching recorded hash. Both reviews accept the unchanged parent SHA256
`f8b94590cc73c2386f995d709e9803611633d0bcc20fc786e9de1e4b2b724f96`.
The parent's conditional scalar-bound wording is resolved by the completed
domain review, preserving its reviewed bytes. No new data production,
external peer review, fitted correction, full E/L residual or new-physics
claim is made.

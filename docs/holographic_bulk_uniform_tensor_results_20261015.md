# Constant Tensor and Sampled Infrared Limits

The constant tensor was calculated from independent uniform x/y metric
variations, not assigned by the nonzero-mode reconstruction. Same
ell=.16, epsilon=.005 comparator, source16, y-grid1537,length10:

    Bxx=2.3096843454639746
    Byy=2.3069675730929413
    Bxy=0 by transverse oddness
    trace=4.616651918556916.

It is not assumed isotropic. The zero curvature of these uniform flat
families makes the candidate curvature-reference derivative zero; other
unselected local references may still affect boundary stress conventions.

Finite-metric functional reevaluation gives dW/dsx=4.619368690805814 and
dW/dsy=4.613935146258186, matching2Bdiag to relative2.174e-11. Independent
x-scaling identity Bxx=Wket agrees2.665e-15. Source16->24 and box10->20
tensor norm changes1.28884e-4 and3.24170e-5. One finite-metric test passes.

Directional differences from the constant tensor:

| Direction | magnitude .01 | magnitude .001 |
| --- | --- | --- |
| x | 1.89356e-5 | 1.89357e-7 |
| y | 1.97294e-4 | 7.03950e-5 |
| diagonal | 1.13196e-4 | 4.97701e-5 |

All declared1e-3 comparisons pass. The y and diagonal errors do not show
the same q^2 decay as the x direction; retain this finite-domain/regulator
qualification. Small qy is not a torus Fourier frequency. This is sampled
infrared consistency, NOT proof of a unique global limit or decay domain.

Report: `data/derived/holographic-bulk-uniform-tensor-v1/report.json`.
Ten inputs hashed; no full replay or independent agent review. Session79052
exited zero. No new failures. Existing failed scientific comparisons stay
unchanged. The complete entropy/gravity objective remains ACTIVE.

IMPORTANT next step is the variational boundary-condition audit in
`holographic_bulk_boundary_condition_audit_20261015.md`. A calculated
boundary metric response is not automatically an extra forcing condition
for the previously accepted fixed-boundary-metric bulk inverse.

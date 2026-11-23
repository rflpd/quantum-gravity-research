# Angular Refinement And Corner Checks

## Setup

Fix radial degree18. Use angular degrees18,22,26 on a new32x24 clustered
training grid (768 points). The highest angular order has14 even modes and24
positive-angle training locations; this is oversampled but not a proof against
aliasing. Assemble25 fresh interior test points and30 horizon-axis corner points,
including x=.9995 and abs(u)=.997. Eight workers construct the cache.

Keep equation-derived asymptotic rows, free radial scale and constant kappa.
Use r^4 frame/component normalization with column equilibration at all orders;
at degree26 also use r^2 and row-norm controls. Compare fields and derivatives
on522 points including coordinate endpoints. Endpoints are used for smooth H
functions only, not for evaluating the singular-coordinate metric operator.

## Residual Results

| Angular degree / scheme | Interior raw | Interior r^4-frame | Corner raw | Corner r^4-frame |
| --- | ---: | ---: | ---: | ---: |
| 18 / r^4 | 2.008e-5 | 1.762e-4 | 6.300e-4 | 3.430e-3 |
| 22 / r^4 | 2.829e-7 | 2.803e-6 | 1.626e-5 | 8.856e-5 |
| 26 / r^4 | 2.827e-7 | 8.105e-5 | 9.494e-6 | 1.483e-4 |
| 26 / r^2 | 1.916e-9 | 6.522e-5 | 6.675e-6 | 2.694e-4 |
| 26 / row norm | 3.493e-9 | 5.467e-5 | 6.358e-6 | 2.437e-4 |

All systems retain full column rank:643,775,907 coefficients for the three
angular orders. Equilibrated r^4 condition numbers range1.09e6 to1.74e6;
degree26 r^2 is3.27e8 and row norm3.79e5.

The degree18 free scale -1.118755534814 agrees closely with the prior18-angle
training result -1.118755534805, so this particular scalar diagnostic is stable
under the training-grid change. This is not a complete field-level grid test.
Degree22/26 r^4 scales are-1.118738201929/-1.118738789038; degree26 r^2 and
row-norm controls give-1.118737482277/-1.118737602657.

## Field And Derivative Differences

r^4 degree18->22 maximum field change is1.730e-5; degree22->26 is5.878e-7.
Second-derivative maxima (rr,ru,uu) decrease from the first step's
(0.04965,0.06010,0.12004) to(0.001579,0.003432,0.004950) on the second step.
The latter maxima remain on the horizon near the axis. Polar theta-theta and
r-theta changes on the second step are3.927e-5 and1.990e-4.

At degree26, r^4 vs r^2 field disagreement is1.304e-6, and r^4 vs row norm is
1.184e-6. Corresponding second-derivative disagreements still reach0.00328 and
0.00320. Angular refinement substantially reduces the former multi-unit weight
instability, but these are coordinate ansatz-field comparisons, not invariant
curvature errors or certified error bounds.

## Decision

DIAGNOSTIC_ONLY. Angular truncation was materially contributing to the corner
problem and weighting sensitivity. However, r^4-frame residuals worsen from
degree22 to26 despite smaller raw corner residuals and improved field changes.
Do not select whichever norm/order looks best and call the metric converged.

Next locate the residual maxima and compare fresh source/operator precision
near those points, then cross-refine radial order at angular26. Retain multiple
weights and the degree22 control. Before attempting higher-order prediction,
distinguish radial truncation, finite sampling and numerical cancellation near
the horizon/axis. No physical metric qualification, ringdown inference or new
physics.

## Reproduction

`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_rotating_angular_refinement.py --verify`

All coefficients, locations, points and hashes are retained in
`data/derived/sgb-rotating-angular-refinement-v1/`. Numerical replay uses the
shared atol1e-10/rtol1e-8 comparator, with exact metadata/hashes. Replay refits
the cache rather than independently reconstructing its tensors.

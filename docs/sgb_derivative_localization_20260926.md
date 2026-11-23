# Derivative Difference Localization

## Method

Read saved equilibrated r^2/r^4 fits at radial degrees14 and18, angular degree18.
No coefficients, equations or weights are changed. Evaluate on1485 points,
including compact radial coordinate x=1 and angular coordinates u=+/-1.
The denser grid is not a strict superset of the previous195-point grid;
reported maxima are sampled diagnostics, not guaranteed global bounds.

Compare whole-domain, interior (x<=0.9,abs(u)<=0.9), near-horizon, near-axis,
exact-horizon and exact-axis subsets. Here "interior" excludes the horizon
and axis, but includes the large-radius end of the sampled domain.

In addition to r/u derivatives, compute derivatives of each H function under
u=cos(theta):

    H_theta = -sqrt(1-u^2)*H_u
    H_theta_theta = (1-u^2)*H_uu-u*H_u
    H_rtheta = -sqrt(1-u^2)*H_ru.

These are ansatz-function derivatives, NOT a full metric/tensor transformation
or invariant curvature errors. Polynomial endpoint evaluations are well-defined;
the singular Boyer-Lindquist metric itself is not evaluated at the endpoints.

## r^4 Radial14 ->18 Results

Every whole-domain derivative maximum occurs in H3, the common radial/angular
metric correction. The maximum field difference is2.613e-6 at x=.99,u=-.99.

| Derivative | Whole-grid maximum | Interior maximum | Whole-grid location |
| --- | ---: | ---: | --- |
| rr | 0.03207 | 0.0003543 | x=1,u=-.99 |
| ru | 0.03835 | 0.0002149 | x=1,u=-1 |
| uu | 0.03009 | 0.0006591 | x=.97,u=-1 |
| theta-theta | 0.0003142 | 0.0001555 | x=.97,u=-1 |
| r-theta | 0.002394 | 0.0001188 | x=1,u=.95833 |

Thus the raw u-derivative differences exaggerate part of the polar-angle
variation near the axis, but a genuine unresolved radial/mixed derivative
difference remains near the horizon-axis corner. Do not dismiss it as a
coordinate artifact or label these numbers physical curvature discrepancies.

The r^2 control still has broader field drift: radial14->18 field difference
0.003318 at x=.003,u=0. Its uu difference reaches0.4933 at the outer axis,
while theta-theta reaches0.004749. This supports retaining r^4 as the more
stable diagnostic reference, not as a certified solver.

## Next

Hold radial degree18 fixed and test angular degrees22 and26 with r^4 weighting.
Retain a row-norm or r^2 control at the final degree, and check that the angular
training grid remains sufficiently oversampled. Sample residuals just outside
the horizon near the axis, without substituting singular metric endpoints.
Repeat localized field/derivative comparisons including polar-angle derivatives;
do not use a small field norm alone as acceptance. If the corner difference
persists, inspect regular-coordinate field equations there before adding more
global polynomial degrees.

## Reproduction

`env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_derivative_localization.py --verify`

All region/field/location results and hashes:
`data/derived/sgb-derivative-localization-v1/report.json`.
Replay compares with atol1e-10,rtol1e-8 for floats and exact metadata/hashes.
No new observations, physical solution qualification, or new physics.

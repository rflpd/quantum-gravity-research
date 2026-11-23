# Proposed Coverage Assembly Accuracy

## Batch and Scope

Previous batch made progress: retained replay variation was much smaller than
refinement differences, and worst derivative probes lay beyond training coverage.
This batch audits six proposed points, x=.9923,.9967,.9987 crossed with
u=.137,.947, before adding any equations to a fit. They overlap none of the
existing cached training/test/corner points (checked against operators.npz).

Scripts: `sgb_near_horizon_assembly_audit.py` and
`sgb_near_horizon_rounding_audit.py`. Reports:
`data/derived/sgb-near-horizon-assembly-audit-v1/report.json` and
`data/derived/sgb-near-horizon-assembly-audit-v2/report.json`.
Six process workers evaluate points independently.

All24 local-jet operator columns and the source are recomputed at80/100digits,
with complex steps1e-35/1e-45, at exactly the same binary64 a,r,u as double
assembly. Action comparisons freeze the binary64 jets of the saved radial26,
angular30 fit and contract in high precision. This isolates operator errors;
source comparisons also include scalar-evaluation arithmetic. It does not test
fit/basis accuracy, corrected horizon residuals or whole angular coverage.

## Results

Frame-scaled maximum component errors:

| x | u | Double assembly action error | HP operator rounded to double action error | Source error | Reference residual, frozen jets |
|---|---|---:|---:|---:|---:|
| .9923 | .137 | 5.185e-10 | 1.092e-12 | 1.462e-10 | 3.056e-9 |
| .9923 | .947 | 6.934e-11 | 8.106e-14 | 1.618e-12 | 1.529e-8 |
| .9967 | .137 | 1.825e-8 | 1.098e-11 | 2.977e-10 | 1.690e-8 |
| .9967 | .947 | 6.089e-10 | 6.422e-13 | 2.501e-12 | 8.251e-8 |
| .9987 | .137 | 1.620e-7 | 6.347e-11 | 1.397e-10 | 2.803e-8 |
| .9987 | .947 | 3.302e-9 | 2.326e-11 | 9.886e-11 | 1.595e-7 |

At two points the double-assembly action error is comparable to or larger than
the reference residual. Thus simply adding more double-assembled equations
near the horizon risks fitting arithmetic error. High-precision assembly then
rounding entries to double reduces the measured action error substantially,
including about2553x at x=.9987,u=.137. Contractions here remain high precision;
this does not guarantee the same accuracy for a subsequent double matrix/basis
product or fitted coefficients.

Reference operator/source agreement between precision/step variants is better
than8e-77 absolute on these cases. Background Ricci is below9.33e-94 at100digits;
the fixed scalar's PDE residual is below3.35e-15. Initial runs and numerical
replays of both audits passed. Historical failed fits remain unchanged.

## Next Controlled Experiment

At fixed radial26/angular30, preserve the original cache, numeric weights,
boundary constraints and all validation points. Compare baseline with appended
near-horizon rows assembled in double and with the same appended rows assembled
in high precision. This three-arm comparison separates new coverage from
assembly arithmetic. Audit expansion/contraction accuracy before fitting; do
not assume the small local-jet action error bounds the expanded design error.
The six spot checks are not approval of all angles: check representative extremes
if extending to a full angular grid. Retain negative outcomes and avoid selecting
only the best arm. No metric qualification, ringdown prediction or new physics.

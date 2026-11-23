# Frozen-Point Angular Validation

Evaluated all18 decimal-coordinate points frozen before angular fitting,
for fixed radial26 and angular26/30/34. Saved all24 native field/derivative
entries and eight fresh frame-scaled residual components per point, at
90 and110 digits. Every40-digit string agrees. Full validation replay
passes exact per-point and aggregate report equality.

## Field Differences Shrink

Absolute sup differences across the four fields and18points:

| Quantity | Angular26-to30 | Angular30-to34 | Ratio |
| --- | --- | --- | --- |
| Value | 1.466827703e-9 | 8.190753870e-10 | .55840 |
| r | 6.821220698e-8 | 4.184338826e-9 | .06134 |
| u | 1.169758041e-7 | 5.508162123e-9 | .04709 |
| rr | 1.568546464e-5 | 7.828928928e-7 | .04991 |
| ru | 2.082645059e-5 | 1.115319624e-6 | .05355 |
| uu | 3.514816387e-5 | 1.982333253e-6 | .05640 |

All six measures shrink, with derivative differences about16-21 times
smaller. This differs from the mixed radial field comparison and provides
finite-sample evidence of angular stabilization. It is not proof of
continuum convergence, invariant accuracy, or convergence to the correct
solution. Angular26 may be outside an asymptotic convergence regime;
two successive differences cannot establish a convergence rate.

## Equation Errors Remain Mixed

Maximum fresh residual over all18points and eight components:

| Angular degree | Scaled maximum |
| --- | --- |
| 26 | 6.723508617e-7 |
| 30 | 2.952134298e-7 |
| 34 | 4.275980298e-7 |

Angular34 is worse than30 at12/18points. Smaller changes between fitted
fields are therefore not yet accompanied by consistently better equation
satisfaction. These frame-scaled components are not invariant norms or
physical confidence intervals. No validation outcome was used to alter
the fits, weights or point selection. Now inspected, these points must
not be described as unseen validation for future tuned models.

## Artifacts

Script: `scripts/sgb_angular_validation.py`.
Directory: `data/derived/sgb-angular-validation-v1/` with18 point JSON files
and report.json, preserving both precision runs, residuals, native jets,
protocol/input/source hashes and the complete comparison.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_validation.py --verify
```

This completed successfully. No qualified metric, ringdown prediction or
new physics is supported.

## Next Diagnostic

Localize the worsening validation residuals by component and region.
Compare signed residual changes with native field/derivative changes,
using fresh linear-operator actions where needed, to distinguish shrinking
angular truncation changes from a remaining radial/formulation or input
sensitivity limit. Fixed radial26 remains an uncontrolled error source
for the angular sequence. Do not infer that a fourth angular resolution
alone will solve it, or tune weights to the newly inspected validation
points. Preserve all earlier radial and solve-correction negative results.

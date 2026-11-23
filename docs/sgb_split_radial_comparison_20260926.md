# Radial Actions And Field Comparison

## Fitted Actions

The actual degree22/30 solve vectors pass the unchanged1e-9 scaled-action
gate on all16 prescribed rows. Exact dyadic products are used as reference;
subsequent action arithmetic at100/120 digits agrees at40 serialized digits.
Both audit replays pass exact report equality.

| Degree | Product action error | Final solver action error | Recovery error |
| --- | --- | --- | --- |
| 22 | 8.585069941e-15 | 4.095191031e-11 | 1.118250156e-64 |
| 30 | 1.566950584e-14 | 6.122896691e-11 | 1.435664676e-64 |

Errors are maxima across prescribed rows, with the established physical
component scaling and target subtraction. References remain the stored
binary64 expanded operators, not freshly calculated continuum equations.
Recovery-delta strings are reported at120 digits; unlike other signed
stages they are not required to agree at40 digits between100/120, since
their magnitude is about1e-64. Recovery errors still pass the1e-9 gate.

Script: `scripts/sgb_radial_action_check.py`.
Reports: `data/derived/sgb-split-radial-fit-v1/degree-{22,30}/action-check.json`.

## Native Field Comparison

Evaluate the uncorrected four fields directly from their saved decimal
parameters at90 and110 digits. Every one of24 jet entries agrees at40
digits at all12points and all three resolutions. Full replay passes.

Points use the existing exterior-probe coordinates: x in
(.03,.003,.0003,.239,.769,.9993), u in(.9346353082573287,.997).
The compactification constant is the same saved binary64-derived p in
all runs. Compare r/u derivatives, not polynomial coefficients. Each
measure is the absolute maximum difference over the four fields and12points.

| Quantity | Delta22-to26 | Delta26-to30 | Ratio |
| --- | --- | --- | --- |
| Value | 1.766978738e-9 | 4.690272652e-9 | 2.6544 |
| r | 6.822083174e-9 | 4.748967638e-9 | 0.6961 |
| u | 7.998714575e-9 | 7.021959224e-9 | 0.8779 |
| rr | 1.407459429e-6 | 1.576159922e-6 | 1.1199 |
| ru | 1.427280467e-6 | 1.504994871e-6 | 1.0544 |
| uu | 1.616388330e-6 | 1.189428178e-6 | 0.7359 |

Only three of six measures decrease. This is not demonstrated resolution
convergence. It also does not prove the discretization could never converge:
there are only three radial resolutions, angular degree is fixed, and the
comparison is a finite set of coordinate-dependent absolute differences.
No invariant physical error tolerance is inferred from these numbers.

Script: `scripts/sgb_split_radial_fields.py`.
Report with all field/derivative strings and hashes:
`data/derived/sgb-split-radial-fields-v1/report.json`.

## Reproduction And Next Action

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_radial_action_check.py --n 22 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_radial_action_check.py --n 30 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_radial_fields.py --verify
```

All commands above completed successfully. Retain this mixed outcome;
do not pick the finest resolution as a qualified metric. Next perform the
planned fresh native exterior/horizon residual probes at90/110 digits and
locate which points/fields dominate the differences. Use those diagnostics
to decide whether additional coverage, angular resolution or solve accuracy
needs testing. No ringdown prediction or new physics is supported yet.

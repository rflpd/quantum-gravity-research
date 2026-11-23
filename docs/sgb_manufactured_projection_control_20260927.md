# Fixed projection-solve correction control

Applied exactly3residual-correction steps to the saved manufactured-target
projection, without changing the rounded map or target. Each correction solves
T delta = target - T z with gelsy,cutoff1e-11; residuals and updated z use
extended arithmetic. Every state and correction is retained. There is no
best-step selection and no source-fit replacement.

## Precision and replay

All3correction systems have rank1543. Recovered physical coefficients use exact
ratios of stored extended solution entries, with no binary64 round trip.
All4states pass100/120recovery at70digits. Native boundary jets at x=1 and the
3previously inspected angular coordinates agree90/110at40digits. State0exactly
reproduces the original projected parameter set. Full replay reproduces all
states, corrections, recovery records and boundary jets exactly.

## Observations

| Maximum error | Original projection | Step1 | Step3 |
| --- | --- | --- | --- |
| Coefficient | 1.2764161307e-14 | 1.4508245772e-15 | 1.4508077066e-15 |
| Boundary field value | 1.4695601737e-14 | 6.7580696665e-15 | 6.7584336280e-15 |
| Boundary r | 3.1055558243e-12 | 1.5933514685e-12 | 1.5943638282e-12 |
| Boundary u | 3.5387487608e-12 | 3.5888813451e-12 | 3.5884228350e-12 |
| Boundary rr | 5.3665692768e-10 | 2.7589651102e-10 | 2.7612042167e-10 |
| Boundary ru | 1.4757795710e-9 | 1.1837068366e-9 | 1.1839926998e-9 |
| Boundary uu | 1.0388413076e-9 | 9.9716034361e-10 | 9.9715531851e-10 |

All4states, including step2, are retained in the report. The manufactured target
and its derivatives through second order vanish at x=1, so these are actual
boundary-jet errors for this target. x=1 denotes the production boundary, not
the exact Kerr root. Component/derivative maxima can occur at different angles.

Coefficient error decreases about9fold, but angular and mixed-derivative
boundary errors change much less. Later steps vary slightly; this is not a
proof of an irreducible representation floor or of a single cause. The experiment
changes projection-solve accuracy only and does not test an exact constrained
map, independently exact nullspace, or horizon-penetrating equation residual.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_projection_control.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_projection_control.py --verify
```

Both exit0. Recovery uses32workers. Artifact directory:
`data/derived/sgb-manufactured-projection-control-v1/`, with original and replay
states/corrections, full report and replay comparison. Existing projection and
failed source-fit artifacts are unchanged.

## Next

Evaluate the fresh manufactured equation error for all4projection states on a
prespecified sequence approaching the horizon, keeping angles fixed. Compare
scaling with the measured boundary defects rather than inferring amplification
from coefficient norms alone. Retain all states and use a separate diagnostic
record; do not change the exact target or promote a corrected projection as a
source fit. Reserved24physical-validation points stay untouched.

No new physical result, qualified metric, or demonstrated continuum convergence.

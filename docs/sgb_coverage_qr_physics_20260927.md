# QR physical diagnostic: coverage regression persists

## Completed checks

Both retained QR solves recover1592physical parameters with100/120working-digit
agreement at70serialized digits. Each retains23480digit discrepancies. Parameter
sets from the two runs are identical. Full recovery replays match all records.

Both QR candidates, both SVD coverage candidates, and the old n26,L30 baseline
were evaluated at the18previously inspected coordinates. Native fields and
fresh frame-scaled equation residuals agree at40digits between90/110working
precisions. Baseline and SVD values match the prior diagnostic exactly; both
QR outputs match each other exactly. Full physical replay matches all records.

## Result

Maximum absolute equation residual over the18points and8components:

| Candidate | Maximum |
| --- | --- |
| Original baseline | 2.9521342976559927586e-7 |
| Coverage SVD original | 3.7708841149168338389e-6 |
| Coverage SVD replay | 3.7743558797307478701e-6 |
| Coverage QR run0 | 3.7542825309902187855e-6 |
| Coverage QR run1 | 3.7542825309902187855e-6 |

All four coverage candidates are worse than baseline at all18points. The QR
maximum remains approximately12.7times the baseline maximum. Maximum residual
component differences QR versus SVD are1.6601583926615053e-8 and2.0073348740529085e-8.
Maximum differences across native field/derivative entries are6.006096119691881e-8
and6.001875904285577e-8; these mixed derivative maxima are not invariant norms.

Changing factorization does not rescue the prescribed coverage-only experiment
on this inspected sample. This does not exclude every possible solver issue,
prove continuum convergence/failure, or falsify scalar-Gauss-Bonnet gravity.
No candidate is promoted. The failed SVD replay and all intermediate negative
results remain retained. Passing QR recovery/diagnostics is not full acceptance.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coverage_qr_physics.py --stage recovery
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coverage_qr_physics.py --stage recovery --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coverage_qr_physics.py --stage physics
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coverage_qr_physics.py --stage physics --verify
```

All four exit0. Recovery uses32workers; physics uses18workers for18points.
Artifacts in `data/derived/sgb-coverage-qr-physics-v1/`: both recovery records,
18point records and report with source hashes. Original decimal parameter
precision is preserved; no binary64 conversion of recovered parameters.

## Decision and next direction

Do not continue this coverage-only intervention as an assumed improvement or
retry until a favorable run appears. Retain it as an unsuccessful numerical
control on the inspected regression sample. The24reserved validation residuals
remain untouched and should not be used to choose a representation.

Before further fits, audit the existing exact/manufactured-solution benchmarks
for the constrained representation, especially near-horizon and axis behavior.
Identify an actual missing test before adding one. A known solution with a
constructed source can distinguish implementation/representation failures from
the difficulty of the target source, though it cannot validate the physical
theory. Require that any benchmark exercise the production map, fitting and
fresh-residual paths, not just self-consistency of a shared algebraic routine.
Then choose a bounded representation change only from the resulting evidence.

No new physics, qualified black-hole metric, or demonstrated continuum
convergence. The overall research goal remains active.

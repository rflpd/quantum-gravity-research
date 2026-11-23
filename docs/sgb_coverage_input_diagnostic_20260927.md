# Coverage input-stage diagnostic

## Scope

Applied the established input-stage decomposition to both retained unqualified
coverage fits at19training points:13previously selected points plus the6frozen
coverage pilot extremes. Each point/fit is evaluated at140/160digits, with
complex steps1e-70/1e-80. Stage values are retained at40digits. This diagnostic
does not waive the failed solve replay or qualify either fitted field.

The starting residual is the cached expanded equations applied to the serialized
physical parameters. It is NOT the normalized solver residual. The decomposition
then changes basis evaluation, local operator, target rounding, source and
coordinate consistency, one signed step at a time. All8components are retained.

## Results

All38point/fit records agree at40digits across both precisions. Maximum unscaled
closure error is1.1113793747425387e-162, below the unchanged1e-65gate.
The full38record replay matches exactly, including inputs and report.

Maximum absolute frame-scaled stage values:

| Stage | Original solve | Replay solve |
| --- | --- | --- |
| Stored expanded residual | 1.1918055901240717e-5 | 1.1918817635391040e-5 |
| Basis/expansion correction | 3.7823399526544365e-8 | 3.7823399526543820e-8 |
| Operator correction | 8.28558002159601e-12 | 8.28558002159561e-12 |
| Target rounding correction | 6.06455316772956e-15 | same |
| Source correction | 9.16979409025068e-13 | same |
| Coordinate correction | 1.47567426532741e-8 | 1.47567426532760e-8 |
| Fresh consistent residual | 1.1924553852445865e-5 | 1.1925315586596102e-5 |

Maxima can occur in different rows and must not be added as signed contributions.
Per-row signed values and closure are in the point records. Both fresh maxima
occur at global training index2204,x=.9999,u=.9895336285751103,component4.

For these fixed fitted fields and this sample, the largest residual is already
present in the expanded equations. The evaluated input corrections are too
small to explain it away. This does NOT bound sensitivity of a refit, certify
all training coordinates, or isolate finite-basis versus solver/objective errors.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coverage_input_diagnostic.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coverage_input_diagnostic.py --verify
```

Both commands exit0, using32workers. Artifacts are in
`data/derived/sgb-coverage-input-diagnostic-v1/`: captured `inputs.npz`,
38point/fit records, and `report.json` with source hashes and all stage arrays.
Uses the existing `sgb_input_stage_high_precision.audit` implementation with
explicit coverage-cache concatenation and retained parameter sets. The build
refuses an existing output directory; verification does not overwrite results.

## Next

Connect the normalized solver residual to the expanded-equation residual for
both retained runs with exact fitted-action diagnostics. Keep that exercise
separate from fit acceptance. Then assess approximation/objective limitations
versus numerical solve sensitivity before another fit. No additional resolution
or weight change is justified solely by a smaller training residual.

The24reserved physical-validation coordinates remain untouched. Exact solve
replay is still failed. No qualified metric, convergence demonstration, or new
physics. The heavy-field route remains closed; this is a diagnostic of the
current scalar-Gauss-Bonnet numerical route, not a theory-of-everything result.

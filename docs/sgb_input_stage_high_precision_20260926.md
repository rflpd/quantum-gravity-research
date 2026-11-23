# Verified Fixed-Field Input Decomposition

The corrected13-point decomposition passes at140/160 working digits with
complex steps1e-70/1e-80. All seven stages and eight components agree at40
serialized digits, and all telescoping closures satisfy the original1e-65
requirement. Full reconstruction replay passes exactly, including saved
per-point reports. The five already-stable stages agree exactly with the
110-digit control. The earlier160 failures remain recorded, not overwritten.

Starting expanded operators and actual rounded targets match the fitted
capture exactly. Parameters are the unchanged unrefined degree26 split fit.

## Quantified Direct Effects

| Stage | Maximum absolute scaled value |
| --- | --- |
| Stored expanded residual | 4.868007909e-8 |
| Basis/expansion correction | 2.887745070e-10 |
| Local operator correction | 8.285579896e-12 |
| Added source rounding correction | 6.064553168e-15 |
| Cached versus fresh source correction | 9.169794090e-13 |
| Rounded-radius coordinate correction | 7.239864581e-11 |
| Fresh consistent residual | 4.870465885e-8 |

The largest residual occurs at captured index1986,
x=.9987,u=.9963, both before and after fresh evaluation. Its component
maximum changes from4.868007909e-8 to4.870465885e-8. At the other12points,
the fresh maxima also remain close to the stored maxima; all signed
components and stages are retained in the report.

Direct evaluation corrections at these fixed parameters do not remove the
sampled residuals. This narrows the diagnosis but is not a bound on the
effect of corrected inputs on a sensitive refit. Maxima from different
points/components cannot be added as an error budget. The audit covers13
training points, not the whole domain, and uses coordinate-dependent
component weights rather than invariant physical norms.

## Artifacts

Script: `scripts/sgb_input_stage_high_precision.py`.
Directory: `data/derived/sgb-input-stage-high-precision-v3/` with report.json
and13 per-point JSON files. Both precision runs, source/input hashes,
closure errors and failure lists are retained.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_input_stage_high_precision.py --verify
```

This completed successfully. No new fit or physical discovery resulted.

## Next Investigation

Move from further summation/evaluation tweaks to the approximation and
fitting formulation. First examine componentwise residual distribution
and radial/angular coefficient tails, then choose a controlled test of
angular resolution, coverage or weighting using held-out diagnostics.
Do not change several factors at once or select weights to improve these
already inspected probes. Input sensitivity under refitting remains an
open alternative, not excluded by this fixed-field audit. Keep the
nonconverged radial sequence and mixed solve-correction control intact.

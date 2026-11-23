# Native corrected-basis pilot

Composed the stable boundary operator with6fixed saved rounded-map columns:
0,771,1539,1540,1541,1542. These include the earlier map-audit end directions;
none was selected using this pilot's outcomes. Used angles.173,.683,.9983 and
r/rH=1.0000001,2,10 for54column/angle/radius combinations.

For each native column, compute profiles at the exact Kerr root, evaluate the
corrected field without coefficient re-expansion, and check nullness and
reference kappa/omega at the horizon. At each exterior point evaluate fresh
operator actions on raw field, correction and combined field independently.
No scalar/source is supplied or fitted in this test.

## Results

- All corrected/native jet and equation-action arrays agree at40digits between
  100/120working precisions.
- Maximum horizon-relation error:2.28597478256455e-100.
- Maximum full-minus-raw-minus-correction action error:1.3727590499030404e-84.
- Both fixed1e-60gates pass for all tested cases.
- Full18column/angle-record reconstruction matches every saved record/report.

All raw jets, corrected jets, corrected actions and correction actions remain
available. These are finite selected directions and points, not all-column
certification, a matrix-rank check, a global fit or a physical accuracy bound.
No prior failed fit is promoted. Stable radial evaluation does not alone prove
stable global assembly, normalization or solution recovery.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_boundary_basis_pilot.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_boundary_basis_pilot.py --verify
```

Both exit0,18workers for18independent column/angle tasks. Script:
`scripts/sgb_native_boundary_basis_pilot.py`. Artifact directory:
`data/derived/sgb-native-boundary-basis-pilot-v1/`, case records and report with
map/contract/source hashes. Existing design, map and fit outputs are untouched.

## Next

Prepare a separately versioned corrected-basis benchmark design, not an edit
to the existing matrix. Reuse boundary profiles across radial coordinates at
each angle and check any accelerated evaluator against this native pilot
before scaling to all columns. Preserve artificial source, training coordinates,
component weights and cutoff; explicitly record changes to basis evaluation
and column normalization. Audit rank and fitted actions before interpreting
known-field recovery. Keep projection error distinct from fit error and retain
all runs.24reserved physical-validation points remain untouched.

No new physics, qualified black-hole metric or continuum-convergence result.

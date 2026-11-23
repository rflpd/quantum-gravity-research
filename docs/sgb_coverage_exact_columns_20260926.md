# Full-Grid Exact Column Certificates

Computed rational directional Ricci derivatives for local jet columns
12/13/14 at every one of the324 frozen multiscale training coordinates.
Each point has24 selected component entries:18 exact zeros and six
nonzero rational coefficients. Totals:7776 entries,5832 zeros,1944 nonzeros.

All98 original pilot mismatches are reproduced as zeros; all36 saved
nonzero pilot controls match exactly as rational values. Full reconstruction
of all324 points passes exact per-point report and aggregate hash equality.
The jobs used32 worker processes; no measured utilization claim is made.

## Certificate Scope

Coordinates use the existing binary64-rounded a/r/u convention, then exact
rational substitution into symbolic background/perturbation jets. The
new tangent routine uses exact rational arithmetic. Certificates contain
numerator/denominator strings and the exact rational coordinates.

The result is pointwise, not a universal symbolic identity. It certifies
only these three local columns and eight selected tensor components, not
the remaining21columns, source vectors or entire field equations. The
nonzero controls independently compare complex-step versus tangent
implementations at six pilot points, not all324points.

## Artifacts

Script: `scripts/sgb_coverage_exact_columns.py`.
Directory: `data/derived/sgb-coverage-exact-columns-v1/` with324 per-point
JSON files and report.json. Source/input and per-point file hashes retained.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coverage_exact_columns.py --verify
```

This completed successfully and reconstructs all certificates, not merely
their hashes. Original pilot failures remain unchanged.

## Next

Build a separate full324point local-operator/source cache at100/120digits.
Keep both raw complex-step outputs. Apply exact zero replacement only
where the coordinate-matched certificate says numerator zero; no magnitude
threshold or extrapolated mask. Compare nonzero certified coefficients
against their rational values at the intended serialized precision, and
require remaining entries/source vectors to pass their precision checks.
Save failures before gate evaluation. Only then expand the cache into
the fixedn26,L30 basis and fit the coverage control. No new cache or fit
was built here; no qualified metric or new physics.

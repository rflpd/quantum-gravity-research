# All-Column Sampled Horizon Audit

## Scope

The preceding contracted-profile batch made substantive implementation
progress. This batch extends the six-column pilot to every one of the 1543
columns in the saved rounded coordinate map, at the same fixed angular
coordinates .173, .683 and .9983. It checks 4629 column/angle combinations
at both 100 and 120 decimal digits, using 32 worker processes.

No physical source, historical fit or reserved validation point is changed.
The true Kerr horizon and production compactification radius are kept
distinct, as in the previous pilot. There is no coefficient re-expansion.

## Fixed Tests

The new script `scripts/sgb_all_column_boundary_check.py` sets these gates
before running:

- Original full-field evaluator versus radial-contracted evaluator for
  the three raw horizon quantities: scaled absolute error below 1e-70.
- Corrected horizon nullness, surface gravity and angular velocity versus
  the original full-field evaluator's reference values: absolute error
  below 1e-60.
- All 24 correction jets and 24 corrected field jets at every tested angle,
  comparing 100 and 120 digits: scaled absolute error below 1e-70.

Scaled absolute error here means abs(v-w)/(1+abs(reference)), not a claim
of relative accuracy for quantities close to zero. Horizon reference
values are evaluated independently of the contracted cache through the
original field evaluator at u=0.

## Results

Build exited 0; every column passed. Report:
`data/derived/sgb-all-column-boundary-check-v1/report.json`.

| Maximum error | Value |
| --- | --- |
| Raw quantity cross-check | 2.615368495166596e-96 |
| Corrected boundary conditions | 2.8227102316367935e-95 |
| 100/120 precision comparison | 6.697918149163052e-93 |

The report retains per-column diagnostics, gates and dependency hashes.
Full replay also exited 0 and reproduced the entire saved report exactly.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_all_column_boundary_check.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_all_column_boundary_check.py --verify
```

## Interpretation And Next Step

The boundary correction now has sampled tests over all basis directions,
not only the six selected columns. This does not establish correctness
at all angles, global equation accuracy, matrix rank, fit quality,
continuum convergence or a physically qualified black-hole metric.
Same-code replay and alternate evaluation are not independent physical
validation. No discovery is claimed.

The next full-design implementation should precontract angular coefficients
for each column and fixed angle, then reuse them over radii. Validate that
field evaluator against the existing pilot before assembling the 2313-point
corrected benchmark matrix. Keep the direct manufactured source, weights,
coordinate policy and cutoff unchanged; recompute column norms because the
basis functions have changed. Check matrix actions and rank before fitting.
The 24 reserved physical validation points must remain untouched.

Disk check during this batch: filesystem 854G total, 704G used, 108G
available (87% used). No files deleted.

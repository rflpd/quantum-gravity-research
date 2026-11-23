# Multiscale basis expansion

Completed the fixed n26,L30 expansion of all 324 additional coordinates.
The established `sgb_angular_expansion.expand` routine multiplies the cached
75-digit local operators by the binary64 basis at 100-digit working precision,
then rounds the expanded rows to binary64. This deliberately preserves the
existing expansion policy; it is not an arbitrary-precision basis evaluation.

New script: `scripts/sgb_multiscale_expansion.py`.
Output: `data/derived/sgb-multiscale-expansion-v1/added.npz` and `report.json`.
Expanded array shape: (324,8,1592). Coordinates and targets are also stored.
Array SHA256: `e2968cbd6ae07ae581a6c8df350d9388e59a44156ecfdbe2f55d400be5fab827`.

Before expansion, the script checks the source manifest, all 324 point hashes,
and exact equality between cache arrays and both corrected precision pairs
in every retained point record. Output creation refuses an existing directory.

Both commands completed with exit status zero, using 32 worker processes:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_multiscale_expansion.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_multiscale_expansion.py --verify
```

Verification recomputed all expansions and compared all arrays and report
content exactly, without overwriting the artifacts. This is reproducibility
of the same implementation, not independent physical validation.

## Next experiment

Assemble the old 1,989 plus new 324 coordinates with the unchanged rounded
map in `sgb-refined-coordinate-map-v1/transform.npz`, fixed component weights,
and verified split-product kernel. Retain the old expanded equations and
right-hand sides exactly. Column normalization must be computed over the
enlarged matrix, so normalized old rows need not be bitwise identical to the
old design; their underlying weighted equations must remain unchanged.

Use the existing fixed cutoff and parameter-recovery checks. Include accuracy
checks on new extreme coordinates before accepting a fit. Then assess the
24 reserved validation coordinates. Their residuals have not been inspected
in this batch. Adding training points changes the least-squares objective.

No new design, fit, convergence result, ringdown calculation, or new physics
has been established by this expansion step.

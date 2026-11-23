# Coverage design and exact-row audit

## Completed

Built the fixed n26,L30 system for 2,313 training coordinates: the original
1,989 plus the 324 frozen coverage points. Matrix shape is (18504,1543).
The rounded map, component weights and compensated split-product kernel are
unchanged. Column norms are recomputed over the enlarged matrix.

Reconstructing the original block with its original normalization exactly
reproduces the saved old design, column norms and right-hand side. The old
selected unnormalized products also match exactly. This tests preservation
of the original equations rather than requiring unchanged column-normalized
rows after adding coordinates.

The full enlarged-design replay recomputed all blocks and matched every saved
array and report exactly. Design SHA256:
`ec84e66a6c8f9748bdfdf48141df703bbe751c075c8e48bfa305dbbd00481c7e`.

## Arithmetic audit

Checked the established 16 old rows plus all eight components at each of
the six frozen new pilot coordinates: 64 rows total. Each full row's product
was computed using exact dyadic integer arithmetic; three columns per row
were also checked using 80/100-digit floating arithmetic. Results:

- Maximum relative product-entry error: 5.4005095886112967e-20.
- Maximum relative normalized-entry error: 1.2065457141611047e-17.
- Maximum unit solver-vector action bound: 1.3706003522427069e-16.
- Both fixed entry-error gates of 1e-12 pass for every audited row.
- Full audit replay matches exactly.

Normalization checks use saved column scales, not independently exact norms.
This is not full-matrix exact certification, nor a fitted physical-action test.
Replays use the same code; they do not constitute independent physical review.

## Reproduction and artifacts

All four commands completed with exit status zero, using 32 worker processes:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_multiscale_design.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_multiscale_design.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_multiscale_exact_check.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_multiscale_exact_check.py --verify
```

Artifacts are in `data/derived/sgb-multiscale-design-v1/`: `design.npz`,
`report.json`, and `exact-check.json`. Reports preserve source hashes and
per-row errors. Build refuses to overwrite the directory; audit refuses to
overwrite its report; verify modes leave artifacts unchanged.

## Next

Fit this matrix at the unchanged cutoff 1e-11, retaining the solver output
before recovery. Require 100/120-digit parameter recovery agreement and retain
80-digit discrepancies. Replay the fit, then check actual fitted actions and
fresh physical residuals, including the 24 reserved validation coordinates.
The validation residuals remain uninspected. Adding rows changes the effective
least-squares objective despite fixed component weights.

No new fit, qualified metric, convergence result, ringdown prediction, or
new physics has been established in this batch.

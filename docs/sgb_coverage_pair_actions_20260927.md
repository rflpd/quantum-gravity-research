# Retained-pair exact-action diagnostic

## Result

Both unqualified coverage solves were checked on the same64rows:16original
audit rows and48rows covering all8components at6new extremes. All128actions
pass the unchanged1e-9physical-scaled arithmetic gate. Exact dyadic products
are evaluated against the fitted vectors at100/120digits. Reference, emitted,
product-delta and final-delta strings agree at40digits. Recovery deltas are
reported at120digits, not separately claimed to agree at40digits.

| Maximum absolute quantity | Original | Replay |
| --- | --- | --- |
| Exact-product residual | 1.1918055901240717e-5 | 1.191881763539104e-5 |
| Normalized-system residual, rescaled | 1.1918061098003332e-5 | 1.1918822832153653e-5 |
| Product accumulation discrepancy | 2.7436575339516225e-14 | 2.7436575339516244e-14 |
| Normalized-system versus exact-product discrepancy | 6.800137016845703e-11 | 6.800137016845734e-11 |
| Parameter recovery discrepancy | 1.3640345451018732e-62 | 2.327754553585425e-62 |

These are maxima over different possible rows, not additive signed entries.
Per-row signed values are retained. The normalized-system action is evaluated
with MP summation of binary64 inputs, not copied from binary64 BLAS residuals.

Linking exact reference plus recovery discrepancy to the previous input-stage
stored residual closes within2.327754553585425e-62. A1e-40linkage tolerance
was set before execution to cover40digit residual serialization.

Full128action replay exactly matches all point records and report. The numerical
normalization/product/recovery chain does not account for the large sampled
residual. This is not a bound on untested rows, a proof that the least-squares
solve is optimal, or proof of sufficient basis resolution.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coverage_pair_actions.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coverage_pair_actions.py --verify
```

Both exit0,32workers. Output directory:
`data/derived/sgb-coverage-pair-actions-v1/`,128row records and `report.json`.
The existing exact-action checker is reused with separately loaded retained
solution/parameter pairs. Input hashes and consistency checks connect the
saved equations, scales, solutions, parameters and previous stage captures.

The original acceptance script and failed-replay prerequisite are unchanged.
Passing this separate diagnostic does NOT qualify either fit. No retry selected.
The24reserved validation residuals remain unseen. Same-code replay is not
independent physical verification.

## Next discriminating control

Use an independent factorization of the identical frozen matrix, with a fixed
comparison policy and all outputs retained. Compare rank, MP/extended residuals,
least-squares stationarity and parameter/physical sensitivity. Do not change
weights, basis or coverage in the same control, and do not promote whichever
run looks best. Determine whether solver error materially changes the residual
before attributing the regression to approximation or objective limitations.
Any revised acceptance policy must be explicit and prospective; the original
exact replay failure remains part of the record.

No qualified metric, demonstrated continuum convergence, or new physics.

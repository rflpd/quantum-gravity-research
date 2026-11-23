# Radial Split-Design Fits

Both degree22 and30 designs were solved using the frozen degree26 policy:
binary64 least squares with rcond1e-11, then parameter recovery with exact
stored extended column scales at100 and120 working digits. All recovered
parameters agree at70 serialized digits. Separate80-digit comparisons are
retained, not used to select a result. No acceptance threshold was changed.

| Degree | Rank/free | Condition | Max normalized training residual | 80-digit disagreements |
| --- | --- | --- | --- | --- |
| 22 | 1291/1291 | 1.521731837e7 | 2.961917829e-13 | 286 |
| 26 reference | 1543/1543 | 2.489763744e7 | 3.031618669e-13 | 413 |
| 30 | 1795/1795 | 9.284682747e7 | 2.802657195e-13 | 497 |

Degree22 recovered1340 parameters; degree30 recovered1844. Recovery at
high precision does not turn the original binary64 solve into a
high-precision solve. Normalized training residuals are weighted algebraic
errors, not invariant physical residuals or resolution convergence.

## Replay

Full solve-and-recovery replays passed for both new degrees. Checks include
exact equality of solution vectors, saved column scales and singular
values, exact recovered parameter strings, and the usual report comparison.
Both original and replay solves and recovery disagreements are retained.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_radial_fit.py --n 22
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_radial_fit.py --n 30
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_radial_fit.py --n 22 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_radial_fit.py --n 30 --verify
```

These commands have already completed. Outputs are exclusive; do not
overwrite or repeat into existing paths. Artifacts live in
`data/derived/sgb-split-radial-fit-v1/degree-{22,30}/`: report.json,
solve.npz, recovery.json, replay-solve.npz, replay-recovery.json and replay.json.
Reports retain source/input hashes; parameters remain decimal strings.

## Interpretation And Next Tests

The degree30 condition number is substantially larger. Its slightly smaller
training maximum does not demonstrate a more accurate field. Both new
fits remain unqualified pending:

1. Scaled physical-action audit on the prescribed rows, retaining1e-9 gate.
2. Fresh native exterior and corrected-horizon probes at90/110 digits.
3. Field and derivative comparisons across22/26/30, with fixed coordinates
   and conventions, to test convergence rather than compare coefficients.

Previous nonconvergence remains unresolved. No ringdown prediction or new
physics was established in this batch.

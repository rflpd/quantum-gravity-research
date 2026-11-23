# Fixed-Radial Angular Fits

Both new angular designs solved at the fixed binary64 cutoff1e-11, with
full rank. Solve vectors were retained before parameter recovery.
All1390/1794 recovered parameters agree at70 saved digits between100/120
working digits. Separate80-digit disagreements remain recorded.

| Angular degree | Rank/free | Condition | Max normalized training residual | 80-digit disagreements |
| --- | --- | --- | --- | --- |
| 26 | 1347/1347 | 2.891392820e7 | 1.030486297e-12 | 238 |
| 30 reference | 1543/1543 | 2.489763744e7 | 3.031618669e-13 | 413 |
| 34 | 1739/1739 | 1.997440169e7 | 4.429312027e-13 | 532 |

Both complete fit/recovery replays pass. Checks include exact equality of
solve vectors, column scales, singular values and parameter strings, plus
the established report comparison. Original and replay solves and recovery
diagnostics are retained. Recovery does not turn the solve into arbitrary
precision, and neither small training residuals nor full rank qualifies
a physical solution.

## Artifacts

Script: `scripts/sgb_angular_fit.py`.
Outputs: `data/derived/sgb-angular-fit-v1/angular-{26,34}/`, containing
report.json, solve.npz, recovery.json, replay-solve.npz,
replay-recovery.json and replay.json. Reports retain input/source/protocol
hashes; parameters are authoritative70-digit decimal strings.

Commands already completed:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_fit.py --lmax 26
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_fit.py --lmax 34
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_fit.py --lmax 26 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_fit.py --lmax 34 --verify
```

Outputs are exclusive; do not rerun into the existing replay paths or
overwrite them. No failed result was replaced or best retry selected.

## Next

Check actual fitted-vector actions against exact prescribed-row products
with the unchanged1e-9 physical scaled-action gate. Then evaluate native
angular-aware exterior/horizon regression probes and the18 frozen
validation points at90/110 digits. Compare field/derivative differences
across angular26/30/34 using one coordinate convention. No angular
physical probes, convergence claim, qualified metric or new physics in
this batch. Earlier radial nonconvergence remains unresolved.

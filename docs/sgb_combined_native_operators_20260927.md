# Combined Native Operator Input

The previous full original-grid rebuild was substantive progress. This batch
joins all2313 high-precision local operators for native raw/corrected matrix
assembly without altering the source or the old designs.

## Construction And Checks

`scripts/sgb_combined_native_operators.py` joins1728 original-grid operators,
261 added-layer operators and324 multiscale operators. Source reports and
their dependency/point hashes are checked. The324point array is additionally
compared entry-for-entry with its hashed corrected100-digit point records,
including the pointwise certified zero entries. Other caches retain their
unmasked near-zero tails. There is no new zero masking.

All2313 coordinates are unique and exactly match both the previous design
and direct manufactured-source cache. The original decimal and exact rational
source arrays and component norms are copied unchanged. The grid contains
39unique angles and60unique stored radial coordinates.

At the19 previously selected design points, the six fixed pilot columns are
evaluated natively with the checked field and boundary caches. Cached operator
actions are compared against fresh full-geometry complex-step actions at
100/120 decimal digits. Both precision runs agree at all40 recorded digits,
and the maximum scaled closure error is1.2106457261756297e-71, below the
predeclared1e-60gate. There are114 point/column cases, not full matrix coverage.

Build and full replay exited0. The replay reproduces all case records,
merged arrays and the complete report exactly.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_combined_native_operators.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_combined_native_operators.py --verify
```

Artifact: `data/derived/sgb-combined-native-operators-v1/operators.npz`.
SHA256: `d26e95c34a442f42ac7e5e2156358dccbc421f21ff6cc70dfabc60ea514f7f0b`.
The report retains cases, input hashes, scope and array checksum.

## Next Experiment

Build paired raw and boundary-corrected native designs using this same
high-precision operator cache. This control is necessary because comparing
only the old float-expanded design with a new high-precision corrected design
would mix the effects of operator precision, evaluation and horizon correction.
The paired design protocol is in `sgb_native_paired_design_protocol.md`.

The source remains independently constructed, not A times chosen coefficients.
The small mismatch between the target's rounded-radius horizon and the true
Kerr horizon must remain explicit; no silent target correction is allowed.
No full matrix/rank/fit, continuum convergence, physical metric or discovery
has been established. The24reserved physical validation points are untouched.

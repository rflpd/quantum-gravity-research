# Native Basis-Resolution Controls

## Purpose And Frozen Protocol

The previous fresh-probe batch was substantive numerical progress. Its known
target errors improved off-grid and remained controlled over a sampled horizon
approach, but only at one basis resolution. This batch establishes coordinate
maps for a lower/higher resolution comparison before any new solve outcomes
are inspected.

`docs/sgb_native_resolution_protocol.json` freezes low(22,26), baseline(26,30)
and high(30,34). Keep the same2313training coordinates, high-precision operator
cache, independent source, component weights, fixed1e-11QR cutoff, both arms,
repeat runs and existing18+30manufactured diagnostic definitions. Do not use
the24reserved physical-validation probes or choose a best resolution after
seeing outcomes. Both radial and angular degrees change together; the grid
stays fixed. This is not a full continuum-convergence protocol.

## Map Construction

`scripts/sgb_native_resolution_maps.py` reuses the original constraint/coefficient
map, binary64 nullspace/QR, three extended residual refinements and full audit
functions. It changes the specified basis degrees and uses32worker processes.
Rounded and extended variants are both retained. Gate1e-8is unchanged for all
map/Gram/constraint/span entrywise audit maxima. Longdouble has64significand bits.

| Level | n | Lmax | Parameter coordinates | Free columns |
| --- | --- | --- | --- | --- |
| Low | 22 | 26 | 1170 | 1127 |
| Existing baseline | 26 | 30 | 1592 | 1543 |
| High | 30 | 34 | 2078 | 2023 |

Both new builds exited0 and passed all four checks for all columns of both
precision variants. Rounded-map maxima:

| Check | Low | High |
| --- | --- | --- |
| Map error | 4.610948428629413e-11 | 2.068712492975244e-10 |
| Gram error | 5.508838003042193e-11 | 3.230987763302142e-10 |
| Constraint error | 7.644001574664834e-11 | 3.335482737516879e-10 |
| Span error | 1.879527644632617e-10 | 1.453372533433139e-9 |

The high-resolution map errors are larger but remain within the fixed gate.
These are map-construction diagnostics, not errors of a fitted physical metric.
Passing them does not predict which resolution will recover the target better.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_resolution_maps.py --level low
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_resolution_maps.py --level low --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_resolution_maps.py --level high
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_resolution_maps.py --level high --verify
```

Each verification reconstructs every column, not only the six-column sample
used by the older baseline map verifier, and reruns all whole-map gates.
Low and high replays both exited0: both complete arrays and their reports match
exactly at each level. All1127low and2023high columns were reconstructed.
Replay evidence is retained in a separate JSON file even if comparison fails.

Artifacts: `data/derived/sgb-native-resolution-maps-v1/{low,high}/`, each with
`transform.npz`, `report.json` and (after verification) `replay.json`.

## Remaining Work

Use the rounded variants under the existing native-evaluation convention.
Validate native field/boundary actions at each new resolution, then assemble
paired raw/corrected matrices, replay them, and run the fixed repeated QR and
recovery/diagnostic steps. The independently constructed analytic target/source
must remain unchanged rather than being regenerated from either matrix.

No new-resolution equation matrix or solve has been completed in this batch.
No convergence, independent physical validation, qualified physical metric,
ringdown prediction or new physics is established. Additional manufactured
target boundary/charge content remains a separate required control.

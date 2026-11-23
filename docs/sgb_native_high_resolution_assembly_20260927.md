# Higher-resolution paired assembly

## Scope

Continue the frozen resolution study at n=30, L=34. This is the same
manufactured source and 2313 training points used at low and baseline
resolution. No gates, weights, source, or probe definitions change.

The previous goal batch completed the lower-resolution 30-point checks and
full replay, plus a full baseline regression control for the new evaluator.
This is progress, not a reason to select the lower-resolution result as best.
The current batch builds the missing higher-resolution matrices and audits
their storage/structure and selected actions. A subsequent full numerical
replay is still required before QR fits and field diagnostics.

## Execution

Assembly session 31280 was started after checking that no research Python job
was live and that approximately 106 GB was available. Command:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_resolution_design.py --level high --resume
```

The runner verified six existing pilot checkpoints and computes the remaining
2017 paired columns with 32 worker processes. Final matrices must each have
shape 18504 x 2023. Manifest, map, protocol, and input hashes were inspected;
the original assembly script and frozen protocol remain unchanged.

Status: complete, observed exit 0 from session 31280. All 2017 missing pairs
were computed, preserving the six earlier pilot checkpoints. All 2023 column
pairs and both full 18504 x 2023 matrices are saved. Final array SHA256:
`00e92757299c7bf519c5b922ef0b654692d68287596e51f24af2c022cadedc13`.
This was a build, not a full numerical replay. No high full-replay receipt
has been written or claimed.

## Checks After Assembly

Use the same environment prefix for each command:

```sh
python3 scripts/sgb_native_resolution_structure_check.py --level high
python3 scripts/sgb_native_resolution_structure_check.py --level high --verify
python3 scripts/sgb_native_resolution_action_check.py --level high
python3 scripts/sgb_native_resolution_action_check.py --level high --verify
```

The structural check covers all saved column/input hashes, finite matrix
entries, positive column norms, unit-column squared-norm error below 1e-12,
and exact equality of the unchanged source RHS. The action check covers the
six frozen columns at 19 selected points in both arms, fresh 100/120-digit
geometry evaluation, 40-digit action agreement, closure below 1e-60, and
longdouble storage error below 1e-17. It is not an all-column action audit.

All four commands completed with observed exit 0. Structural check/replay
sessions: 63521 and 21929. Source RHS is exactly unchanged, as are points,
component norms, and selected indices. Every column/input hash matches.
Both matrices are finite, with strictly positive column norms:

| Check | Raw | Corrected |
| --- | ---: | ---: |
| Minimum column norm | 2.8046870594062696 | 2.8046870594535167 |
| Maximum column norm | 343.2703879117017 | 343.27038793458485 |
| Maximum squared-unit-norm error | 2.699663409488906e-17 | 3.415236843329339e-17 |

Fresh action check/replay sessions: 17522 and 95272. All selected cases pass,
including 100/120-digit agreement at 40 saved digits. Maximum operator closure
error is 7.901867637098745e-72 (gate 1e-60); maximum relative stored-value error
is 5.2679764193310967e-20 (gate 1e-17). These measure operator/storage agreement,
not the error of a fitted physical field. Both complete reports replay exactly.

Artifacts:

- `data/derived/sgb-native-resolution-design-v1/high/{manifest.json,report.json,design.npz}`
- `data/derived/sgb-native-resolution-structure-check-v1/high/report.json`
- `data/derived/sgb-native-resolution-action-check-v1/high/report.json`

Do not confuse these checks with full numerical assembly replay. The latter
requires `sgb_native_resolution_design.py --level high --verify` and observed
terminal success before writing a replay receipt or running the fit stage.

## Separate Backend Pilot

An [isolated native-arithmetic compatibility pilot](sgb_native_backend_pilot_20260927.md)
was completed while this build ran. Production stayed on its original Python
backend. Six high columns matched exactly under both backends, and native
geometry/reference controls passed. These are not substitutes for full high
replay. Any future replay receipt must identify the actual interpreter/backend;
single contended timing measurements do not establish a general speedup.

## Interpretation and Next Steps

Next perform full high numerical replay, then all four fixed-cutoff QR fits,
recovery, and the unchanged 18+30 diagnostics with their replays. Retain all
three resolutions and all outcomes; no new high-resolution fit exists yet.

The existing reference-control test embeds the target's polynomial coefficient
layout at both low/high degrees without dropping any nonzero coefficients.
This is not proof of exact representability in the constrained/corrected map.
It does mean this resolution study chiefly probes numerical stability for an
already low-degree target, not general spectral convergence. Future broader
target content should include a smooth non-polynomial field as well as the
previously identified boundary/charge controls; do not keep increasing degree
on this one polynomial target and call that physical validation.

No rank, fitted-error, convergence, physical-source qualification, observational
prediction, or new-physics claim follows from assembly. Reserved physical
validation points remain untouched.

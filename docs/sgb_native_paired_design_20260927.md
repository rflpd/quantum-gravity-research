# Native Paired Matrix Assembly

## Status And Scope

The prior combined-cache batch was substantive progress. This batch implements
the frozen paired-design protocol in `sgb_native_paired_design_protocol.md`.
Both arms use identical high-precision operators, points, map and source.
Only one arm applies the stable native horizon correction. This avoids
confounding operator precision with the effect of horizon correction.

Full assembly completed with exit0. Both18504x1543matrices are saved. Full
assembly replay subsequently exited0 with all column pairs, final arrays and
report matching. Rank and fit outcomes are tracked in
`sgb_native_paired_benchmark_20260927.md`.

## Implementation

`scripts/sgb_native_paired_design.py` computes each column at100decimal digits.
Angular field contractions and boundary profiles are reused over radii.
It contracts raw fields with the local operators; corrected actions add the
operator action on the correction (only12field jets can be nonzero). This
linearity shortcut is checked against fresh actions on the combined field.

Each raw/corrected action is converted through a50digit decimal string to
longdouble, without an intermediate binary64 conversion. The manifest records
the actual longdouble significand width. Both unnormalized products are saved
per column; later component weighting, separate column norms and binary64
normalized solve matrices follow the frozen protocol. The same independently
computed source RHS is used for both arms, with decimal-to-binary64 source
rounding checked against exact rational-to-binary64 conversion.

Checkpoint resume checks the unchanged dependency manifest and saved column
hashes. It does not count as a numerical replay of those columns. A complete
`--verify` recomputes all columns and final matrices. Original artifacts are
unchanged. Partial or failed products are retained, not silently overwritten.

## Full-Grid Six-Column Pilot

The fixed columns0,771,1539,1540,1541,1542 were built over all2313points:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_paired_design.py --pilot
```

Exit0. This produces six raw/corrected column pairs, not the full matrix.

## Fresh Action And Storage Check

`scripts/sgb_native_paired_action_check.py` tests19previously selected points
times six columns times both arms (228cases) at100/120digits. It uses the
original full field evaluator, forms metric perturbations, and recomputes
the mixed Ricci action through complex-step evaluation. Stored longdouble
values are restored via exact integer ratios for the rounding comparison.

Fixed gates: high-precision scaled action closure1e-60, storage error1e-17.
All saved direct-action arrays agree at40digits across100/120precision.
Maximum scaled closure1.2106457261756606e-71; storage error5.295219062547875e-20.
These are abs(delta)/(1+abs(reference)) metrics, not relative errors near zero.

Build and full action-check replay exited0; report reproduced exactly:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_paired_action_check.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_paired_action_check.py --verify
```

Saved report: `data/derived/sgb-native-paired-action-check-v1/report.json`.
This does not certify all matrix columns or constitute independent physical
validation; geometry routines are shared.

## Full Assembly And Remaining Work

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_paired_design.py --resume
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_paired_design.py --verify
```

Resume retained the six manifest/hash-checked pilot columns and computed the
remaining1537 with32workers. The second command subsequently completed the
full numerical replay with exit0. Before fitting, verify the assembled
matrices and unchanged RHS, then apply the frozen QR/cutoff protocol and
retain both arms and all outcomes. Quantify the target's rounded/true-horizon
mismatch explicitly. No full fit, continuum convergence, qualified physical
metric or new physics has been established; reserved24points remain untouched.

## Completed Build And Structural Check

The full resume run exited0 after computing all1537remaining columns. Artifact:
`data/derived/sgb-native-paired-design-v1/design.npz`, SHA256
`b515cb4fa9c5495cd56702a496322b69c3849afc4cff3b8ada535c9f8626dbe3`.
The platform longdouble significand is64bits, as recorded in the manifest.
All1543 raw/corrected unnormalized column products and hashes are retained.

`scripts/sgb_native_paired_structure_check.py` verifies every column hash and
input dependency, both matrix shapes/finiteness/positive norms, unit column
normalization, unchanged coordinates/component norms/selected points, and
exact equality of the saved RHS with `sgb-manufactured-fit-v1/rhs.npz`.

| Arm | Column norm range | Max squared unit-norm error |
| --- | --- | --- |
| Raw | 1.9125865986534063 to168.41337437289707 | 2.949029909160572e-17 |
| Corrected | 1.9125865988183888 to168.41337468542267 | 2.5587171270657905e-17 |

Both pass the fixed1e-12normalization gate. Structural check and its replay
exited0 and reproduced the report exactly:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_paired_structure_check.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_paired_structure_check.py --verify
```

Report: `data/derived/sgb-native-paired-structure-check-v1/report.json`.
The structural check is not a full numerical assembly replay. The separate
`sgb_native_paired_design.py --verify` subsequently passed before the paired
fixed-cutoff QR fits; see the replay receipt and benchmark log.

The full-grid target horizon mismatch was also quantified without changing
the source: weighted action maximum6.645206161500321e-34. Its audit and replay
passed; see `sgb_target_horizon_compatibility_20260927.md` for precision gates,
the retained aborted v1 implementation and interpretation limits.

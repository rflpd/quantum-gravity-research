# New-Resolution Action And Assembly Pilots

## Scope

The preceding map-construction batch was substantive progress. This batch
checks the field/profile machinery at both new degree choices before full
resolution matrices are assembled. Neither source nor fit data is changed.

`docs/sgb_native_resolution_pilot_protocol.json` freezes six columns per map:
first, midpoint and last four, crossed with the same three angles and three
true-horizon radius ratios used in the baseline pilot. The selection rule is
based on dimensions, not observed residuals.

Low columns:0,563,1123,1124,1125,1126.
High columns:0,1011,2019,2020,2021,2022.
Angles:.173,.683,.9983. Radius/root ratios:1.0000001,2,10.

## Native Action Checks

`scripts/sgb_native_resolution_pilot.py` compares the original full field
evaluator and differentiating horizon profiles with angular/radial-contracted
caches. It checks raw and corrected jets, corrected fresh geometry actions,
horizon quantities and action linearity, at100/120digits. Arrays must match
at40saved digits and all absolute diagnostic gates remain1e-60.

Both resolutions pass all108 column/angle/radius combinations. Full replay
reproduces all36case records and the report exactly. Maximum absolute checks:

| Check | Low | High |
| --- | --- | --- |
| Boundary quantities | 4.602295880367644e-96 | 1.291023689238981e-94 |
| Reference/cached jets | 9.125494290088816e-93 | 2.780187754014011e-91 |
| Reference/cached fresh actions | 5.181096848335771e-82 | 5.298156974502256e-81 |
| Action linearity | 3.119172542333925e-82 | 4.571570033971969e-81 |

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_resolution_pilot.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_resolution_pilot.py --verify
```

Both exit0. Artifact: `data/derived/sgb-native-resolution-pilot-v1/`.
This is a six-column pilot at each level, not all-column action certification
or independent physical validation.

## Resolution-Aware Assembly

`scripts/sgb_native_resolution_design.py` preserves the baseline assembly
algorithm and keeps that script/artifacts untouched. It reads n,Lmax and map
dimensions from the frozen resolution inputs, requires successful map replay
and native-action pilot reports, and puts each resolution in its own directory.

The100digit native calculation, float-rounded coordinate policy, operator
cache, component weights, direct manufactured source and conversion through
50decimal digits to longdouble are unchanged. Each level retains paired
raw/corrected column products and will compute separate norms when all columns
are available. Manifests hash degree choices, maps, protocols and dependencies;
resume rejects mismatched checkpoints. Only the pilot branch has run so far.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_resolution_design.py --level low --pilot
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_resolution_design.py --level low --pilot --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_resolution_design.py --level high --pilot
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_resolution_design.py --level high --pilot --verify
```

Both pilot builds exited0 and saved six column pairs over all2313points.
Both full-grid pilot replays exited0 with every product array exactly matching.
A separate post-run file inspection confirmed six files per level, matching
checksums, raw/corrected shapes2313x8, and finite values throughout.
Outputs: `data/derived/sgb-native-resolution-design-v1/{low,high}/`, with a
manifest and per-column arrays/checksums. There are no complete design files
or fit reports at these resolutions yet. Future full assembly branches have
passed syntax inspection but have not been exercised to completion.

## Next Work

Complete the two full paired designs with `--level low --resume` and
`--level high --resume`, retaining the verified pilot checkpoints. Full
numeric replays, stored-action/normalization/RHS checks and fixed repeated QR
fits follow. Compare against the unchanged target on the frozen18+30probes.
Do not infer convergence from successful machinery checks or from using more
coefficients. The24reserved physical points remain untouched. No physical
metric qualification, ringdown prediction or new physics is established.

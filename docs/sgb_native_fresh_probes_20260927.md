# Fresh Manufactured Probes

## Scope And Frozen Inputs

The preceding paired known-answer benchmark was substantive numerical progress.
This batch tests its unchanged four fit outputs at new coordinates, without
refitting or changing sources, weights, map, solver cutoff or normalization.

`docs/sgb_native_fresh_probe_protocol.json` was saved before evaluation:

-18off-grid points: x=.000137,.00317,.083,.431,.873,.99983 crossed with
  u=.119,.563,.9917; r=production_p/x without binary64 radius rounding.
-12horizon points: r=true_root*(1+epsilon), epsilon=1e-5,1e-7,1e-9,1e-11,
  at the same three angles, recomputing root/r/x in each precision context.
-All4saved fit outputs,100/120digits,40saved digits, metric/roundtrip gates1e-60.

All30coordinates are unique and disjoint from the2313training coordinates,
the previous18diagnostic points, and the24reserved physical-validation points.
This disjointness is explicitly checked; no claim of an exhaustive comparison
against every historical project coordinate is made. The grid was chosen after
the earlier diagnostic results, so this is not independently blinded validation.

## Retained Failed v1

`scripts/sgb_native_fresh_probes.py` constructed the background with
`mp.matrix(4,4,bg[:16])`. That call did not populate the matrix: it silently
created zeros. A direct2x2constructor check confirmed the behavior. As a
result the ingoing error arrays were spuriously zero, but the independent
known-Kerr metric transform gate failed at every point (maximum~1.242e8).
Build and full replay both exited1 and reproduced the failed report.

The v1script and `data/derived/sgb-native-fresh-probes-v1/` are retained.
Its ingoing error numbers are invalid and must not be interpreted physically.
This was a test implementation defect, not a physical-model falsification.

## Corrected v2

`scripts/sgb_native_fresh_probes_v2.py` uses explicit matrix rows, as in the
earlier established horizon diagnostics. It changes no points, fits, precisions
or tolerances. It additionally verifies that every field-jet and scaled-mixed
equation-error array exactly matches the unaffected v1arrays.

Build and full replay exited0; all30cases, arrays and the report reproduce
exactly.100/120arrays agree at40digits. Both repeated fits in each arm give
identical probe results. Maximum known-Kerr metric transform error8.6673e-80;
maximum tensor roundtrip error1.6472e-83, both below the fixed1e-60gate.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_fresh_probes_v2.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_fresh_probes_v2.py --verify
```

Artifact: `data/derived/sgb-native-fresh-probes-v2/report.json`, with per-point
records, protocol/input hashes, failed-case list and explicit scope.

## Results

All18off-grid and12horizon points strictly improve in maximum scaled equation
error under the correction. The two repeat runs within each arm are identical.

| Off-grid maximum | Raw | Corrected |
| --- | --- | --- |
| Scaled mixed equation error | 6.873232849292614e-7 | 1.753939273032445e-10 |
| Ingoing covariant equation error | 6.729294851669420e-5 | 6.845416139556603e-10 |
| Any of24field-jet errors | 7.515840170489964e-5 | 1.069513901796990e-9 |

The off-grid maximum scaled equation error improves by3918.74times. The
ingoing maximum improves by98303.66times. These are coordinate-component
comparisons of a manufactured problem, not invariant curvature observables.

| Horizon epsilon | Raw max ingoing error | Corrected max ingoing error |
| --- | --- | --- |
| 1e-5 | 1.516219402936428e-2 | 6.979706159529716e-10 |
| 1e-7 | 1.516266753776697e2 | 6.988110756104225e-10 |
| 1e-9 | 1.516283940971436e6 | 6.988194859475199e-10 |
| 1e-11 | 1.516284114521110e10 | 6.988195700489638e-10 |

Across this sampled approach, raw errors grow strongly while corrected errors
level off. At epsilon1e-11 the corrected scaled mixed error is1.201621870606684e-11.
No global regularity theorem or epsilon->0bound follows from these four offsets
and three angles. The original target's rounded/true-horizon mismatch remains
as documented; neither target nor source was changed.

## Next Work

Freeze resolution controls using the same source, component weights and probe
definitions, retaining both arms where feasible. Test whether errors remain
controlled as the representation changes. Additional manufactured targets with
less restricted boundary/charge content are still needed. Do not promote a
physical-source fit on the basis of this one-resolution, one-spin, one-target
test. Reserved24physical probes remain untouched. No new physics, qualified
physical metric, ringdown prediction or GR/quantum bridge is established.

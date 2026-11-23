# Manufactured Target Horizon Compatibility

## Question

The original manufactured target vanishes at the rounded production radius p,
whereas the corrected basis enforces conditions at the true Kerr root. Keep
the original target/source fixed and quantify the effect of hypothetically
applying the same correction to that target over the2313training points.

## Retained Failed Implementation

`scripts/sgb_target_horizon_compatibility.py` repeatedly fetched
`data['operators']` inside the point loop. Because data was an NpzFile, this
repeatedly decompressed the complete operator array. The process was stopped
with SIGINT, exit130; its traceback confirmed it was in NumPy/zipfile array
decompression at line43. No completed result artifact was produced. The
original script is retained. This was a performance implementation failure,
not a numerical falsification or a reason to change a scientific gate.

The separately versioned v2 script loads points/operators/norms once before
the loops. All equations, coordinates, points, precision levels and gates are
unchanged. The main paired-matrix process was not interrupted.

## Full-Grid Calculation

`scripts/sgb_target_horizon_compatibility_v2.py` uses the saved exact polynomial
target coefficients with the boundary-profile cache at100/120digits. At each
point it computes24correction jets and applies the saved high-precision local
operator. It records all8scaled action components and the maximum fixed-weight
action. Nothing is written to the target, source or input caches.

Build exited0. Numerical precision agreement uses abs(delta)/(1+abs(reference))
with a fixed1e-70gate, not exact40digit equality near zero.

| Quantity | Maximum / value |
| --- | --- |
| p minus true horizon | -6.2877959388890416e-17 |
| Absolute correction jet | 3.476745456040528e-32 |
| Absolute r^4frame-scaled correction action | 1.4539725409956472e-28 |
| Absolute component-weighted correction action | 6.645206161500321e-34 |
| 100/120 scaled precision difference | 3.699438045474262e-94 |

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_target_horizon_compatibility_v2.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_target_horizon_compatibility_v2.py --verify
```

Artifact: `data/derived/sgb-target-horizon-compatibility-v2/report.json`.
Full replay exited0 and reproduced the complete saved report exactly.

## Limits

This quantifies a particular corrected target, not exact representability in
the1543column mapped subspace, an irreducible fit floor, a continuum bound,
or an invariant physical observable. In particular, mapping/projection and
solver errors remain separate questions. Source arrays are unchanged and
reserved24physical validation points remain untouched. No physics discovery
or physical metric qualification follows from these results.

# Normalization Resolution Plateau

## Result

Four bounded ISEM normalization controls at N64/80 and omega+/-0.5 completed
without warnings, selector loading or GSN fallback. All fixed1e-6 comparison
gates pass, but increasing N does NOT remove the discrepancy with the independent
Wronskian reference. N64/N80 are nearly identical, indicating a resolution
plateau under these particular matching controls, not proof of absolute accuracy.
The previous correlation audit and this control batch made progress.

## Controls and comparison

Pinned low-level direct builder, xm=-1,rhom=1,tol1e-12, all expansion and
transformation flags false. Negative frequency follows the same conjugation
convention as earlier controls. Five smoke radii (gaps1e-5,1e-4,1e-3,.01 and
r1.8) are checked against fresh native MST values. The reference incidence
amplitude is calculated from the local IN and GSN UP Wronskian at r2.2,2.5,3;
constancy passes its1e-8 gate. This reference also has numerical uncertainty.

| Metric | omega +0.5 | omega -0.5 |
| --- | ---: | ---: |
| N64 incidence discrepancy | 2.529900e-10 | 2.257341e-11 |
| N80 incidence discrepancy | 2.529904e-10 | 2.257465e-11 |
| N64/N80 incidence change | 5.629e-16 | 1.851e-15 |
| Maximum radial/derivative discrepancy | 6.906e-16 | 7.118e-16 |
| Largest split mismatch | 2.151e-13 | 4.438e-13 |

Compared with earlier N32/48, the changes are nonmonotonic. Do not select N32
merely because it happens to agree more closely with the local reference, or
select N80 merely because it is larger. Near-horizon radial values can remain
essentially unchanged while normalization is affected by matching elsewhere.

The original negative N48 aggregate conservative-envelope failure remains
unchanged. No full source was rerun at N64/80, and no new result was produced by
renormalizing historical arrays to a preferred answer. The previous exact
correlation decomposition continues to bound observed disagreements only,
not unknown errors or physical modeling uncertainty.

## Reproduction and next batch

```bash
.venv/bin/python scripts/direct_wave_normalization_refine_run.py
.tools/pybhpt/bin/python scripts/direct_wave_normalization_refine_compare.py
```

The runner calls `scripts/direct_wave_normalization_refine.jl`, uses four
single-thread workers, and enforces180seconds per job with cleanup. Outputs
`direct-wave-normalization-refine-v1` and
`direct-wave-normalization-refine-comparison-v1` refuse overwrite and hash inputs.
All jobs are terminal.

Next inspect which numerical stages consume tol and matching locations in the
pinned builder, then vary a single control in a small two-frequency experiment
at a fixed converged N. Prefer testing tol or matching location to increasing N
again. Retain warnings and the reference's own uncertainty; neither plateau
agreement nor a tiny internal split mismatch alone certifies the amplitude.
Only rerun complete source nodes if that test establishes a material change.
No new physics, full waveform validation, or quantum-gravity inference follows.

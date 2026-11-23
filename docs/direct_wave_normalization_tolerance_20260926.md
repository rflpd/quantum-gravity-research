# Normalization Tolerance Control

## Result

Changing only the requested tolerance from1e-12 to1e-14 improves agreement with
the independent Wronskian reference at both frequencies and N64/80. This changes
the numerical calculation, not the physical model or acceptance gates. Four
jobs completed without warnings, selector loading or fallback. The preceding
resolution plateau and this tolerance batch made concrete progress.

## Source inspection and controlled comparison

Pinned `src/ISEM/Matching.jl:_Pin_real_adaptive` uses tol for the horizon-series
convergence radius and forwards it to infinity/horizon iteration. Its adaptive
refit mismatch target is independently hardcoded1e-12; we did not edit that
target or any package code. `Iteration.jl` forwards tol to infinity coefficients,
convergence radii and ordinary-point step selection. Thus tol is not merely a
final reporting threshold.

Saved metadata checks confirm all other explicit controls, radii and eigenvalues
are unchanged relative to the1e-12 cases at the same N and frequency. Comparison
retains radial/incidence1e-6, eigenvalue1e-10, transmission1e-12, split-mismatch1e-8
and no-warning gates. No gate was relaxed. Reference computation is unchanged:
local IN with GSN UP Wronskian at2.2,2.5,3, whose own errors remain relevant.

| Incidence discrepancy | tol1e-12 | tol1e-14 |
| --- | ---: | ---: |
| +0.5,N64 | 2.529900e-10 | 5.564738e-11 |
| +0.5,N80 | 2.529904e-10 | 5.564583e-11 |
| -0.5,N64 | 2.257341e-11 | 2.423731e-12 |
| -0.5,N80 | 2.257465e-11 | 2.424093e-12 |

Improvement is about4.5x positive and9.3x negative. N64/N80 incidence changes
are<=1.502e-15. Radial/derivative errors against native MST remain<=7.118e-16.
Split mismatches are<=1.863e-15 positive and<=9.141e-15 negative. All smoke
comparison gates pass. A smaller split mismatch is not an absolute amplitude
error bound, and near-horizon sample agreement does not prove unchanged radial
values throughout the source domain.

## Limits and next batch

Historical source integrals have NOT been renormalized or rerun at the new
tolerance. The original negative N48 conservative-envelope failure remains.
The common-normalization correlation audit still describes observed saved
disagreements, not true physical error.

Next propagate tol1e-14 through fresh dense radial calculations at N64/80 on
all corrected source grids, retaining the consistent trajectory and the same
physical parameters. Combine adjacent regions into a single radial sampling
job where possible, then separately assemble the source and compare the full
finite-window sum with unchanged component/aggregate gates. Reuse local arrays
only with exact coordinate and provenance checks. Do not replace only the
normalization while assuming that untested radial samples are unchanged.
This targeted control provides a reason for that rerun; another N-only scan
does not. No physics discovery or full-waveform validation is established.

## Reproduction

```bash
.venv/bin/python scripts/direct_wave_normalization_tolerance_run.py
.tools/pybhpt/bin/python scripts/direct_wave_normalization_tolerance_compare.py
```

The runner calls `direct_wave_normalization_tolerance.jl`. Four single-thread
workers have180second per-job limits with process-group cleanup. Outputs in
`direct-wave-normalization-tolerance-v1` and its comparison directory refuse
overwrite and hash their dependencies. All jobs are terminal.

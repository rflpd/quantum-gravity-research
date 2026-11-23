# Startup Window Sensitivity

## Experiment

Hold trajectory, orbital inputs, radial solutions, normalization and late taper
fixed. Change only the degree-seven startup ramp duration from 60M to 30M or
90M. Split quadrature at each new ramp endpoint while retaining the original
60M split. Test omega=-1 and +0.9 at 64/128 panels per segment.
This is a controlled setup variation, not a physical modification of GR.

## Results

| Frequency | Ramp | Coefficient magnitude | Relative complex change from 60M | Sampling change |
| --- | --- | --- | --- | --- |
| -1 | 30M | 1.629e-5 | 17.46 | 4.58e-10 |
| -1 | 90M | 1.030e-7 | 0.8954 | 8.37e-8 |
| +0.9 | 30M | 2.103e-3 | 0.01736 | 7.09e-13 |
| +0.9 | 90M | 2.065e-3 | 0.001151 | 3.35e-13 |

The negative-frequency magnitude differs by about 158 times between 30M and
90M. Its 90M sampling check fails the 1e-8 target, but that ~8e-8 numerical
change is far smaller than the window dependence. Do not present this coefficient
as an intrinsic, window-independent black-hole signature. The positive control
is less sensitive, but also not exactly window-independent.

## Execution Failure And Recovery

`scripts/direct_wave_window_sensitivity.py` completed eight cases, then exited
1 on the ninth (baseline refinement). Adding the nominal 60M breakpoint twice
with slightly different numerical root brackets created a near-zero interval;
the distinct-radii assertion correctly rejected it. Original report remains
`complete=false`; no output was overwritten or relabeled complete.

`scripts/direct_wave_window_baseline.py` separately ran the 60M, omega=-1,
256-panel case using the original grid, with no redundant breakpoint. It
completed successfully. The 128-to-256 comparison is about 3.18e-9 relative,
supporting baseline sampling convergence. This is a separate recovery artifact,
not a claim that the failed original batch completed.

## Reproduction And Provenance

```sh
timeout 180s env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/pybhpt/bin/python scripts/direct_wave_window_sensitivity.py
timeout 60s env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/pybhpt/bin/python scripts/direct_wave_window_baseline.py
```

Both scripts refuse existing output directories. The first retains the
described failure; do not rerun it expecting nine successful cases.
Artifacts are `data/derived/direct-wave-window-sensitivity-v1` and
`data/derived/direct-wave-window-baseline-v1`. All nine saved array hashes and
recorded input/script hashes verified. No running jobs remain.

## Research Consequence

Numerical precision is now better than a major modeling sensitivity. Stop
treating weak spectral structure as an immediate new-physics candidate.
Next isolate the early-ramp contribution from the later plunge contribution
on a common grid, and define a time-domain comparison insensitive to startup
before investing in a dense spectrum. A waveform with an arbitrary ramp must
not be compared with simulations as though it were a complete physical inspiral.
This is a useful falsification of window-independence, not a novel physics
discovery or a criticism of the source papers' explicitly windowed calculations.

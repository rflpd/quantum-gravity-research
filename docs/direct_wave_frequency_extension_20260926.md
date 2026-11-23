# Five Additional Source Frequencies

## Scope

Extended the spin 0.7, l=m=2 raw windowed plunge source to omega=-1,-0.2,
0.1,0.9,1.2. These are isolated dimensionless frequencies, not detector data
or a reconstructed waveform. Used rebuilt orbital constants, checked panel
trajectory, degree-12 horizon expansion below gap 0.01, and full late window
ending at rstar=-75. Zero frequency remains excluded.

Each frequency checks angular cutoff 18 versus 24, radial MST/exterior-ODE
join consistency, horizon-series source agreement at nine overlap points,
normalization W conservation, and source panels 64 versus 128 per segment.
Angular cutoff agreement is a resolution check, not a new independent angular
ODE validation; existing angular implementation tests still supply that context.

## Completed Results

| Frequency | Relative sampling change | Horizon overlap error |
| --- | --- | --- |
| -1.0 | 9.003e-9 | 8.454e-11 |
| -0.2 | 1.878e-10 | 4.796e-11 |
| 0.1 | 2.784e-13 | 3.400e-11 |
| 0.9 | 7.206e-13 | 4.273e-11 |
| 1.2 | 1.078e-11 | 5.606e-11 |

All five passed the implemented 1e-8 source/overlap thresholds. Maximum
radial join error was below 8.7e-13. All child processes returned zero with
empty stderr. The -1 case is close to the sampling threshold, so acceptance
here is provisional empirical convergence, not a rigorous error bound.

## Reproduction And Records

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_frequency_extension.py
```

Angular children use `.tools/direct-wave` (30-second cap); source children use
`.tools/pybhpt` (60-second cap). Output directory
`data/derived/direct-wave-frequency-extension-v1` is immutable on rerun.
It contains angular seeds/resolution differences, per-frequency reports, ten
quadrature arrays, and aggregate report. All recorded input/script and all ten
array SHA256 hashes were independently verified. No new downloads. All jobs
terminal. Source evaluations total 30,720 per frequency across two resolutions.

## Next Decision

The machinery works beyond the original frequency controls. Before a dense
spectrum, check window sensitivity: weak negative-frequency components may
depend strongly on the artificial release ramp and should not be interpreted
as intrinsic black-hole features. Refine the -1 sampling once more and compare
release-ramp durations with fixed physical trajectory and conventions. Preserve
that distinction when selecting a frequency grid and eventual inverse transform.
No new-physics finding, completed waveform, or observational constraint.

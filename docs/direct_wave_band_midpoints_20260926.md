# Positive-Band Midpoint Refinement

## Executed Batch

Added omega=0.15,0.25,...,0.85 to the existing 0.1..0.9 grid. Each midpoint
uses the unchanged matched-band worker: angular resolution and radial/horizon
checks, common grids for 30M/60M/90M ramps, and 64/128 source panels per segment.
Eight children completed successfully with empty stderr, yielding 16 additional
source integrations. Original results were retained unchanged.

All 34 old/new array hashes and recorded dependency hashes checked. Maximum
source sampling change across the combined grid remains 4.475e-12 relative.
This verifies per-frequency convergence only, not the frequency quadrature.

## Aggregate Diagnostic

Fixed positive band [0.1,0.9], Simpson integration of the raw coefficient norm:

| Frequency spacing | Baseline norm | 30M difference/baseline | 90M difference/baseline |
| --- | --- | --- | --- |
| 0.2 | 0.960874 | 0.133249 | 0.093849 |
| 0.1 | 0.582757 | 0.267597 | 0.132695 |
| 0.05 | 0.533228 | 0.282488 | 0.147670 |

The baseline norm still changes about 8.5% relative to the preceding grid.
Both difference ratios also change materially. These numbers remain provisional
quadrature diagnostics, not established contamination fractions, radiation
energies, strain norms, or observational results. Numerical accuracy of each
coefficient does not resolve the spectral variation between samples.

## Reproduction

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_band_midpoints.py
```

Immutable output: `data/derived/direct-wave-band-midpoints-v1`, including all
angular seeds, per-frequency arrays/reports, batch report and combined summary.
Existing directories cannot be overwritten. Each angular child is limited to
30 seconds and each source child to 60 seconds. Parent returned zero; no live
jobs remain. No downloads or changed physical assumptions.

## Next Decision

Frequency spacing, not source-integration precision, is now the limiting issue.
Next add step-0.025 midpoints. Use a declared 1% successive-refinement threshold
for the baseline band norm AND both difference ratios as a diagnostic gate,
not a rigorous error bound; require a further corroborating refinement before
reporting a settled aggregate estimate. Do not widen the band or change ramps
during that test. A time-domain waveform still needs separate phase, bandwidth,
zero-frequency and negative-frequency controls. No new physics established.

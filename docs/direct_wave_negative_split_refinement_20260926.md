# Negative-Band Refinement Passes Impact Check

## Scope And Execution

The previous goal turn made progress: two fine frequency grids agreed while
coarse-to-fine quadrature still failed. This batch tested the proposed higher
order without changing the source, windows, normalization or accuracy target.

Computed Gauss96 separately on [-1.3,-0.8] and [-0.8,-0.3], using 16 concurrent
workers with one BLAS/OpenMP thread per child. All 192 jobs completed with
zero exit codes. Verified 384 source-array hashes and 192 angular-input hashes.
Source startup durations remain 30, 60, 90M, in that order in all arrays.

## Result

All five tested intervals pass the unchanged 0.001 total-impact criterion
for all three startup durations. Comparators are the saved split Gauss64 and
global Gauss128 results. The criterion includes the discrete source-resolution
change envelope and the larger of the two frequency-resolution differences.
The denominator is the previous nominal [-0.3,1.3] response's interval L2 norm.

Late 320..400M results:

| Ramp | Split64-to96 / previous response | Global128-to-split96 / previous response |
| --- | --- | --- |
| 30M | 9.82143e-10 | 4.36336e-13 |
| 60M | 6.47683e-11 | 4.35436e-13 |
| 90M | 1.30119e-11 | 4.35605e-13 |

Relative to the negative-band addition itself, split64-to96 late changes are
2.066e-7, 9.200e-7 and 3.200e-7 respectively. This is resolution evidence for
the tiny addition, not merely its small impact on the larger waveform.
The baseline addition remains 7.04017e-5 of the previous late response.

120 new frequency cases fail the strict relative source-sampling threshold
of 1e-8; maximum is 4.03612e-6. The late source-resolution-change envelope
relative to the previous response is at most 1.634e-11. That envelope bounds
only the finite sum of differences between sampled resolutions, not the true
continuum source error. Strict failures and earlier coarse-frequency failures
are retained; this new passed impact check does not rewrite them.

## Interpretation And Exit Decision

The late discrepancy is consistent with inadequate coarse frequency
quadrature. Three finer grids now corroborate the outer-negative estimate.
No further refinement of this interval is warranted absent new evidence.
This is a numerical GR benchmark result, not new physics, a complete waveform
validation, or an independent test of GR.

Nominal raw frequency coverage remains [-1.3,1.3], with qualified central
integration. Missing tails, observer angular factors, filtering conventions,
and independent physical waveform comparison remain outstanding. No claim
of a uniform pointwise error bound follows from interval L2 checks.

Next bounded work:

1. Extend coverage toward the stored reference calculation's finite [-2,2]
   range, reusing the existing positive [1.3,1.7] data. Use panelized frequency
   quadrature and preserve absolute and relative failure records separately.
2. Reconstruct an explicitly specified observer-direction curvature waveform
   with the frequency-dependent angular factor and the reference Gaussian
   filter. Do not call the current raw coefficient integral detector strain.
3. Audit an independently implemented physical comparator with matching
   trajectory, windows and conventions before anomaly fitting. If unavailable,
   record the reproduction limit; do not substitute repeated convergence checks
   for progress toward quantum gravity.

## Reproduction And Provenance

```sh
.venv/bin/python scripts/direct_wave_negative_split_refinement.py
```

Immutable output: `data/derived/direct-wave-negative-split-refinement-v1`.
The script refuses to overwrite it; a fresh reproduction needs a new versioned
output path. `report.json` retains dependency hashes and job records;
`summary.json` retains all interval checks and source failures; `responses.npz`
retains the new and comparison transforms. Existing completed runs unchanged.
All jobs terminal. No discovery or completion of the broader goal.

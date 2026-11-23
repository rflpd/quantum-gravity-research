# Matched Positive-Band Startup Spectra

## Calculation

Nine frequencies omega=0.1,0.2,...,0.9 at spin 0.7, l=m=2. For each,
computed the physical raw windowed source with common quadrature nodes for
startup ramps 30M,60M,90M. Reused the validated panel trajectory, rebuilt
orbital constants, piecewise radial solution, and degree-12 horizon expansion.
Compared 64/128 source panels per segment. Each frequency also checked angular
cutoff convergence, radial join, W conservation and horizon-source overlap at
gaps 0.005 and 0.01. No extra response factor applied to the raw coefficients.

All nine children completed at both source resolutions (18 integrations,
54 ramp-specific coefficient evaluations). Largest relative source sampling
change: 4.475e-12. Largest horizon overlap error: below 8.6e-14.
These checks concern integration at each frequency, not integration across
frequencies. Individual errors are empirical comparisons, not rigorous bounds.

## Window Dependence

Startup effects are not confined to negative frequencies. For example, at
omega=0.4, changing the ramp from 60M to 30M/90M changes the complex coefficient
by 47.9%/22.3% relative to the 60M coefficient. At omega=0.9 the corresponding
changes are 1.74%/0.115%. Ratios can be large near small baseline coefficients;
they are not fractional energy changes or new-physics evidence.

## Frequency Resolution Fails

Diagnostic Simpson norms of the raw spectrum over this fixed positive band:

| Frequency step | Baseline band norm | 30M difference/baseline | 90M difference/baseline |
| --- | --- | --- | --- |
| 0.2 | 0.9609 | 0.1332 | 0.09385 |
| 0.1 | 0.5828 | 0.2676 | 0.1327 |

These aggregate estimates are NOT converged. The table demonstrates the need
for finer frequency resolution, not a measured contamination fraction. There
is no complete spectrum, no zero-frequency treatment, no negative-frequency
completion, no bandwidth convergence, and no observer-angle or strain
conversion in this diagnostic. Do not inverse-transform these sparse points
and label the resulting curve a validated waveform.

## Reproduction And Records

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_matched_band.py
.venv/bin/python scripts/direct_wave_matched_band_summary.py
```

Immutable artifacts: `data/derived/direct-wave-matched-band-v1` and
`data/derived/direct-wave-matched-band-summary-v1`. Angular children use the
qnm environment with 30-second caps; source children use pybhpt with 60-second
caps. All return zero with empty stderr. Summary verified all 18 source-array
hashes and recorded input/script hashes. No new downloads or live jobs.

## Next

Add midpoint frequencies (step 0.05) on the same fixed band, retaining the
existing samples and matched windows. Compare band norms again before any
time reconstruction. If still unresolved, refine where the complex spectrum
varies rapidly; do not equate per-frequency precision with spectral resolution.
This is control of a GR benchmark's startup dependence, not quantum gravity.
No independently checked new-physics finding has been established.

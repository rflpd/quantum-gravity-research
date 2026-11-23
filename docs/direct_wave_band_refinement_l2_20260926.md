# Frequency Spacing 0.025 Check

## Execution

Added 16 midpoint frequencies to the same positive band [0.1,0.9], retaining
all older samples. Each uses the existing matched-window worker and two source
resolutions. All 16 children completed successfully with empty stderr. Combined
grid: 33 frequencies, 66 source arrays. All array hashes and recorded parent/
dependency hashes verified. Maximum per-frequency source sampling change is
still 4.475e-12 relative. No new data or changed physical assumptions.

## Declared Gate Fails

| Diagnostic | Spacing 0.05 | Spacing 0.025 | Relative change |
| --- | --- | --- | --- |
| 60M baseline band norm | 0.533228 | 0.492728 | 7.60% |
| 30M difference/baseline | 0.282488 | 0.305795 | 8.25% |
| 90M difference/baseline | 0.147670 | 0.159193 | 7.80% |

All three fail the predeclared 1% successive-change diagnostic. None is a
settled physical contamination estimate. The threshold concerns fixed-band
quadrature only, not total radiation energy, observer strain or a full waveform.

A follow-up interval decomposition locates most of the baseline squared-norm
change in [0.2,0.3] (-0.00949645) and [0.3,0.4] (-0.03033926), approximately
96% of the net change. The sampled baseline magnitude peaks at omega=0.3.
This localizes quadrature difficulty; it does not identify a new physical mode
or prove that other intervals are converged. The interval check uses Simpson
integration of |Z_60|^2 on matching endpoints, fine minus previous spacing.

## Records And Reproduction

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_band_refinement.py --level 2
```

Immutable output `data/derived/direct-wave-band-refinement-l2` includes angular
inputs, per-frequency results, arrays, batch report and summary with
`gate_pass=false`. Existing output cannot be overwritten. The reusable runner
also supports subsequent dyadic levels, only after checking required parent
batches and dependency hashes. Angular/source children retain 30/60-second caps.
Parent exited zero after recording the failed scientific gate; all jobs terminal.

## Next

Proceed to spacing 0.0125, keeping the same band, ramps and norm definitions.
Track interval contributions around 0.2..0.4 alongside all three aggregate
diagnostics. A passing refinement would still require corroboration and would
not validate a time-domain inverse transform. Startup dependence is established
pointwise, but its band-wide size remains unresolved. No new-physics finding.

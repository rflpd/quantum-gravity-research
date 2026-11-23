# Direct-wave filter convention control

Date: 2026-09-26. Previous turn: progress (pinned sources and identified a
specific known-GR validation test). Current batch completes the first numerical
control. No NR simulation, detector inference or new physics result.

## Reviewed implementation

Acquired `qnm_filter/gw_data.py` at commit
`55f14436d4ea510b71754b95da9701009e8a1c12`, stored in
`data/raw/direct-wave-filter-v1/`. Git blob verified:
`3eb2583b571be161a79e18be75ba8255560adc67`.
SHA256: `059e6dc9a780ed7183e8cd2e41aa49bbd43a12b6751fbab870ebf8ed2bcebca3`.

The NR path uses NumPy ifft as the positive-exponent forward transform, then
fft for the inverse. Frequency coordinates are angular frequencies. For a
mode omega=a-i*b, b>0, the primary factor is

```
F(w) = (w-omega)/(w-conjugate(omega)).
```

Its magnitude is one for real w. Under the continuous positive-exponent
Fourier convention, exp(-i*omega*t)*H(t) has transform i/(w-omega).
Multiplication yields i/(w-conjugate(omega)), whose inverse is
-exp(-i*conjugate(omega)*t)*H(-t). The filter moves this ideal component
before its onset; it does not erase its global norm. This is known rational
filter mathematics, not a new theorem or evidence of an upstream bug.

## Executed checks

`scripts/direct_wave_filter_control.py` extracts only the reviewed pos_filter
method through AST and supplies NumPy. No upstream imports, qnm cache or
arbitrary package initialization is executed. The source's invalid-escape
docstring emits a SyntaxWarning during parsing; execution succeeds.

Report: `data/derived/direct-wave-filter-control-v1/report.json`.
Six fixed controls use omega=0.5-0.1i, sampling steps 0.1/0.05/0.025 and
half-spans 102.4/204.8. Onset has half weight. Post-onset checks use t=10..50,
away from the discontinuity; the analytic comparison uses both signs of t.

- Algebraic implementation agreement: asserted <1e-14.
- Post-onset norm / input post-onset norm: 1.39e-8 to 1.25e-6.
- Total norm preserved within 5.33e-15.
- Interior analytic relative error: 2.08e-6 to 3.34e-5.
- Deliberately conjugating the filter leaves post-onset ratios 2.22-2.23.

The short-span fine-grid residual plateaus near 8.3e-7; extending the span
reduces it. This is consistent with finite-window contamination in this control,
not a physical direct-wave component. Convergence here does not guarantee
convergence for a truncated NR merger or a bank of ten filtered modes.

## Decision

The primary-mode Fourier sign and all-pass behavior pass this scoped test.
Do not count pre-onset power or a nonzero total filtered norm as subtraction
failure. The mirror-mode labeling, mass normalization, multimode multiplication,
NR resampling and boundary placement remain unvalidated.

Next acquire versioned metadata and the required 22 waveform for the already
selected SXS:BBH:0305 and0178. Establish remnant-mass versus initial-total-mass
units and extraction/resolution before filtering. Preserve a separate unfiltered
waveform and evaluate window sensitivity; no real-event posterior is justified
until the physical mapping survives known-GR controls. Do not add more arbitrary
synthetic modes as a substitute for that test.

All jobs terminal; broad goal incomplete.

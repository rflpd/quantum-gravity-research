# Fixed-Band Convergence Gate Passes

## Completed Batch

Added 64 midpoint frequencies at spacing 0.00625. All children completed with
zero exit codes and empty stderr. Combined grid: 129 frequencies and 258
source arrays, with all recorded array and dependency hashes verified.
Maximum source-sampling relative difference is 6.069e-12. Same spin, band,
source model, startup windows and late taper as the previous batches.

## Predeclared Diagnostic

| Diagnostic | Spacing 0.0125 | Spacing 0.00625 | Relative change |
| --- | --- | --- | --- |
| 60M baseline raw band norm | 0.514229703 | 0.513898773 | 0.06435% |
| 30M difference/baseline | 0.293007796 | 0.293196482 | 0.06440% |
| 90M difference/baseline | 0.152536561 | 0.152634788 | 0.06440% |

All three pass the unchanged 1% successive-refinement gate. This is the first
passing Simpson refinement, not a rigorous error estimate. It supports a
substantial startup dependence in the specified raw-coefficient band norm:
roughly 29.3% and 15.3% for the two alternate ramps. Those percentages are not
energy fractions, detector-strain errors, or deviations from GR.

## Additional Quadrature Audit

Saved Simpson and trapezoidal estimates over four nested spacings. At the
finest grid, their relative discrepancies for the three diagnostics are
8.54e-10, 9.68e-10, 5.77e-10. The finest trapezoidal baseline is 0.5138987726,
versus 0.5138987713 at the preceding grid. This corroborates numerical stability
on these samples, but the rules share sample values and are not independent
physical evidence. Do not reinterpret close agreement as a rigorous bound.
The earlier planned extra corroborating check remains appropriate before a
settled aggregate result, preferably off-grid quadrature rather than simply
trusting two rules evaluated on the same nodes.

## Artifacts And Reproduction

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_band_refinement.py --level 4
.venv/bin/python scripts/direct_wave_band_intervals.py --level 4
.venv/bin/python scripts/direct_wave_band_rule_audit.py --level 4
```

Immutable directories under `data/derived`:
`direct-wave-band-refinement-l4`, `direct-wave-band-intervals-l4`, and
`direct-wave-band-rule-audit-l4`. Also saved the preceding-grid rule audit in
`direct-wave-band-rule-audit-l3`. Compact spectra, interval contributions,
per-frequency arrays and provenance are retained. Existing directories refuse
overwrite. All executed processes exited zero; no jobs remain running.

## Next Decision

The coarse-grid failure is sufficiently understood to stop treating it as a
physics anomaly. Corroborate the fixed-band integrals with off-grid quadrature,
then test a clearly labeled band-limited inverse transform, including complex
phase convergence and startup differences. Full-waveform claims still require
negative/zero-frequency and bandwidth treatment, observer conventions and an
independent physical comparison. No discovery, observational constraint or
quantum-gravity result has been established; the broad goal remains incomplete.

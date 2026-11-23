# Frozen residual mode audit

Date: 2026-09-26. Previous goal turn: progress (known-GR prediction test).
This batch adds no data or changes to the source fit. It probes three specified
unremoved frequencies on the saved residuals, not new physical mode detections.

Script `scripts/direct_wave_residual_audit.py`; outputs and source hashes in
`data/derived/direct-wave-residual-audit-v1/report.json`.
Uses223(first omitted prograde overtone),retrograde220,and320 poles from the
frozen ten-pole reports, multiplied byMf to match corrected remnant-unit time.
Complex basis exp[-i*omega*(time-5)] evaluated on fixed[-7,5]/(5,15] windows.
Normalize columns before least squares. Fit coefficient(s) only on calibration
residual, hold source model/time/amplitude frozen, predict later interval.
Four diagnostics: each pole separately and their joint three-column fit.
No selection of the best mode as a detection statistic; no noise significance.

Synthetic projection test recovers a known two-mode signal including its
held-out part within1e-12. It tests algebra, not causal QNM excitation or
whether the source residual consists of free modes in this interval.

Commands:

    env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/direct-wave/bin/python -m scripts.direct_wave_residual_audit
    .tools/direct-wave/bin/python -m unittest tests.test_direct_wave_residual_audit

## Representative results

High resolution,dt0.05,end140,taper40; prediction relative norm errors:

| Residual addition | Unscreened source | Screened source |
| --- | --- | --- |
| None | 0.52626 | 0.59155 |
| 223 | 0.52606 | 0.59235 |
| Retrograde220 | 0.55515 | 0.53881 |
| 320 | 0.55888 | 0.73390 |
| Joint | 0.51827 | 0.94218 |

Joint design rank3,condition2.675 (after column normalization). Calibration
residual norm drops to0.62335/0.61886 of baseline, but prediction does not
follow that improvement. Other resolutions/sampling/tapers show the same
qualitative outcome. A calibration fit is not predictive evidence of mode
contamination. Retrograde correction improves one model modestly but leaves
large residual; no tested correction supplies an adequate explanation.

The prediction target norm is0.0836678 of calibration target norm. Baseline
prediction residual norms are0.0440307/0.0494940 of calibration target norm.
These depend on the fixed intervals and sampling; they are not detector SNR,
fractional physical energy, or an event-analysis systematic error estimate.

## Decision

Close the simple omitted-mode explanation within this diagnostic. Do not
grow a dictionary of modes or tune windows until the calibration fits.
The result does not exclude more general time-dependent excitation, tails,
other source trajectories, or nontrivial filtering of the direct signal.
It is still a known-GR approximation failure, not quantum-gravity evidence.

One necessary remaining control before interpreting source mismatch is the
filter's action on the analytic source itself. The current fitting comparison
uses an unfiltered source template against filtered NR, following the release,
with an approximate group-time correction. A rational filter has frequency-
dependent phase and may change an evolving waveform's shape. Next test the
same three-pole operation on a known analytic plunge with controlled boundary
extensions, then ask whether time/complex amplitude alone recovers it over
the same fixed intervals. This is an implementation/model-comparison control,
not a new physical hypothesis or permission to alter published conclusions.
All jobs terminal; no discovery; ultimate goal incomplete.

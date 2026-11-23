# Independent plunge versus cached templates

Date: 2026-09-26. Previous turn: progress (cached spin/provenance audit).
This batch directly compares an independently integrated trajectory with
author arrays at two explicitly labeled, fixed spin values. No event fit.

## Method and execution

`scripts/direct_wave_template_compare.py` verifies archive and member SHA256s
against the previous audit, then uses our published-equation implementation.
Both trajectories originate at r=(r_ISCO+r_plus)/2 with arbitrary observer
time zero and phase zero. Integrate in observer time to[-60,60] using DOP853
(rtol1e-11) and RK45(rtol1e-12),atol=rtol/100,max_step0.25.

Declared calibration interval[-20,10] contains6240 native samples; later
holdout(10,20] contains147. Equal weight per native sample, NOT equal-time
quadrature or detector-noise weighting. Spin values fixed at notebook
0.6725092294422927 and cache-implied0.6717689340006289. Only observer-time
shift optimized, bounds[-20,40], against complex omegaG. Then independent
complex amplitudes for screened/unscreened templates fit on calibration only;
both shift and amplitudes held fixed for holdout. No spin or interval scan.
The holdout excludes fitting time/normalization but is not independent data:
cache-implied spin was inferred using the cached arrays in the earlier audit.

Executed with OPENBLAS_NUM_THREADS=1,OMP_NUM_THREADS=1:

    .tools/direct-wave/bin/python -m scripts.direct_wave_template_compare

Initial invocation failed before output creation due to missing loadmat
import; fixed import and reran successfully. No completed output overwritten.
Report: `data/derived/direct-wave-template-comparison-v1/report.json`.

## Results (DOP853)

| Fixed spin source | Time shift | Calibration frequency RMS | Calibration screened relative norm | Holdout screened relative norm |
| --- | --- | --- | --- | --- |
| Notebook | 15.67864921 | 3.79319e-4 | 1.22592e-3 | 1.48645e-2 |
| Cache-implied | 15.69876198 | 8.50896e-6 | 1.12859e-5 | 2.96464e-3 |

Unscreened relative errors: notebook calibration0.00151249,holdout0.01221283;
cache-implied calibration7.87498e-6,holdout2.68221e-4.
Two integrators agree in these errors to about2e-12 absolute or better.
This is a useful cross-integrator consistency check, not an independent
physical model or independent validation of the shared equations.

## Interpretation and next gate

The cache-implied spin greatly improves agreement with the independent
geodesic solution; it explains much, but not all, of the original mismatch.
Screened late-interval relative error remains0.2965%, compared with1.4865%
for the notebook spin. Neither should be represented as detector mismatch,
confidence interval, or evidence of a GR violation. The screening prefactor
approaches zero and amplifies sensitivity to small frequency differences.

Next inspect source notebook integration precision, differentiated interpolants,
and array export sampling to assess the remaining late error. Compare local
frequency versus radius/retarded time at the cache-implied spin before any NR
fit. A stale spin setting is not by itself a demonstrated error in the event
posterior, and no such claim or external communication is justified.
Keep this provenance investigation bounded: once template conventions and
error scale are understood, return to a controlled NR model-validity test.
All jobs terminal; no discovery; broad goal incomplete.

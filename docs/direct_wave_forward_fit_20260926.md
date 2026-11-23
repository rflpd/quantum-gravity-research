# Consistently filtered source prediction

Date: 2026-09-26. Previous turn: progress (known-source filter control).
This batch removes the filtering mismatch as a confounder in the local test.
Not a detector fit or exact reproduction of the event-specific paper.

## Implementation and verification

`scripts/direct_wave_forward_fit.py` constructs analytic trajectories at each
0305 resolution's spin. `trajectory` gained an optional end argument, default
unchanged60; this run also extends to80. Same three primary poles and units
as the NR filter. Analytic template filtered with validated anti-causal
recurrence, then interpolated with CubicSpline. Translation of the already
filtered function uses time invariance; late boundary choices are controlled.
All evaluations inside the computed domain; no spline extrapolation.

Retained NR targets atdt0.025,end140,taper40 from the previous experiment,
both resolutions. Same corrected-time calibration[-7,5]Mf,prediction(5,15]Mf,
source spin fixed, same time-offset search and complex amplitude only.
No window/mode expansion or residual projection included in this fit.
Template variants: dt.025/end60/taper5;dt.0125/end60/taper5;
dt.0125/end80/taper5;dt.0125/end80/taper10.

Cross-implementation synthetic gate: FFT-filtered analytic injection sampled
atdt.00625 versus time-domain-filtered template atdt.0125,end80,taper5.
Injected time shift15 and amplitude0.7+0.3i. Recovered shifts14.9999182 and
14.9998909 for unscreened/screened. Prediction relative errors1.4202e-5 and
8.0810e-5 (below0.01%). Both pass the predeclared gate of error<0.001 and
shift error<0.01. This is numerical pipeline recovery, not independent physics.
All seven existing geodesic/filter/fitting/projection tests pass after the
trajectory signature change. No completed output overwritten.

Commands with OPENBLAS_NUM_THREADS=1,OMP_NUM_THREADS=1:

    .tools/direct-wave/bin/python -m scripts.direct_wave_forward_fit
    .tools/direct-wave/bin/python -m unittest tests.test_direct_wave_plunge tests.test_direct_wave_time_control tests.test_direct_wave_nr_prediction tests.test_direct_wave_residual_audit

## Known-GR results

Full report and input hashes:
`data/derived/direct-wave-forward-fit-v1/report.json`.

| Source model | Calibration relative norm | Prediction relative norm |
| --- | --- | --- |
| Unscreened | 0.04371-0.04377 | 0.81709-0.82358 |
| Screened | 0.13114-0.13119 | 0.54392-0.54877 |

Ranges cover template numerical variants and both NR resolutions, not
statistical uncertainty. Extending template end60->80 changes unscreened
prediction error~0.00087 absolute, screened~1e-8. Sampling/taper effects
are small compared with the residual; not a formal continuum proof.
Consistent filtering changes the model ranking and errors: it does not rescue
the later prediction. The earlier unfiltered-template metrics must remain
separate and must not be treated as evidence of a physical anomaly.

## Decision and next direction

The restricted ISCO-energy, equatorial, point-particle source approximation
does not predict this frozen0305 later interval well, even with consistently
filtered templates and successful injection recovery. This narrows the
conclusion to this approximation/setup. It does not invalidate GR, the entire
direct-wave framework, or the observed-event result. The strong-gravity
binary waveform contains source history not represented by a fixed ISCO
plunge; that is a possible limitation, not a demonstrated residual explanation.

Close this fixed-model route as a new-physics candidate. Preserve it as a
negative control and implementation baseline. Further numerical sweeps,
extra poles,window tuning or proceeding directly to high-spin fits would
not turn the residual into evidence for quantum gravity.

Before another fit, select a physically justified source alternative from
primary literature (e.g. comparable-mass/EOB dynamics) with source parameters
constrained independently of the prediction interval. Audit whether it makes
a distinct testable prediction and whether requisite data/code are available.
If not, stop this direct-wave branch rather than invent free correction terms.
Do not rerun expensive real-event inference on the present evidence.
All jobs terminal; no discovery; ultimate goal remains incomplete.

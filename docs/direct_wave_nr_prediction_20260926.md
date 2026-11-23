# Fixed-window known-GR prediction test

Date: 2026-09-26. Previous turn: progress (numerical provenance gate).
Executed the prespecified independent model-validity experiment, not a paper
reproduction or test of GR. Target0305 is a known-GR numerical waveform.

## Method

`scripts/direct_wave_nr_prediction.py` uses0305Lev6/Lev5 decoded inputs with
SHA256 verification and each level's frozen mass/spin/first-three22 poles.
CubicSpline to native dt0.05 or0.025; fixed start-1000,padding819.2.
Boundary configurations end140/taper40 and end100/taper20. Filter is the
same positive-forward convention previously independently checked, using
only220/221/222 primary poles. Coordinate shown for analysis is

    corrected_time = (native_time - full_norm_peak + filter_shift)/Mf

with filter_shift=sum[-2 Im(pole)/abs(pole)^2] in native units. No constant
phase correction is required because fitted complex amplitude absorbs it.
Do not infer that this low-frequency group-delay convention removes every
possible filtering distortion.

Calibration[-7,5]Mf; prediction(5,15]Mf. Equal time-sample weights, no detector
noise model. For each screened/unscreened model independently, fit only time
origin and complex amplitude to calibration. Time bounds[-30,40],71-point
coarse search then bounded refinement around best point. All minima interior.
Spin fixed to each simulation's metadata. Predict later interval without
refitting. Save target/model NPZ snippets and parameter/input-hash report in
`data/derived/direct-wave-nr-prediction-v1/`.

## Results

| Model | Calibration relative norm range | Prediction relative norm range |
| --- | --- | --- |
| Unscreened | 0.08422-0.08500 | 0.52436-0.52824 |
| Screened | 0.16384-0.16428 | 0.58503-0.59158 |

Ranges cover both resolutions and all three numerical configurations, not
statistical intervals. For higher resolution atdt0.05,end140,taper40:
unscreened offset22.63339, screened13.92503; prediction errors0.52626/0.59155.
Halving dt changes prediction errors about0.0019 absolute, primarily with
slightly changed window sampling. Late-boundary change is much smaller.
Both model residuals remain large under these tested changes.

New synthetic test recovers injected shift15 and complex amplitude0.7+0.3i
for both models, verifying fit plumbing rather than the physical approximation.
Run alongside geodesic and time-filter tests. Six tests pass in total.

Commands used with OPENBLAS_NUM_THREADS=1,OMP_NUM_THREADS=1:

    .tools/direct-wave/bin/python -m scripts.direct_wave_nr_prediction
    .tools/direct-wave/bin/python -m unittest tests.test_direct_wave_nr_prediction tests.test_direct_wave_plunge tests.test_direct_wave_time_control

## Interpretation and next action

Neither restricted ISCO-plunge approximation adequately predicts this later
filtered0305 interval under the declared setup. Screening does not improve
these metrics. This is a negative model-transfer result, not a GR failure or
refutation of the event-specific result in the paper. Waveform/source history,
peak convention,mode content and filter action differ from that analysis.
The large fractional late error need not imply a large event likelihood effect:
late strain is weaker, and these norms are not noise-weighted.

Do not shift windows or add arbitrary parameters to obtain a better-looking
fit. Next inspect the frozen residual's mode content and original/filtered
waveform amplitudes, to distinguish surviving QNM contamination from failure
of the restricted source trajectory. An additional pole is a sensitivity test,
not permission to optimize mode selection. Before any expanded fitting, define
an independently justified source alternative and falsifiable prediction.
Do not proceed to the high-spin case as evidence for quantum gravity.
All jobs terminal; no discovery; ultimate goal incomplete.

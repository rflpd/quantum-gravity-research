# Clock Response Qualification

The preceding cleanup-verification turn added no physics evidence. This batch
rechecks primary methods and tests a failure mode of the frozen alpha null.

## Primary Evidence

[Filzinger et al., 2301.03433v1](https://arxiv.org/pdf/2301.03433v1), page 3,
limits its search to 0.005 Hz because faster variations are not fully tracked
by the atomic servos; shared cavity stabilization can reject the signal.
This describes historical measurements, not a measured transfer function for
our 2023 release. A 1 s stored grid does not establish atomic sensitivity to
0.5 Hz. The older cavity pilot's 0.01 Hz must not be inherited by this search.

[Tofful et al., Metrologia 61 (2024) 045001](https://eprintspublications.npl.co.uk/10218/1/eid10218.pdf),
pages 4 and 8, describes NPL E3 feedback using typically four probes on each
side, integral and double-integral gains, and removal of the first 15 minutes
after lock acquisition. That exclusion is not a fitted servo time constant.
These details alone do not specify the 2023 ratio response, its Sr component,
or a calibrated frequency band. Both PDFs were read on 2026-09-25.

## Synthetic Control

`scripts/clock_response_controls.py` uses explicitly hypothetical first-order
filters with time constants 30 and 100 seconds. They are NOT inferred from
either paper. Frequencies 0.0001, 0.001 and 0.005 Hz are diagnostic points,
not a chosen discovery band. A common alpha injection fails the naive null
when the filters differ; response-aware cancellation passes. A single-site
injection remains in the corrected null. Receipts are in
`data/derived/clock-response-controls-v1/checks.json`.

For complex amplitudes, write y_j=k_j H_j a+n_j. A forward null is

    H_P y_N/k_N - H_N y_P/k_P.

It avoids explicit deconvolution but still needs its propagated noise covariance.
A small null does not prove detection. A general ratio response may involve
separate transition and cavity transfer paths, not just a single-pole filter.
These controls check algebra, not false-positive rates or real sensitivity.

## Next Executable Batch

Keep physical inference conditional until the exact response is calibrated.
At the fixed diagnostic frequency 0.0001 Hz, use the actual selected timestamp
masks for synthetic injections only. Fit common complex alpha amplitude jointly
with separate site offsets and slopes using forward responses; compare against
independent site sinusoids. Test unity and deliberately mismatched responses,
single-site contamination, and white versus correlated colored noise. Record
recovery and empirical false-positive behavior, not an astronomical limit.
Do not choose a frequency from measured peaks or assume that going slower proves
unit response. Prespecify the measured-data training/validation split and noise
model before reading amplitudes. This gate does not close the clock route and
does not establish new physics or satisfy the ultimate research goal.

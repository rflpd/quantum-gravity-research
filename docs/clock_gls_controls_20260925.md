# Covariance-Aware Clock Controls

Previous masked-noise batch was progress: it falsified white-noise significance
under a stated correlated-noise alternative. This batch implements exact
innovations whitening for that hypothetical stationary two-site OU covariance.
It does not estimate real clock noise or instrument response.

## Reproduction

Run `OPENBLAS_NUM_THREADS=4 .venv/bin/python scripts/clock_gls_controls.py`.
Immutable output: `data/derived/clock-gls-controls-v1/checks.json`.
Tests: `.venv/bin/python -m unittest discover -s tests -p test_clock_gls_controls.py`.
The test compares whitening to an explicitly constructed dense covariance,
including simultaneous cross-site timestamps, and checks generalized least
squares coefficients against a separate dense linear solve. Passed.

Use the same 1895/4567 thinned timestamps and fixed 0.0001 Hz as the previous
batch. Two site states have unit stationary variance, correlation 0.5 and true
OU time constant 3000 seconds. Response time constants 30/100 seconds remain
hypothetical. No measured amplitudes parsed. Offsets and slopes are separate
per site and removed in whitened coordinates, not by ordinary detrending.

Two common sinusoid columns test detection; two additional independent-site
columns test incompatibility. Each statistic uses its analytic chi-square(2)
95th percentile under the fully known Gaussian covariance, not an empirically
tuned threshold. Two seeds provide independent 1024-trial evaluation ensembles.
Noise realizations are deliberately reused between covariance assumptions and
signal cases for paired comparisons; those cases are not independent trials.
Wilson 95% intervals for every reported rate are saved in the receipt.

## Results

For correctly specified covariance (3000 seconds):

| Quantity | Seed 20260926 | Seed 20260927 |
| --- | ---: | ---: |
| Noise-only detections | 57/1024 (5.57%) | 47/1024 (4.59%) |
| Common signal detections | 1022/1024 | 1020/1024 |
| Common signal detected and not incompatible | 974/1024 | 986/1024 |
| NPL-only detected and not incompatible | 136/1024 (13.28%) | 147/1024 (14.36%) |

Common injection has matched signal-to-noise norm 5, arbitrary amplitude units;
NPL-only injection keeps the same physical amplitude, NOT the same SNR.
Results therefore are not equal-power comparisons between hypotheses.
With deliberately wrong assumed time constant 1000 seconds, noise-only
detections are 48/1024 and 39/1024; NPL-only false acceptance is 128/1024 and
132/1024. This one mismatch does not establish robustness to general covariance
errors, drifts, nonstationarity, non-Gaussian tails or estimated parameters.

## Changed Decision

Reject "detected plus failure to reject cross-site inconsistency" as a sufficient
discovery rule. Lack of incompatibility is not positive evidence for common
physics. This is the key new inference result, not a discovery in measured data.
Known-covariance GLS fixes the demonstrated noise misspecification problem but
does not alone solve attribution. Do not retune the current cut until this
single-site example passes: that would hide an inference failure.

Next specify a two-site predictive comparison before any candidate scan: fit
on one site's training portion and predict the other site's held-out response,
then reverse roles, explicitly propagating cross-site noise and parameter
uncertainty. Compare common-alpha against each single-site alternative, not
just against zero. Test power and single-site acceptance over stated amplitudes
and phases on independent seeds. This qualification remains conditional on
response and noise; it is not a quantum-gravity theory or a physical limit.
Once this attribution check is qualified, freeze the actual measured-data
training/validation split and restrict initial amplitude access to noise-model
qualification, without choosing signal frequencies from peaks.

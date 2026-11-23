# Masked Clock Injection Diagnostic

Previous response-control batch was progress. This batch tests fixed-frequency
recovery and noise-only behavior on real timestamps, without observed amplitudes.
Run: `OPENBLAS_NUM_THREADS=4 .venv/bin/python scripts/clock_mask_injections.py`.
Receipt: `data/derived/clock-mask-injections-v1/checks.json` (immutable output).

## Scope

Archive SHA256 matches acquisition receipt. Only time/flag columns are parsed.
Choose first valid published timestamp in each 600-second bin anchored at MJD
60000: 1895 NPL and 4567 PTB samples. No averaging or nearest-second snapping.
This thinned mask retains broad coverage but discards within-bin structure;
it does not qualify the full-data likelihood. Diagnostic frequency fixed at
0.0001 Hz before amplitudes, hypothetical response times 30/100 seconds.
Each site has a separate offset and slope projected out. Noise units arbitrary.

## Results

- Injected complex amplitude (0.8, 0.6) recovered within floating-point error
  with matched responses. Fitting unity response instead gives (0.82891, 0.55641).
- A noiseless single-site injection leaves 76.27% of its projected energy
  unexplained by the common-alpha fit. Separate site fits recover the injections.
- Seed 20260925, 1024 trials per noise model. Nominal chi-square(2) 95% threshold
  is 5.99146 for unit independent white noise: 38/1024 exceedances (3.71%).
- Hypothetical stationary OU noise has 3000-second correlation time and equal
  common/site-independent variance, total unit marginal variance. With the same
  white-noise threshold, 245/1024 exceed (23.93%). This is model misspecification,
  not evidence that the actual clocks have this noise or an anomalous signal.
- First 512 noise realizations calibrate a 95th percentile, remaining 512 test it.
  White case: 43/512 (8.40%) exceed; OU case: 29/512 (5.66%) exceed. Training
  thresholds 5.15978 and 12.41787 respectively. Do not call these reliably
  calibrated tails, especially the white empirical calibration. This split is
  across synthetic realizations, NOT a measured-data chronological holdout.

Independent controls in `tests/test_clock_mask_injections.py` compare projected
against joint nuisance fitting, and simulate OU covariance against its exact
irregular-time exponential covariance. Neither is an independent physics review.

## Decision

Reject naive white-noise significance for a correlated-noise search. Keep the
preselected channel pair; no peak selection, physical limit, or discovery claim.
Next use the stated OU covariance directly in generalized least squares on this
same diagnostic mask, compare to independent site sinusoid fits, and evaluate
separate calibration/test ensembles with uncertainty intervals. Include injected
signal power, single-site false acceptance, and covariance misspecification.
Do not keep tuning thresholds to one random seed. This is a bounded test of
inference reliability; measured-noise qualification and instrument response
remain prerequisites for physical interpretation.

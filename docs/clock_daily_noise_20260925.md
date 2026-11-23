# NPL Daily Training Dispersion Audit

Previous noise-profile batch was progress: a stationary model did not reproduce
the observed training half-variance contrast. This audit retains the identical
930 NPL training points, split only by original published daily file membership.
No deletion, clipping, optimized change point, spectral fit or late-value access.

## Reproducibility

Run `OPENBLAS_NUM_THREADS=4 .venv/bin/python scripts/clock_daily_noise.py`.
Receipt: `data/derived/clock-daily-noise-v1/checks.json`. Archive and normalized
training-value hashes match earlier receipts; daily member names and CRCs,
counts, gaps, means, robust scatter, standard deviations and maximum deviations
are retained. `tests/test_clock_daily_noise.py` verifies the variance identity
on an independent fixture; passed. The reader's prior boundary tests still apply.

## Daily Results

Scatter units are 1e-16 fractional comparator fluctuation. These are descriptive
estimates with unequal, sometimes very small counts and correlated observations.

| Published date | Count | Standard deviation | Scaled MAD |
| --- | ---: | ---: | ---: |
| 2023-03-13 | 70 | 8.26 | 7.69 |
| 2023-03-14 | 85 | 7.75 | 6.31 |
| 2023-03-15 | 4 | 6.62 | 3.66 |
| 2023-03-16 | 71 | 6.48 | 6.71 |
| 2023-03-17 | 134 | 6.91 | 7.14 |
| 2023-03-18 | 142 | 5.32 | 5.22 |
| 2023-03-19 | 139 | 5.86 | 6.62 |
| 2023-03-20 | 128 | 6.46 | 5.96 |
| 2023-03-21 | 127 | 6.19 | 6.40 |
| 2023-03-22 | 30 | 6.10 | 7.45 |

The exact within/between-group sum-of-squares identity assigns only 0.2915%
of total variation to differing daily means. Almost all variation is within
days; simply adding daily mean offsets will not explain the changing scatter.
Higher March13 scatter appears in both MAD and standard deviation compared
with March18. This does not prove an instrumental change or rule out every
outlier contribution. March15 has only four selected samples: no reliable daily
scale should be inferred from that day in isolation. March22 has a selected
gap about23638s; gaps and unequal operating coverage matter.

## Operational Evidence

The NPL pair's local YAML contains nominal frequencies/scales and a gravitational
correction, but no dated servo, interrogation or noise-state change log.
The [campaign paper, section II](https://arxiv.org/html/2604.27963v1) reports
excess daily scatter across comparisons and discusses changing conditions and
daily corrections as possible contributors. It does not establish the cause
of this particular within-day scatter difference. Its daily mean uncertainty
inflation is not a calibrated time-series covariance for our selected points.
No specific matching NPL intervention was identified in these inspected sources;
this is not proof that no such record exists. Paper inspected 2026-09-25.

## Decision

Retain all measurements. Do not label this as black-hole activity, varying alpha
or new physics. The next bounded qualification should test a daily heterogeneous
noise model against a common-scale model, using original day boundaries and
explicit regularization for low-count days. Validate on a predetermined split
WITHIN training; propagate scale-estimation uncertainty instead of treating
estimated daily scales as exact. Such a model is phenomenological until its
operation/calibration assumptions are justified. Do not add daily offsets as
the sole repair, use the four-point day as a free precise variance estimate,
or open the final late holdout to select noise complexity. If this model cannot
predict training validation scatter, record that failure before signal inference.

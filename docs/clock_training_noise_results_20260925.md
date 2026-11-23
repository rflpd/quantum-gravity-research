# First Real Clock Training Noise Summaries

Previous union-null batch was progress and froze the amplitude-access protocol.
This batch executes it. These are real measured training summaries, NOT a
signal fit, calibrated sensitivity, anomaly significance or new physics.

## Provenance And Boundary

`scripts/clock_training_noise.py` rechecks archive integrity, reconstructs the
previous deterministic masks, and converts only the selected early comparator
values. Counts exactly match the frozen 930 NPL and 2027 PTB samples. Late
measurement values remain unconverted. Systematic-uncertainty columns are not
used as white-noise errors. Normalization uses the frozen Decimal comparator
scales before conversion to float. The training receipt stores archive, script,
protocol, contract, selected timestamp and normalized-value SHA256 hashes:
`data/derived/clock-training-noise-v1/checks.json`.

Initial five-field assumption failed before the first amplitude conversion.
NPL rows have seven fields, PTB five. The protocol amendment records this;
channel-specific widths are now enforced on every row. No selection or split
changed. Tests verify selected-value normalization, rejection of invalid selected
values, nonconversion of invalid unselected/late values, strict field widths,
and structure-function pair counting against a linear fixture.

## Measurements

All scatter values below are dimensionless fractional comparator fluctuations.
They are NOT delta(alpha)/alpha estimates.

| Quantity | NPL E3/Sr | PTB E2/E3 |
| --- | ---: | ---: |
| Selected training count | 930 | 2027 |
| First/last MJD | 60016.515451 / 60025.479167 | 59999 / 60025 |
| Standard deviation | 6.4973e-16 | 1.6156e-15 |
| Scaled MAD | 6.5906e-16 | 1.5772e-15 |
| Fitted slope per day | -1.6489e-18 | -3.6522e-18 |
| First training-half standard deviation | 7.2808e-16 | 1.6033e-15 |
| Second training-half standard deviation | 5.9458e-16 | 1.6263e-15 |

The two sites cover different elapsed training intervals, not equal concurrent
exposures. First/second halves are temporal divisions with unequal sample counts.
Linear detrending changes total dispersion negligibly. No significance is
assigned to the slopes or variance changes; correlated samples and changing
coverage invalidate a naive independent-sample interpretation.

Squared-difference structure functions over fixed 600-28800-second lag windows
range from 8.08e-31 to 8.48e-31 (NPL) and 4.81e-30 to 5.16e-30 (PTB).
These are fairly flat over the sampled lags, consistent with but not proving
white-dominated noise at this thinned cadence. There is no information here
about correlations shorter than the sampling interval or the clock transfer
function. Correlated pair products do not provide independent error estimates.
Full lag counts and raw/detrended values are in the receipt; no clipping occurred.

## Changed Next Action

The equal-variance synthetic examples cannot be carried over as a real-data
power forecast: PTB's measured scatter is about 2.49 times NPL's. NPL halves
differ by about 22% in standard deviation (first relative to second); PTB by
about 1.4%. That warrants a stationarity check before a fixed-covariance claim.

Proceed only with the previously allowed TRAINING white-plus-OU phenomenological
fit, with separate site scales and profiled offset/slope. Compare against the
white-only boundary; report likelihood/parameter uncertainty and identifiability,
not a discovery p-value. Use fixed per-site half divisions already examined to
check whether one stationary scale is adequate, with covariance-aware simulation
rather than independent-pair error bars. Do not add a signal sinusoid, adjust
frequency, open the late holdout, or enlarge the noise model to favor a candidate.
Cross-site noise covariance remains unestimated; the synthetic 0.5 correlation
is not an empirical value and must not be imported into physical inference.

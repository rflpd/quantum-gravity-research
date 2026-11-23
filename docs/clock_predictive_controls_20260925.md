# Cross-Site Predictive Controls

Previous GLS batch made progress by exposing a false attribution rule. This
batch tests a different rule; it does not silently replace the old evidence.

## Design And Reproduction

`OPENBLAS_NUM_THREADS=4 .venv/bin/python scripts/clock_predictive_controls.py`
writes `data/derived/clock-predictive-controls-v1/checks.json`. Tests in
`tests/test_clock_predictive_controls.py` passed: OU precision agrees with dense
inversion, compressed covariance agrees with a full-vector Monte Carlo fixture,
and predictive scores agree with SciPy Gaussian log densities.

Use unchanged hypothetical response and covariance from preceding batch, fixed
0.0001 Hz and first-valid-per-600s timestamps. Split at the midpoint of common
elapsed coverage, 2201767.488 seconds since MJD60000, selected without amplitudes.
Groups NPL early/late and PTB early/late contain 930/965/2027/2540 samples. Each
group fits its own sinusoid, offset and slope using only its own samples.
Analytic local OU precision avoids using held-out samples in a training fit.
Contract the full cross-group covariance into eight amplitude coefficients.
This is an exact Gaussian distribution for these particular local estimators,
not a claim they retain all information in the full time streams.

For source estimate s and held-out target estimate t, the common prediction
uses mean s and covariance Vtt+Vss-Vts-Vst; the source-only prediction uses mean
zero and covariance Vtt. This corresponds to integrating unrestricted source
amplitude with a flat prior in this linear Gaussian coefficient model. It is
a conditional predictive comparison, not a proper-prior global Bayes factor.
Both directions (NPL early -> PTB late and PTB early -> NPL late) must prefer
the common prediction, log-density difference >0. This is a diagnostic cutoff,
not a calibrated discovery threshold. No observation amplitudes are accessed.

Two independent seeds, 4096 Gaussian coefficient draws each, three phases
(0, pi/4, pi/2), common compressed SNR 0/3/5/10. Within a seed cases share noise
draws for paired comparison; phase/case repetitions are not independent trials.
Single-site injections use the corresponding common case's physical amplitude,
not equal SNR. Wilson intervals and the full covariance are retained.

## Observed Synthetic Acceptance Ranges

Ranges across phases/seeds, not confidence intervals:

| Common-reference SNR | Common | NPL-only | PTB-only |
| --- | ---: | ---: | ---: |
| 0 | 2.34-2.37% | same null | same null |
| 3 | 23.78-24.54% | 2.56-3.08% | 8.74-9.84% |
| 5 | 58.20-59.99% | 2.81-3.20% | 13.38-13.89% |
| 10 | 93.68-94.73% | 1.34-1.81% | 5.96-6.79% |

The prediction rule still admits substantial single-site contamination. The
unequal observation counts and coefficient uncertainties mean exchanging site
labels is not a symmetry. Do not report the low NPL-only error while omitting
PTB-only, or directly compare power to the preceding full-series SNR definition.

## Decision And Next Action

Do not adopt this positive-score rule for attribution. Merely changing the
score or cutoff is not enough. Next test an intersection-union construction:
in the joint covariance-aware independent-site sinusoid model, test each
single-site-only hypothesis against the full two-site alternative, profiling
the permitted site's sinusoid and all offsets/slopes. Require rejection of
BOTH single-site-only hypotheses. With known Gaussian covariance each added
site contributes two coefficients; controlling each component test at 5%
controls the union of single-site nulls at no more than 5%, without assuming
test independence. Verify this algebra and power across amplitudes/phases;
separately check compatibility with the predicted alpha amplitude and phase.
That bound does not cover two-site instrumental signals, uncertain covariance,
frequency searches or unknown response. A qualified diagnostic still cannot
be called new physics. After this bounded construction, freeze real-data noise
training and holdout rules before further synthetic model elaboration.

# Daily Noise Predictive Comparison

The previous daily audit was progress. This batch tests whether regularized
daily variance actually improves prediction within the already inspected NPL
training set. It does not constitute blind validation: prior summaries used all
these training values. The final late holdout remains unopened.

## Fixed Comparison

Original daily files define groups. Each day's selected training span is divided
at its timestamp midpoint, with the earlier part fitting and the later part
checking predictions. Totals are 476 fitting and 454 checking samples. Splits
do not use amplitudes. The four-point day contributes two to each side.

Two conditional iid Gaussian models both allow daily means. One shares a
variance across days; the other has a variance per day. Proper conjugate priors
regularize both mean and variance: in units of 1e-15 fractional comparator,
mu|variance ~ Normal(0, variance/0.01), variance ~ InverseGamma(3,2).
This prior choice is part of a retrospective diagnostic, not a pristine prior
chosen before all data access. No tuning of these parameters was performed in
this run. Mean and variance uncertainty are integrated analytically. Prediction
uses the joint conditional density, not a product of marginal Student-t scores
which would ignore shared parameter uncertainty. Prior sensitivity and temporal
correlation remain limitations.

## Results

- Shared variance joint predictive log density: -442.41386.
- Daily variances: -443.05549. Difference daily minus shared: -0.64163.
- Outside marginal 95% predictive intervals: shared 16/454 (3.52%), daily
  14/454 (3.08%). These counts are correlated and not a binomial calibration test.

The daily model does not improve this score. This modest difference is not a
decisive model-selection result, nor proof of stationary noise. Wider intervals
can reduce out-of-interval counts without improving predictive density. There
is no justification here for adding daily variance parameters to a discovery
likelihood. Preserve the earlier stationarity failure: this check did not undo it.

Reproduce with `OPENBLAS_NUM_THREADS=4 .venv/bin/python scripts/clock_daily_predictive.py`.
Receipt `data/derived/clock-daily-predictive-v1/checks.json` includes priors,
member-specific split boundaries, counts, intervals and hashes. All normalized
values reproduce the original training receipt. Two tests in
`tests/test_clock_daily_predictive.py` passed, including independent SciPy
multivariate-t evaluation of the joint predictive density and sparse-data checks.

## Decision And Bounded Next Step

Stop elaborating daily noise models on these same training summaries. Neither
stationarity nor response is qualified for physical significance. The next
useful data product can be a strictly DESCRIPTIVE instrumental sinusoid fit at
the already fixed 0.0001 Hz, separately per site on early training only, with
offset/slope and explicit sensitivity to the two stated noise assumptions.
Preserve phase relative to MJD60000. Do not scan frequencies, rank peaks, use a
discovery p-value, convert amplitudes into a coupling, or open the late holdout.
Report coefficient estimates as model-conditional diagnostics, including whether
the result changes under the noise assumptions. This does not relax the gates
for physical inference: response, noise validation and independent evidence
remain required. Freeze the exact diagnostic contract before executing it.

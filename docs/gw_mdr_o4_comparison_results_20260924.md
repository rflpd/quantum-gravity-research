# O4a Alpha-Zero Result: No Deviation

## Conditional Results

Units below are A0/(1e-21 peV^2). These are central posterior credible
intervals, not confidence intervals from a calibrated discovery statistic.

| Events | q05 | Median | q95 | P(A0<0) |
| --- | ---: | ---: | ---: | ---: |
| Old 43 | -1.634275 | -0.626444 | 0.407025 | 0.840923 |
| New 40 | -0.881660 | 0.036229 | 0.901002 | 0.471013 |
| Cumulative 83 | -0.956193 | -0.210741 | 0.421912 | 0.716354 |

All three intervals contain zero. The new-event median is near zero; the
cumulative interval is narrower by a factor 1.481 relative to the old one.
There is no candidate alpha-zero deviation here. Interval overlap alone is
not a quantitative period-tension test, and none is claimed.

## Verification

The calculation followed `gw_mdr_o4_comparison_scope_20260924.md`, written
before evaluating the new density values, with membership fixed in the
previous batch. Old results match our earlier baseline exactly. Cumulative
results meet the frozen Table 5 reproduction tolerances. The CDF does not
round exactly to the printed 71.7%, but differs by only 0.0646 percentage
points, below the frozen 0.5 percentage-point tolerance. No tolerance was
adjusted and no attempt was made to force printed-digit agreement.

All 83 member hashes and normalization diagnostics are recorded. Maximum
integral error is 0.000208175. Maximum quantile change on midpoint refinement
is 3.91e-8; maximum CDF change is 2.87e-9. All product endpoint/peak tests
passed. Analytic Gaussian quantile error is 9.37e-8; permutation and individual
normalization controls passed. No density floors or extrapolation were used.
The second execution passed exact JSON replay. Both runs completed; no batch
process remains running.

The scope document records primary-source calibration, prior and cosmology
evidence. This is a released-KDE reproduction and comparison, not an
independent strain analysis or an audit of upstream correction weights.
Shared modeling errors remain possible. No graviton-mass inference, exponent
search, p-value or Bayes factor was calculated.

## Artifacts and Continuation

- Script: `scripts/gw_mdr_o4_comparison.py`.
- Artifact: `data/derived/gw-mdr-o4-v1/comparison.json`.
- Replay: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_mdr_o4_comparison.py --check`.
- No new retained source bytes; cumulative total 4,036,657,091.

Close this alpha-zero discovery screen absent a specific new falsifiable
prediction or systematic concern. Do not scan other exponents just to obtain
a nonzero interval. Next select an observable with a concrete competing
prediction and a plausible independently testable signal; review existing
closed-branch records first. Any new candidate needs a sensitivity estimate,
source availability check and an independent-validation route before compute.
The overarching quantum-gravity goal is unresolved; this result is a useful
null check, not progress in constructing a unifying theory itself.

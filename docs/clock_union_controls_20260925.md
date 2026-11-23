# Union-of-Single-Site Null Control

Previous predictive-score batch was progress: it showed site-dependent false
attribution. This batch replaces the acceptance rule with an explicit test of
the union of the two single-site hypotheses, under known Gaussian covariance.

## Construction

Compress the previous eight local half-series estimates into four stationary
site coefficients using GLS, retaining cross-site covariance V. This conditions
on constant amplitude and phase across halves, and retains only the information
in those local estimates, not necessarily all information in the raw series.

For each site's coefficient pair b_j, use Q_j = b_j^T V_jj^-1 b_j. This equals
the profile likelihood-ratio statistic for zero signal at that site with the
other site's mean unrestricted. Use the MARGINAL block V_jj, not the conditional
covariance. Both Q values must exceed chi-square(2)'s 95th percentile.

Under either single-site null, at least one site truly has zero coefficients.
The probability both tests pass is no greater than the probability that site's
test passes, 5%. No independence between the tests is needed. This analytic
statement assumes known, correct Gaussian covariance and one fixed frequency.
A separate compatibility test of b_N-b_P can only reduce acceptance; passing
compatibility does not establish alpha variation or rule out two-site artifacts.

## Numerical Evidence

`scripts/clock_union_controls.py` stores results in
`data/derived/clock-union-controls-v1/checks.json`. It reads the previous exact
compressed covariance; no measured amplitudes. Independent test
`tests/test_clock_union_controls.py` verifies the marginal statistic against
explicit nuisance-profiled likelihood fits and proves computational invariance
of the absent-site statistic to a large shift at the other site. Passed.

Two seeds with 16384 trials each; phases 0, pi/4, pi/2; common-reference SNR
0, 3, 5, 10, 30. Case/phase draws within a seed are reused, not independent.
Single-site controls use the same amplitude as each common-reference case,
not equal SNR. Ranges across seeds/phases for requiring both site tests:

| Reference SNR | Common acceptance | NPL-only | PTB-only |
| --- | ---: | ---: | ---: |
| 0 | 0.23-0.35% | same null | same null |
| 3 | 10.91-11.60% | 0.87-1.28% | 2.75-3.12% |
| 5 | 50.07-51.21% | 2.37-2.82% | 4.63-5.02% |
| 10 | 98.75-99.08% | 4.91-5.21% | 4.89-5.16% |
| 30 | 100% | 4.98-5.24% | 4.89-5.16% |

Finite Monte Carlo fractions may exceed 5%; Wilson intervals are retained.
The analytic bound concerns the population rate, not every random sample.
The receipt also records acceptance after the compatibility filter.

## Decision

This is a qualified CONDITIONAL single-frequency attribution diagnostic, not
a discovery threshold. A 5% component level is an exploratory setting, not
adequate evidence for new physics. Unknown response, estimated/misspecified
noise, nonstationarity, multiple frequencies, and shared instrumental signals
remain outside the proof. No known-physics result is claimed as a discovery.
Stop adding synthetic acceptance rules for now. Proceed under the frozen
[training noise protocol](clock_training_noise_protocol_20260925.md).

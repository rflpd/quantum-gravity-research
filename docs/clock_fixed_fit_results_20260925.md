# Fixed-Frequency Instrumental Fit Results

The preceding predictive-noise batch was progress and did not justify extra
daily noise complexity. The exact contract was written before this fit in
`docs/clock_fixed_fit_contract_20260925.md`; its hash is in the new receipt.

## Actual Training Fit

Frequency remains exactly 0.0001 Hz (10000-second period), chosen before the
training amplitude inspection. Separately fit offset, slope, cosine and sine
on the same 930 NPL / 2027 PTB early samples. No frequency scan, noise retuning,
transfer correction, alpha conversion, late-value conversion or joint-site fit.

White-boundary results, units 1e-17 fractional comparator:

| Site | Cosine coefficient | Conditional standard error | Sine coefficient | Conditional standard error |
| --- | ---: | ---: | ---: | ---: |
| NPL | -1.263 | 3.031 | -5.434 | 2.993 |
| PTB | +0.272 | 5.070 | -5.195 | 5.076 |

These errors assume the frozen stationary covariance is exactly correct. They
are NOT calibrated confidence intervals, especially given the NPL stationarity
warning. Full offset/slope/sinusoid covariance, amplitude and phase are retained
for every model. Phase at low amplitude is not a reliable physical diagnostic.

Across four NPL grid cases, cosine ranges -1.263 to -1.171 and sine -5.470 to
-5.422 in the same units. Across six PTB cases (including the white boundary),
cosine ranges +0.204 to +0.341 and sine -5.195 to -5.108. Those small shifts
show sensitivity to this particular finite noise grid, not robustness to all
unmodeled effects. This family omits the known possible nonstationarity.

No compelling fitted component emerges relative even to these conditional
errors. The same-sign sine estimates do not establish a common-alpha signal;
the sourced opposite-sign response additionally requires calibrated transfer
functions, and the coefficients are weak. Do not assign a discovery p-value
or turn this into an upper bound on alpha or dark matter. This result is not
evidence against a quantum-gravity theory.

## Verification

`scripts/clock_fixed_fit.py` rechecks archive and selected-value hashes against
the original training receipt. `data/derived/clock-fixed-fit-v1/checks.json`
records the frozen contract/noise-profile hashes, model inputs, coefficients
and full conditional covariances. `tests/test_clock_fixed_fit.py` passes both
noiseless nuisance-plus-sinusoid recovery and comparison of noisy coefficients
and covariance with independent dense GLS calculations.

## Decision And Next Research Action

Do not promote this fixed-frequency pilot to a candidate or spend the final
holdout on it. Preserve it as a descriptive negative result, not a statistically
qualified exclusion. Stop adjusting this frequency or local noise complexity.

The limiting research question is now acquisition/response provenance, not
another algebraic control: can the exact 2023 clock-ratio processing, servo and
counter response be established from release-linked methods/code? Conduct one
bounded source audit of the campaign release and author references for these
specific missing items. Record exact source/version matches and unresolved
items; related 2025 software and older clock settings are not substitutes.
If that cannot qualify this route, keep the release as a conditional-methods
dataset and prioritize an existing published search dataset with documented
response and noise. Do not launch another unbounded toy-model iteration or
declare the ultimate goal achieved. No physics discovery has been established.

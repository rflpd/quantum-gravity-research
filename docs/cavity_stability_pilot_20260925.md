# Cavity stability diagnostic

Previous batch acquired numerical data. This batch computes a fixed diagnostic
and identifies an unresolved reproduction difference. No significance test.

The [original experiment](https://www.nature.com/articles/s41467-021-27884-3)
reports modified Allan deviation of Lambda-counted measurements near 7e-17
over 30-200 seconds. Its Table 1 describes a multi-component noise model.
The inspected main text did not establish the exact missing-window convention
needed to reproduce the result from the released zero-coded samples.

## Defined calculation

For unit-cadence released fractional frequencies y, define

    d_i(m) = sum_{j=0}^{m-1} sum_{k=0}^{m-1}
                 (y[i+j+k+m] - y[i+j+k]) / m^2
    diagnostic(m) = sqrt(mean_i(d_i(m)^2) / 2)

Retain only starting indices whose entire 3m-1 sample window contains no
archive-invalid zero. Do not concatenate gaps, interpolate, refit drift, or
change source values. This is the conventional discrete frequency MDEV kernel
applied to already Lambda-weighted samples, not a claim to reconstruct the
underlying continuous oscillator or the authors' exact estimator. Counter
weighting must be included in a physical transfer/noise model separately.

Three tests pass: independent nested-sum versus convolution with gaps;
constant-offset invariance and exact linear-ramp response; no-valid-window
rejection. The first two implementations share the defined estimator, not
independent physical assumptions or an external analysis package.

## Results

| tau seconds | diagnostic | complete windows |
| --- | --- | --- |
| 1 | 7.24219e-16 | 28737 |
| 10 | 1.14307e-16 | 27036 |
| 30 | 8.59610e-17 | 23844 |
| 50 | 8.38600e-17 | 21100 |
| 100 | 8.21524e-17 | 16236 |
| 200 | 8.36287e-17 | 10623 |
| 1000 | 1.70826e-16 | 1076 |

Window counts are overlapping contributions, NOT independent degrees of
freedom. No confidence intervals computed. The plateau is of similar scale
but does not numerically reproduce the quoted 7e-17. That quote is approximate;
no pointwise published curve or uncertainty was compared. Do not call this
a statistically significant discrepancy or an error in the original work.
Gap-selection weighting, counter convention and exact published figure
normalization remain unresolved. No tuning to hit the quoted value.

Receipt: `data/derived/cavity-stability-pilot-v1/checks.json` pins input and code.
Code: `scripts/cavity_stability_pilot.py`; tests:
`tests/test_cavity_stability_pilot.py` (3 passed, 0.016 s).
Runner refuses overwrite. All processes terminal; no additional data acquired.

Next inspect the supplement and figure definition for explicit estimator and
normalization. If these are not recoverable, retain this as a diagnostic rather
than expanding into a discovery spectrum. A scientifically new extension still
requires a distinct identifiable observable or independent data beyond the
published search. The overall physics goal remains unfinished.

# Stopping control and real-data decision

## Independent derivation

For independent trials, stop after K>2 acceptances with unknown acceptance
probability a. Let N be generated trials, so N-K is negative binomial. Accepted
marks Y are assumed independent of waiting times. Here Y is detection indicator
times target/proposal ratio and includes accepted nondetections as zero.
Desired selection probability is alpha=a*E[Y].

Define A=(K-1)/(N-1) and B=(K-1)(K-2)/((N-1)(N-2)). Summing the negative-binomial
law gives E[A]=a and E[B]=a^2. Thus A*Ybar is unbiased under these assumptions.
Let VY be sample variance of accepted marks divided by K. Then

`alpha_hat = A*Ybar`

`variance_hat = B*VY + (A^2-B)*Ybar^2`.

Independence and E[Ybar^2]=E[Y]^2+Var(Y)/K show its expectation equals
`E[A^2]*Var(Y)/K + Var(A)*E[Y]^2`, the exact product variance.
The algebra does not apply automatically to overlapping campaigns, correlated
noise realizations, changing proposals, or data-dependent sampling quotas.

## Verification

Scope frozen before simulation: `docs/gw_stopping_control_scope_20260924.md`.
Code: `scripts/gw_stopping_control.py`.
Result: `data/derived/gw-stopping-control-v1/result.json`.
100000 repetitions each, seed20260925. Exact-law moments computed separately
from simulations by summing negative-binomial probabilities to omitted mass
below1e-12. Probability mass, first/second unbiased moments, empirical variance,
average variance estimator and mean-bias checks pass; exact seeded replay passes.

| K | Corrected mean | Uncorrected mean | Exact variance | Mean variance estimate | Normal95% coverage |
| --- | ---: | ---: | ---: | ---: | ---: |
| 20 | 0.319692 | 0.326025 | 0.00670381 | 0.00669391 | 91.565% |
| 100 | 0.320083 | 0.321360 | 0.00131250 | 0.00131303 | 94.443% |
| 500 | 0.319937 | 0.320193 | 0.000261395 | 0.000261304 | 94.714% |

Truth is0.32 in every case. Coverage standard errors are0.071-0.088 percentage
points. Unbiased variance is NOT sufficient for exact normal-interval coverage;
even K500 shows a measurable deviation from95%. Small-K failure is preserved,
not tuned away. No new mathematics or physical discovery is claimed.

Replay:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_stopping_control.py
```

## Go/no-go

NO-GO for applying this toy correction to the actual cumulative injection file.
Its stopping design, stratum assignments and production implementation are not
verified. NO-GO for calling the earlier1.80% expression a calibrated uncertainty.
GO for retaining the existing selection results as conditional diagnostics.
Do not modify the original source, nominal expression result or failed coverage
results. This is a branch decision, not a claim that the standing goal is blocked.

Close the toy uncertainty branch here. No more small model variants merely to
obtain passing coverage. Return to the selected scientific baseline contract in
`docs/gw_baseline_spec_20260923.md`: next inspect the published
`icarogw_fullpop_spectral.json` reference result (previously inventoried
37371566bytes, not yet acquired) for actual priors, sampler/likelihood metadata
and numerical validity settings. A bounded single-file provenance check can
resolve whether the required production contract is recoverable. It is not
authorization for all235 event containers, a fit, or a claim of reproduction.
If the release omits these settings, record exactly what is missing and change
the scientific route instead of repeatedly testing guessed implementations.

No acquisition, installs, deletion or running jobs. Cumulative retained-source
bytes remain3,590,859,271. Heavy-curvature conclusions unchanged; ultimate
quantum-gravity/black-hole research objective remains open.

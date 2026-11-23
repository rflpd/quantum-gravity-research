# Coverage falsification of an unconditional interpretation

## Decision

Do NOT promote the prior Eq13 diagnostic's nominal1.80% relative sigma into a
calibrated uncertainty on the real cumulative selection estimate. Our specific
unconditional interpretation fails synthetic coverage tests. This does not
establish an error in a published analysis, invalidate a conditional use of the
expression, or reveal new physics. Prior numerical outputs remain unchanged.

Scope was frozen in `docs/gw_mixture_coverage_scope_20260924.md` before evaluation.
Code: `scripts/gw_mixture_coverage.py`.
Artifact: `data/derived/gw-mixture-coverage-v1/result.json`.
Seed20260924;100,000 repetitions per case; NumPy2.5.3; all cases retained.

## Results

| Experiment | Nominal95% coverage | Mean Eq13 / empirical variance | Reference coverage |
| --- | ---: | ---: | ---: |
| Fixed generated count, constant ratio | 2.218% | 0 | 94.854% |
| Fixed generated count, variable ratio | 84.621% | 0.5295 | 94.970% |
| Acceptance-stopped, variable ratio | 84.372% | 0.5256 | not evaluated |
| Fixed recovered count, conditional | 94.739% | 1.00009 | not separate |
| Disjoint fixed-count periods | 82.711% | 0.4843 | 94.919% |

Coverage Monte Carlo standard errors range0.047-0.120 percentage points.
The discrepancy from95% in the unconditional variable-weight cases is much
larger than simulation counting error. Constant-ratio intervals have zero width;
their nonzero coverage reflects discrete trials hitting the truth exactly,
not useful uncertainty quantification.

Reference intervals use the independently derived all-generated fixed-count
sample variance, or its time-stratified counterpart. They are approximate
normal intervals, not exact finite-sample confidence sets. Their empirical
variances and the conditional case agree with analytic variances to within
the predeclared3% verification tolerance. No empirical variance formula has
been certified for the real release's stopping rule.

## Mathematical interpretation

For a single fixed-N proposal, let P be detection probability and R the density
ratio conditional on detection. Then, independently by total variance,

`Var(alpha_hat) = [P*Var(R|det) + P*(1-P)*E(R|det)^2] / N`.

Holding the recovered count near N*P fixed removes the second term. The
conditional experiment isolates the first term. For constant R only the second
term remains, explaining the zero-width failure. This derivation applies to
the stated independent fixed-count design, not automatically to a temporal
mixture or a stopping-time experiment.

The acceptance-stopped toy generated count varies from734 to942, with500
accepted draws. Its point estimate has observed bias0.00015744 and empirical
variance0.0002635284. This is a synthetic acceptance law, not the recovered
metadata of the LVK campaign. Do not transfer its bias or correction factor
to the real calculation.

## Verification and next action

Analytic-variance checks, unbiased-reference mean checks, and exact seeded
full-result replay pass:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_mixture_coverage.py
```

These checks establish correctness for the toy models, not statistical
calibration of gravitational-wave inference. No downloads, installations,
raw-data changes or running jobs. Cumulative retained-source acquisition is
3,590,859,271bytes.

Next derive and validate a count-fluctuation-aware estimator for the explicitly
specified acceptance-stopped toy, separating proposal acceptance from detection.
Then make a bounded go/no-go decision about real selection uncertainty from
available release assumptions; do not begin a catalog fit using the failed
unconditional approximation. Preserve the conditional success and unconditional
failures together. Physical target support and identifiability still remain
separate gates. The ultimate research goal and heavy-curvature conclusions are
unchanged; no discovery is claimed.

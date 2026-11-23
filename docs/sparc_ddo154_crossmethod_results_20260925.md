# DDO154 Cross-Method Results

## Decision

Neither pISO GP model qualifies under the predeclared strengthened comparison.
All eight jobs finished; no replacements or cap increases. This is a numerical
qualification failure, not evidence for new physics. The earlier 400-live pilot
passed its weaker checks; those historical results remain unchanged, but do not
establish convergence under the stronger checks now attempted.

## Results

| Model | Proposal | Seed | Calls | Run gate | Mass at log10(length)>2.9 |
|---|---|---:|---:|---|---:|
| Literal | rslice | 10201 | 270555 | pass | .00550912 |
| Literal | rslice | 10202 | 273952 | pass | .00383398 |
| Density-consistent | rslice | 10201 | 293921 | pass | .00060224 |
| Density-consistent | rslice | 10202 | 291229 | pass | .00261694 |
| Literal | unif | 10203 | 764958 | fail | .01069896 |
| Literal | unif | 10204 | 679375 | fail | .00870554 |
| Density-consistent | unif | 10203 | 600828 | fail | .00146998 |
| Density-consistent | unif | 10204 | 711965 | fail | .00181827 |

Tail estimates in this table are numerical diagnostics, not qualified physical
probabilities. All four rslice runs pass individual stopping/error/ESS checks,
but both within-rslice pairs fail the full quantile comparison. Literal-model
loglength 84th percentiles are 1.71081 and .90955, well beyond tolerance.
Density-consistent loglength 84th percentiles are .78699 and .95573; its tail
mass difference .00201470 also exceeds tolerance .001.

All uniform runs exceed the soft 600000-call limit and miss dlogz .02 (remaining
estimates .02770, .02821, .05053, .04383). Captured warning counts are 43,48,16,39,
respectively, concerning large bootstrap enlargement of sampling bounds.
The cap is checked between sampler steps, not every likelihood evaluation;
overshoot reaches 164958 calls. This was correctly classified as failure, but
future strict resource limits require a likelihood-level budget wrapper and
checkpoint/partial-failure handling, not reliance on this soft cap.

All twelve new pair comparisons fail overall. All their logZ comparisons pass;
this alone does not qualify posterior shapes. Historical comparisons with both
400-live seeds pass zero of eight for literal and one of eight for density.
Shared seeds across models and shared code prevent treating these as independent
external validations. Uniform runs cannot be promoted on the basis of apparently
agreeing summary statistics when their run gates fail.

## Reproducibility

Protocol: `sparc_ddo154_crossmethod_protocol_20260925.md`.
Runner: `scripts/sparc_ddo154_crossmethod.py`.
Artifacts: `data/derived/sparc-ddo154-crossmethod-v1/`, including pre-run design,
package inventory, all eight raw weighted archives, warnings and comparisons.
Source/input and sample hashes verified after completion. Coordinates, logweights,
likelihoods, logZ traces and final logZ errors checked finite; historical early
error-trace NaNs are not silently removed. Total 3886783 likelihood calls;
slowest job 834.8 seconds. Eight process workers, one BLAS thread each.
All 62 existing SPARC tests pass. No external review has occurred.

## Next Bounded Action

Stop full-space sampler escalation. Use saved weighted draws to localize the
disagreement: fixed loglength bins, weighted mass and within-bin weight ESS,
conditional mass/concentration/GP-variance summaries, all seeds and methods
shown separately. Do not pool failed runs or retune bins until agreement appears.
This is diagnosis only: sparse/absent samples cannot prove absent probability.

If a region-specific integration is justified, first freeze disjoint prior
partitions and validate evidence recombination on a known-answer model, including
prior-volume factors. Only then consider a cost-limited conditional calculation.
The global .02 logZ stopping criterion does not certify a .001 tail probability.
No new galaxies, Bayes-factor claims or automatic budget increases.

The density-to-speed formula audit remains a separate code-level finding.
These results do not establish its effect on the publication's conclusions,
nor a route to quantum gravity. Keep that limitation explicit in the review packet.

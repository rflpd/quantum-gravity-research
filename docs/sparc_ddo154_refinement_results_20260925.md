# Refinement Control Failed: No Galaxy Runs

The predeclared random-slice refinement stopped at the analytic control. Its
800live-point galaxy jobs were NOT launched. Prior400live-point results remain
unchanged and only provisionally qualified under their original, weaker checks.
No new claim about galaxy tails follows from this batch.

## Exact outcome

The control is a normalized two-Gaussian likelihood under Uniform[-10,10].
Its log evidence is -log(20)=-2.995732273554, with negligible Gaussian leakage
outside the prior. True probability in the left mode is .3 to negligible error.

| Seed | Estimated logZ | Absolute error | Reported error | Left-mode mass | Control gate |
|---|---:|---:|---:|---:|---|
| 10021 | -3.296455344268 | .300723070714 | .102626294339 | .3278853383 | **Fail** |
| 10022 | -2.809179228231 | .186553045323 | .090679498319 | .2792060282 | Pass |

Both runs satisfy their stopping, call, weight-ESS, final reported uncertainty
and mode-mass criteria. Seed10021misses the frozen absolute logZ tolerance.3
by.000723070714. No rounding, threshold adjustment or seed deletion is allowed.
It is about2.93reported standard errors from the analytic value. A rare sampling
fluctuation is plausible; this result alone does NOT establish a sampler bug,
missed mode, or systematically biased evidence estimate.

Total reported likelihood calls35261; roughly10seconds per control. Both raw
sample archives, summaries, protocol, starts/settings and hashes are saved in
`data/derived/sparc-ddo154-nested-refinement-v1/`. The summary explicitly records
`control_failed_no_real_runs`; no real-galaxy archive exists in this directory.
Source/protocol hashes verified unchanged after execution.

## Implementation notes

The earlier runner was archived at
`data/derived/sparc-ddo154-nested-v2/runner_before_refinement.py` before adding
optional settings. This snapshot matches that pilot's historical source hash.
Default prior, likelihood and sampling choices are retained.

Dynesty emitted an initialization warning because the shared runner supplied
both `walks=25` and `slices=5`. Inspection of the installed sampler constructor
confirms the rslice branch uses slices, while walks applies to rwalk. This
warning precedes the sampling warning-capture block, so the saved `warnings=[]`
fields do NOT mean there were no initialization warnings. No runtime fallback
to rwalk was observed. Remove irrelevant keyword arguments in the next version,
preserving the current source/hash; do not label that cleanup a physical change.

All60SPARC tests pass in the isolated environment. New tests verify that
endpoint changes can fail the full-quantile check even with identical medians,
and that failed per-run/tail gates cannot be hidden by pairwise comparisons.
No compute sessions remain active.

## Next bounded experiment

Calibrate the estimator against the same known analytic mixture over a fixed
multi-seed grid, comparing random-slice with uniform constrained proposals and
two live-point counts. Freeze seeds, counts, budgets and coverage statistics
before evaluating. Report all errors, signed standardized errors, mode masses,
absolute-threshold failure rate and reported-uncertainty coverage. This asks
whether the single near-threshold failure is consistent with ordinary stochastic
variation or signals a repeatable method issue. Do not rerun chosen seeds until
they pass, silently loosen the old gate, or resume galaxy sampling before this
calibration is assessed. No new physics or external validation established.

# Independent Nested-Sampling Pilot

## Outcome

Both analytic two-mode controls pass. All six galaxy runs (two seeds each for
NFW, supplied pISO, density-consistent pISO) pass the frozen per-run and paired
checks. NFW also passes the comparison with its qualified NUTS median parameters.
This provisionally qualifies the nested-sampling results; it does NOT rehabilitate
failed NUTS chains or prove global exploration/physical correctness.

The [dynesty documentation](https://dynesty.readthedocs.io/en/stable/quickstart.html)
describes inverse-CDF prior transforms and warns that nested sampling can lose
poorly represented modes. We used pinned dynesty3.0.0 and inspected its local API,
not merely a current documentation example. Seeds, priors, caps and gates were
frozen in `sparc_ddo154_nested_protocol_20260925.md` before inference.

| Model | Calls, seeds10011/10012 | Weight ESS | Final logZ errors | Paired gates |
|---|---|---|---|---|
| NFW | 94385 / 91598 | 2346 / 2242 | .123 / .122 | Pass |
| Supplied pISO | 112538 / 109815 | 2807 / 2823 | .129 / .128 | Pass |
| Density-consistent pISO | 118890 / 118715 | 3220 / 3138 | .139 / .137 | Pass |

Each remaining-logZ estimate fell below.05 before live-point addition; no run
reached its200000call cap. There were no captured sampling warnings. All models
pass cross-seed median and absolute upper-tail-mass comparisons. Weight ESS is
not a Markov-chain ESS and is not an independent-sample guarantee.

## Conditional physical summaries

Do not merge seeds to conceal differences. For seed10011, log10(M200/Msun)
median and16th-84thpercentiles are:

- NFW:10.914 [10.120,11.943].
- Supplied pISO:10.207 [9.753,11.962].
- Density-consistent pISO:10.737 [10.511,10.970].

Seed10012medians are10.809,10.178,10.727respectively. The formula change still
changes fitted distributions, but the GP mass intervals overlap strongly.
The diagonal-error median mass ratio must NOT be presented as a robust physical
mass correction once covariance freedom is allowed. No model evidence ratio,
discovery significance or change to the publication's main conclusion is claimed.

Supplied-pISO upper-length probability estimates are .00396/.01137, versus
.0000926/.0000166 for density-consistent pISO. The absolute cross-seed differences
pass the declared.01gate, but the relative differences are large. Extreme-tail
probabilities remain poorly determined, not validated by that permissive gate.

## Failures and trace audit

Attemptv1 terminated after control sampling because the wrapper called `.tolist()`
on dynesty's list-valued quantile result. No galaxy run started in that attempt.
Its raw control archives, source snapshot and failure record remain intact.
Attemptv2 fixes serialization only; settings and qualification gates were unchanged.

An additional all-array finite check flagged early `logzerr` NaNs: index0in
both NFW runs, indices2/3in supplied-pISO seed10011, index3in seed10012.
Dynesty computes that trace as sqrt(accumulated logZ variance); these nonfinite
early uncertainty entries are retained, not overwritten. All sample coordinates,
logweights, loglikelihoods and logZ values are finite, and all FINAL logZ-error
estimates are finite and pass the frozen gate. Do not claim every trace entry
is finite or that the reported final error rigorously bounds missed-mode error.

## Reproducibility and next batch

`data/derived/sparc-ddo154-nested-v2/` contains pre-run design, version inventory,
hashes, weighted samples/logweight/loglikelihood/evidence traces, controls and
paired summaries. Eight sample archives and all input hashes verified unchanged.
Six galaxy processes, one BLAS thread each; total645941reported galaxy calls,
34-51seconds per run. Both analytic mode weights lie within.016of their true.3.
All58SPARC tests pass in the isolated environment. Main environment passes56,
with two dependency-specific tests skipped. All sessions completed.

Next: a predeclared higher-live-point/different-proposal check of both pISO GP
branches, checking full quantiles and mode/tail weights rather than medians alone.
Retain the same priors, data and likelihood. This targets uncertainty left by
only two seeds and the weak absolute tail gate; do not scan new galaxies yet.
The code discrepancy is already independently derived locally, but independent
external review remains outstanding. The review packet remains local/unsent.

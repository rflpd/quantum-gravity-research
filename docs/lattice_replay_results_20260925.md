# Lattice Gravimetry Summary Replay

## Outcome

Partial reproduction only. Using all553 deposited block means and Std values
as inverse-variance inputs gives the following, in nm/s^2 where applicable:

| Quantity | Replay | Reported preprint |
|---|---:|---:|
| Block count |553|552|
| Weighted mean |33.096184655936035|33.3|
| Unscaled standard error |5.440092705619341|not compared|
| Reduced chi-squared |1.063444222672648|1.06|
| Scaled statistical error |5.610010301823206|5.6; table5.61|

The frozen rounding checks pass for error and chi-squared, fail for mean and
count. The independent deposited histogram also totals553. No rows excluded,
outliers removed, model alternatives fitted, or post hoc corrections applied.
The approximately.204 mean discrepancy is small compared with the statistical
error and is NOT evidence for new physics, fraud or a demonstrated paper bug.
Possible version/correction differences have not been resolved. Do not choose
a row deletion or offset to force agreement.

## Source Boundaries

Methods consulted: https://arxiv.org/pdf/2310.01344v1, October2023 preprint,
pages5-9 (blocks, chi-squared inflation, systematic table). It describes block
formation from switched phase measurements and enlarges statistical error by
sqrt(reduced chi-squared). Table1 lists net systematic shift+.05, but we have
not established what corrections are already present in the released means.
Its figure-panel labels differ from the2024 deposit. It is NOT a confirmed
copy of the final journal methods. The final publisher abstract reports33.3,
5.6 statistical and2.7 systematic as well:
https://www.nature.com/articles/s41586-024-07561-3.

The NSF manuscript endpoint timed out after the bounded request. Failure receipt
and original runner snapshot remain in data/raw/lattice-methods-v1/. Arxiv
fallback1070617bytes captured in data/raw/lattice-methods-arxiv-v1/ with PDF and
text hashes; PDF SHA256ff80f46b222d8e62bddeab0e5ad473fba5d7a372df89f99256397c46fa895ac9.
No claim that the journal itself contains the preprint's552-count statement.

## Verification

Three focused tests pass: known-answer estimate, permutation/unit invariance,
and invalid uncertainty rejection. All three figure payload SHA256 hashes
match their earlier acquisition receipts. Input/code/protocol hashes rechecked
after execution. No unrelated tests rerun. Artifacts in
data/derived/lattice-summary-replay-v1/ retain design, numerical checks and all
block values/errors/residuals. Archive SHA256:
5b316c7ce6e0bc01f7bc1aee21a6b365f8565d318d5c742f17df4bf42b173ae6.

## Decision And Next Gate

No qualified new-physics likelihood: these figure summaries do not carry block
timestamps, switch records, separation labels or full systematic covariance.
Matching a standard error does not prove independence or validate the apparatus.
Next bounded step is a final-version methods/correction comparison, using an
accessible author or publisher manuscript, and cross-checking the three released
separation summaries against the full-table result. Preserve differing versions.
If offset/count provenance remains absent, close exact reproduction at that
boundary instead of tuning data or fitting a speculative force. No need for
the large extended-figure payload until its relevance is established.
No new-physics claim, external review, or active process.

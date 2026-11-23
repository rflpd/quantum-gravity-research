# Mixture metadata and upstream helper audit

## Local evidence

Inspected the actual injection HDF hierarchy, not just the prior manifest.
It has one dataset, `events`, with no dataset attributes. Root attributes are
`num_accepted`, `searches`, `total_analysis_time`, `total_generated` only.
There is no separate campaign-count/time-fraction table or per-month metadata
group in this file. This does not prove such metadata is unavailable elsewhere.

Five upstream source files were retained at commit
`ad45c1a24697e6654155da687ce223bc77263416` (2026-08-05):
`bin/mcvt-effective-sample-size`, `bin/mcvt-sensitive-volume`,
`montecarlovt/utils.py`, `montecarlovt/io.py`, `montecarlovt/summary.py`.
The current commit is later than the injection filename's date. It is not a
verified production version for our release.

Receipts with URLs/byte counts/SHA256:
`data/raw/gw-mixture-source-v1/receipt.json` and
`data/raw/gw-mixture-summary-v1/receipt.json`.
All five retained files rehashed successfully:44,128 bytes. New cumulative
retained-source acquisition3,590,859,271bytes. Metadata/browser probes were
not retained source payloads. No upstream code installed, imported or executed.

## What the inspected helper actually computes

[Pinned upstream helper](https://git.ligo.org/reed.essick/monte-carlo-vt/-/blob/ad45c1a24697e6654155da687ce223bc77263416/montecarlovt/summary.py),
`pdet`, lines63-74, calculates a point estimate and a recovered-weight spread.
The command-line caller is labelled for semianalytic injections; its inspected
call does not explicitly read the cumulative file's mixture `weights` field.
Therefore this entrypoint is not established as a cumulative-mixture adapter.
This is a scope finding, not a claim of a bug in published inference.

Independent algebra: for m recovered rows, N generated draws, S=sum w and
Q=sum w^2, the inspected expression equals

`v_helper = (m*Q - S^2) / (N^2*(m-1))`, for m>1.

By contrast, for an independent FIXED-N experiment whose missing rows have
zero weight, unbiased sample-mean variance is

`v_fixed = (Q - S^2/N) / (N*(N-1))`.

They answer different uncertainty questions. The helper expression is the
recovered-weight component conditional on the recovered count, with m/N held
fixed. It cannot alone include fluctuations of that count. Neither expression
has been licensed for our real negative-binomial, time-mixture campaign.

Independent NumPy check used ten recovered weights all equal to2, N=100:
point estimate0.2; direct helper expression0; rearranged expression0;
fixed-N variance estimate0.0036363636363636364. For a hypothetical Bernoulli
detection probability0.1 with recovered weight2, exact repeated-experiment
variance is0.0036. Three assertions pass (two zero expressions, positive fixed
variance). This counterexample is mathematical, not an empirical LVK error.

Reproduce without importing upstream code:

```python
import numpy as np
w = np.full(10, 2.)
N, m = 100, len(w)
S, Q = w.sum(), (w*w).sum()
direct = ((m/N*w-S/N)**2).sum()/(m-1)/m
assert direct == (m*Q-S*S)/(N*N*(m-1)) == 0
assert (Q-S*S/N)/(N*(N-1)) > 0
```

## Decision and next action

Do not replace the current concentration diagnostic with this helper and call
the result calibrated. Do not call the absence of monthly metadata a definitive
blocker: an appropriate release-specific approximation or bound may exist.
Next inspect the `gw-distributions` mixture-construction implementation and
release recipe/history, with a separate bounded source capsule. Locate how
mixture weights and total-generated normalization are constructed and what
uncertainty is intended to be conditional. Seek the2021 primary derivation
through another authoritative host if necessary. No additional population
scan, all-catalog acquisition or fitting is justified by this audit.

Both fetches terminated successfully; no batch jobs remain. Goal remains open,
heavy-curvature conclusions unchanged, no discovery claim.

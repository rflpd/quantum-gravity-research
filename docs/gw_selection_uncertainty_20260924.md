# Selection uncertainty: method gate

## Primary-source check

Read [Essick et al., arXiv:2508.10638v3](https://arxiv.org/html/2508.10638v3)
on2026-09-24, especially III.2, IV.4, V.4 and VI. Monthly injections are not
i.i.d.; generated counts follow a negative-binomial design. O4 redshifts follow
comoving volume, and cumulative samples inherit earlier-run support holes.
Effective sample size is defined through estimator variance, not simply weight
concentration. The paper describes O4a-era products, so it does not by itself
certify our later O4b file. Its referenced2021 mixture article could not be
retrieved from DOI/IOP in this batch; its formulas have not been certified here.

## Independent mathematical control

Our derivation assumes independent strata j, FIXED generated counts n_j,
known time fractions t_j summing to1, and independent draws within each stratum.
Let X_ji = detection_indicator * target_density / stratum_proposal_density;
include unrecorded nondetections as zero. Then

`alpha_hat = sum_j t_j * mean_i(X_ji)`

`Var(alpha_hat) = sum_j t_j^2 * Var(X_j) / n_j`.

With S_j=sum X_ji, Q_j=sum X_ji^2 and n_j>1, an unbiased variance estimator is

`sum_j t_j^2 * (Q_j - S_j^2/n_j) / (n_j*(n_j-1))`.

This follows by independence and unbiased sample variance. The required count
is all generated draws, not just selected or retained rows. These assumptions
are not established for the real campaign; do NOT apply the formula there yet.

`scripts/gw_stratified_variance_control.py` exhaustively enumerates12 binomial
count outcomes with n=(2,3), t=(0.4,0.6), p=(0.2,0.8). Exact expectation0.56;
exact variance0.032; expected stratum estimator0.032. The corresponding naive
pooled-i.i.d. variance estimator averages0.0536 instead. Four numerical
assertions and exact retained-result replay pass. This counterexample shows why
sampling design matters; it does not imply the real dataset's variance is
overestimated by the same amount or in the same direction.

Artifact: `data/derived/gw-stratified-variance-v1/result.json`, script hash saved.
Replay:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_stratified_variance_control.py
```

## Decision

Retain our prior control selection0.11604327 as a conditional diagnostic only.
No calibrated interval, catalog-wide likelihood, or selection-precision claim
is licensed by concentrationESS1555.64. Numerical agreement did not resolve
proposal coverage or sampling design.

Next obtain the actual release's campaign/stratum metadata and generation
rules, plus the primary mixture derivation or maintained implementation. Need
time fractions, generated counts, stratum assignments, stopping rule, and the
meaning of the saved mixture draw density. Do not assume weights uniquely
encode monthly identities, or replace a mixture denominator with a stratum
denominator without proving equivalence. Check scientific target support in
each time stratum before inference. This is an input-method gap, not evidence
against GR, nor grounds to rerun artificial-population scans.

No raw acquisition or dependencies added; cumulative retained-source acquisition
unchanged at3,590,815,143bytes. Browser reads are not retained raw payloads.
No jobs remain running. Heavy-curvature conclusions and standing goal unchanged.

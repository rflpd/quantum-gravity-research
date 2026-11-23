# Published modified-propagation prior sensitivity

## Verified inputs

Two original results from Zenodo20378418 retained in `data/raw/gw-xi-priors-v1`.
Combined80,854,560bytes; both publisher MD5 and local SHA256 verified. Receipt
contains URLs and checksums. Cumulative retained-source bytes3,709,357,139.
Plain JSON parsed, no executable object reconstruction or upstream execution.
No fit, installs, deletion or running batch jobs.

Audit: `data/derived/gw-xi-priors-v1/audit.json`.
Code: `scripts/gw_xi_prior_audit.py`.
All sampled-prior bounds, table lengths and finiteness pass; exact replay passes.

## Important label distinction

The ONLY differing stored prior dictionary entry is H0:
narrow Uniform(65,77), wide Uniform(10,120), km/s/Mpc.
Both use Xi0 Uniform(0.435,10) and n Uniform(0.1,10).
Thus these filenames do not mean a narrow versus wide Xi0 prior.
Both likelihood metadata entries are null, and the identical serialized
peak_constraint does not establish identical conversion implementations.

| Released posterior | Rows | Xi0 5% | Xi0 median | Xi0 95% |
| --- | ---: | ---: | ---: | ---: |
| Narrow H0 | 6,870 | 0.72854 | 1.01474 | 1.66250 |
| Wide H0 | 7,668 | 0.61089 | 1.09659 | 2.80531 |
| Wide H0 restricted to65..77 | 1,640 | 0.70507 | 1.05114 | 2.46487 |

H0-Xi0 Spearman correlations are0.16073 and0.65969 in narrow/wide samples.
These describe the released posterior arrays, not independent data or an
independent gravity measurement. No significance calculation or Bayes factor.

## Common-support diagnostic

21.3876% of wide-run rows lie in the narrow H0 interval. For otherwise identical
likelihoods and complete priors, restricting a broad uniform prior posterior
to this interval would reproduce the narrow-prior posterior in the infinite-
sampling limit. Here that premise is NOT certified. We therefore report the
filtered array only as a conditional consistency diagnostic, not a valid
reweighted replacement for the narrow result.

Empirical CDF distances between filtered-wide and narrow are0.04450(H0),
0.07801(Xi0),0.08311(n). No IID two-sample p-value is used; nested-sampling
dependence, tail resolution and unrecorded model/settings differences remain
possible. Row count is not an independently measured effective sample size.

The Xi0 upper tail remains different after H0 support restriction. Consequently
we cannot attribute the entire difference between these outputs solely to the
listed prior bounds. This is an unresolved reproducibility diagnostic, not
evidence of a physical anomaly or error in the collaboration's conclusions.

## Next bounded scientific step

Translate the joint Xi0,n samples into the observable propagation-distance
ratio at predeclared redshifts0.1,0.5,1 after verifying the paper's equation and
conventions. Compare these descriptive intervals across the two original and
support-filtered outputs. Inspect small-n tail contributions explicitly: a
large asymptotic Xi0 need not imply a large finite-redshift effect. Do not
invent redshift measurements for individual dark sirens or turn published
posteriors into a new likelihood. This addresses observable identifiability;
it cannot establish GR exclusion or a quantum-gravity bridge on its own.

Replay:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_xi_prior_audit.py
```

Exact catalog replication remains deferred; toy uncertainty branch remains
closed. The ultimate goal and earlier heavy-curvature conclusions are unchanged.

# DDO154 Refitting Impact Pilot

## Data and frozen design

The source code's CDS ReadMe and table2 were acquired over HTTPS; receipts are
in `data/raw/sparc-cds-identity-v1/`. The full12point DDO154 curve matches our
archived SPARC ZIP exactly for radius, observed velocity, uncertainty, gas,
disk and bulge. No RAR row cuts were used. Gas is nonnegative and bulge absent,
so signed-gas and unused-bulge conventions do not affect this target.

`sparc_ddo154_optimization_protocol_20260925.md` froze six branches and16starts
each before fitting. The likelihood, priors, fixed geometry, constants and
optimization bounds are recorded there. This is a bounded MAP pilot, not a
posterior reproduction or evidence calculation.32processes completed96fits;
all outcomes, failures, starts and hashes are retained in
`data/derived/sparc-ddo154-impact-v1/`.

## Results

| Model | GP | Successful starts | Within .001 of best | Chi-square at best successful MAP | Repeatability |
|---|---|---:|---:|---:|---|
| NFW | No | 16/16 | 16 | 89.4067 | Pass |
| NFW | Yes | 16/16 | 11 | 9.1757 | Pass |
| Supplied pISO | No | 16/16 | 14 | 58.1488 | Pass |
| Supplied pISO | Yes | 15/16 | 2 | 12.3605 | **Fail** |
| Density-consistent pISO | No | 16/16 | 16 | 21.4649 | Pass |
| Density-consistent pISO | Yes | 16/16 | 8 | 10.8845 | Pass |

The two pISO diagonal-error solutions have log10(M/Msun), log10(c), log10(M/L):

- Supplied: (10.10116,.86616,-.81265).
- Density-consistent: (10.76847,1.71004,-.49762).

Thus the formula discrepancy affects the refitted curve and parameter estimates
in this local pilot; it is not merely a fixed-parameter numerical comparison.
The diagonal-error chi-square drops by36.6839 when using the density-consistent
model. These are chi-squares at MAP, not minimum-chi-square fits or posterior
medians. Their difference is not assigned a significance or Bayes factor.

The supplied-pISO GP best successful solution hits log10(length/kpc)=3, the
original upper bound. Only2starts agree within the frozen tolerance (required4),
and one start terminates abnormally at a worse objective. Keep the branch failed;
do not expand priors or silently rerun until a desired outcome appears. No other
best successful solution hits an optimization bound. Multiple local modes remain
possible even in branches passing this small repeatability check.

## Verification and limits

All54SPARC tests pass. New checks compare both literal halo models against
reviewed ancillary functions on9mass/concentration pairs and5radii, check the
corrected radius relation, and compare full normalized likelihoods to SciPy's
multivariate Gaussian. Only pure inspected ancillary functions were executed,
with NumPy in place of jnp; original module setup/network/plotting was not run.

The stellar optimization box is a numerical search restriction, not a change
to the underlying Gaussian prior. Neither these optimizations nor the existing
synthetic checks establish posterior convergence, global optimality, actual
measurement covariance, or the effect on all134published galaxies.

Run: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_ddo154_impact`.
Outputs are immutable; fresh directory/version required for another run.

## Next bounded batch

Freeze a posterior pilot for this same12point target and unchanged prior set.
Include separate chains initialized in distinct found modes, explicit convergence
and effective-sample gates, and report prior-boundary occupancy for GP length.
Resolve the supplied-pISO GP instability before any posterior model comparison;
do not use MAP rankings as a shortcut. Prefer the published sampler/library and
isolate dependencies rather than changing the existing research environment.
Keep the failed optimization as evidence for multimodality/boundary diagnostics.

This is a locally reproducible methodological finding. External review and
published-posterior impact remain unestablished. No new physics; goal still open.

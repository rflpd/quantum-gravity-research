# Saved-Draw Diagnostic Results

## Finding

The failure is not confined to a tiny extreme tail. Fixed-bin examination of
all twelve retained pISO runs exposes disagreement in substantial posterior
regions and in GP variance conditional on correlation length. These are
unqualified sampler estimates, not measured physical subpopulations.

For the two 800-live rslice runs:

| Model and loglength bin | Seed10201 weight | Seed10202 weight | Conditional weight ESS |
|---|---:|---:|---|
| Literal [.5,1) | .425999 | .555934 | 2242 / 3028 |
| Literal [1,2) | .194621 | .098965 | 1224 / 533 |
| Literal [2,2.9) | .105301 | .012549 | 1096 / 97 |
| Density [1,2) | .081488 | .129811 | 515 / 764 |
| Density [2.9,3] | .000602 | .002617 | 15.7 / 17.3 |

Large within-bin weight ESS does not guarantee correct relative bin weights or
independent samples. No sigma or binomial uncertainty is inferred from it.

In literal [2,2.9), conditional log halo-mass medians are10.1603/10.1684, but
log GP-variance medians are2.8091/3.7322. In density [1,2), log GP-variance
medians are3.0533 versus-2.7169, despite log halo-mass medians10.8421/10.7840.
In density [2.9,3], log GP-variance medians are3.4905 versus-2.4245. Thus mass
agreement conceals distinct sampled noise regimes. This suggests poor allocation
between weak-noise and correlated-noise regions; it does not establish their
true probabilities, disconnected modes, or an astrophysical explanation.

Historical density extreme-bin weight ESS is only1.6/1.0, whereas the newer
runs give11-17. This explicitly supports withholding precision claims for the
old tiny tail estimates. Uniform runs remain budget failures even where their
bin weights agree. All twelve runs remain separate, with original run gates.

## Verification

Frozen exploratory bin protocol: `sparc_ddo154_bin_diagnostic_protocol_20260925.md`.
Output: `data/derived/sparc-ddo154-bin-diagnostic-v2/summary.json`, with each bin's
mass, count, weight ESS, maximum conditional weight and five-parameter quantiles.
All raw SHA256 hashes checked, all bin counts partition the archives exactly,
all weight sums equal one within1e-12. Source/input hashes checked after execution.
No new likelihood evaluations or data downloads. All66SPARC tests pass, including
boundary assignment, empty bins, weighted quantiles, invalid inputs and explicit
legacy settings. No processes remain running.

The v1 diagnostic stopped with KeyError(settings) before writing results because
the older summary schema lacks that field. Its design, source snapshot and failure
record remain. The v2 repair reads an explicit legacy configuration supported by
the original hash-verified400-live runner; no old result or raw draw was changed.
Quantiles here use inverse weighted empirical CDF, as declared; do not equate
them exactly with the prior interpolated dynesty quantiles.

## Next Decision

Do not treat this as merely a rare-tail problem or respond with more live points.
Before another integration, independently check the GP likelihood in its two
relevant limits: vanishing variance approaches the diagonal likelihood, while
length much larger than radial separations approaches a constant rank-one
covariance addition. Derive a stable reference evaluation for that rank-one
case and compare with the existing Cholesky implementation at retained points.
Quantify finite-length departures rather than treating the limit as exact.

This bounded likelihood/geometry check can distinguish an implementation or
conditioning issue from weak identification and sampler exploration failure.
Only afterward design conditional integration across the noise regimes, with
prior-volume recombination and strict likelihood-call limits tested first on a
known-answer control. No automatic new galaxy grid, model odds or discovery claim.
The pISO density-formula audit remains separate and locally verified, not externally
reviewed; this diagnostic makes its correlated-error impact less certain, not more.

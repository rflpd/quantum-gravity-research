# Conditional DDO154 Results

## Decision

All16conditional runs completed and pass their individual numerical gates, but
NEITHER model passes the full predeclared repetition checks. Do not launch larger
repetitions automatically. This batch isolates remaining problems more clearly;
it does not produce qualified full-posterior or physical-impact estimates.

Both full repetitions include all four prior regions. No failed region was
omitted, no seed replaced, and no prior or likelihood changed.

## Recombined Diagnostics

These estimates are retained for numerical diagnosis, not promoted as physical
measurements. Region order: lowvariance/shortlength, lowvariance/longlength,
highvariance/shortlength, highvariance/longlength, split at logvariance0/loglength1.

| Model / seed | logZ | Region probabilities | Upper-length mass |
|---|---:|---|---:|
| Literal /10401 | -23.919086 | .0001864,3.60e-10,.735609,.264205 | .0088397 |
| Literal /10402 | -23.856066 | .0001208,2.09e-10,.725696,.274183 | .0095773 |
| Density /10401 | -23.292450 | .102881,.039498,.775050,.082571 | .0026243 |
| Density /10402 | -23.282495 | .156121,.029871,.734364,.079643 | .0023953 |

Literal model: region probabilities, conditional logZ comparisons and recombined
logZ/tail checks pass. Full quantiles fail: log halo-mass84th percentile differs
by .728753dex (tolerance .275097), and log concentration16th percentile differs
by .168646dex (tolerance .0870024). Similar medians and GP summaries do not
establish accurate mass/concentration tails.

Density-consistent model: full quantile, logZ and extreme-tail checks pass, but
region0probability differs by .0532404, above frozen .03tolerance. All conditional
logZ comparisons pass. For that region, logZ estimates -24.244876/-23.817861
have reported errors .158203/.155177. The difference is about1.93times their
combined nominal errors: failure of the requested precision is NOT proof of
a biased sampler, missed mode or physical anomaly. Error coverage remains
imperfectly calibrated. Do not relax the probability gate afterward.

Historical400/800live comparisons remain separate in the machine-readable result;
some pairs agree and others fail. No selective historical pair is used to qualify
the new batch. No evidence-ratio or model preference claim is made from logZ.

## Resources And Verification

2013770actual likelihood evaluations total; per-run range98929to171478, below
the strict250000cap. No warnings. Sixteen process workers, one numerical thread
each. Every region has finite final estimates and weight ESS2111.8to3227.2.
All four recombined archives have normalized weights. Approximate recombined
logZerrors .09-.10 use first-order independent-region propagation, not calibrated
posterior coverage. Combined weight ESS is not independent sample count.

Artifacts: `data/derived/sparc-ddo154-partition-v1/`, frozen design/source/input
hashes, package inventory,16region archives and four recombined archives, receipts,
all repeatability checks and historical comparisons. All20archive hashes rechecked;
finite coordinates/logweights/loglikelihoods/finalerrors verified, all16job keys
unique and calls within cap. Stored rows216870including recombined copies: not
216870independent draws. Source/input hashes reverified after execution.

79SPARC tests discovered in isolated environment:77pass,2mpmath-dependent skips.
New tests cover conditional prior transform, region probability in combined
sample weights, and withholding output for missing/failed regions. All jobs
finished; no new downloads, external review or new-physics finding.

## Next Bounded Action

Stop sampler escalation. The remaining literal-model discrepancy is in mass
and concentration, not simply which GP-noise region is visited. Before spending
more on inference, audit the model's mass/concentration degeneracy on the actual
radial range: derive the large-core limits of both formulas, verify them against
direct forward evaluation, and assess whether the observed curve can distinguish
the relevant parameter combinations at diagnostic saved states. Preserve priors;
do not reparameterize or impose informative priors just to obtain narrower fits.

This should lead to an explicit decision about what is identifiable with these
data and which impact claims to withhold. A local forward-model check is not an
independent posterior or proof of non-identifiability everywhere. For the density
region-weight difference, first propagate the existing conditional logZ errors
through the normalized weights; do not automatically classify ordinary Monte
Carlo uncertainty as a new sampler defect.

Keep the broader objective clear: a pISO implementation discrepancy and difficult
galaxy inference are not evidence for quantum gravity. The formula audit may be
useful research correction work, but the GP impact and published-conclusion
questions remain unresolved. No more full-space/partition grids by default.

# Conditional DDO154 Pilot

Unchanged twelve-point data, model means, Gaussian stellar prior and remaining
uniform priors. Split logvariance at0within[-4,5] and loglength at1within[-2,3].
Four disjoint prior regions, boundary sets of measure zero, with masses
[4/15,8/45,1/3,2/9]. Conditional transforms rescale only unit coordinates3/4.
Normalized likelihood only, without adding prior density a second time.

Both iso_literal and iso_density; two repetitions10401/10402. Region i uses
seed base+10*(i+1), shared between models but distinct within each model.
Sixteen process workers, one numerical thread each. Per region: dynesty400live,
multi bounds, rslice5, dlogz .02; STRICT250000likelihood calls including
initialization; error <.25, ESS>=1000, finite output and remaining estimate<.02.
No fallback seeds, changed boundaries or automatic budget increases.

Any region failure withholds full recombination for that repetition. Keep its
partial diagnostic arrays, not a final posterior. For four qualifying regions,
logZ=logsumexp(log prior_mass+conditional logZ). Region probability is the
normalized contribution. Multiply normalized within-region sample weights by
that probability; retain repetitions separately. Combined logZ standard error
is the first-order independent-region approximation sqrt(sum((prob*err)^2));
this is a diagnostic approximation, not calibrated coverage.

Within each model compare both recombined repetitions: full16/50/84quantiles
within .15mean interval width; logZ difference<=max(.5,3combined reported errors);
upper loglength>2.9 mass difference<=max(.001,.5mean mass), as earlier. Also
require each of four region probabilities to agree within .03absolute and each
conditional logZ to agree within max(.5,3combined errors). No relative accuracy
claim for tails below the absolute floor. Old400live and800live unpartitioned
comparisons remain separate diagnostic comparisons, never retroactive passes.

Save pre-run hashes, design and environment, complete/partial arrays, strict call
counts, warnings, all outcomes and comparison failures. Verify output hashes and
finite values. No model odds, new-galaxy expansion or new-physics claim.

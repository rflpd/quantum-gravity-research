# One Smaller-Step Trial

Frozen before inference. Run only the three GP branches from the prior pilot,
with the exact saved four starts for each. Keep likelihood, priors, parameter
transformations, data, warmup1000, draws2000, dense mass, tree depth10 and all
qualification thresholds unchanged. Set target_accept=.99 instead of.95;
seeds9901,9902,9903 for NFW, supplied pISO, density-consistent pISO respectively.
Fresh seeds are computational replicates, not matched random trajectories.

Run three processes with four disjoint CPUslots each. Save draws, sampler extras,
final step sizes, inverse mass matrices, versions, seeds, source hashes and all
failures. Preserve the old runner byte-for-byte and resolve its historical hash
to that snapshot. This batch is a predeclared adaptation trial, not permission
to keep increasing acceptance or chain length until gates pass.

Same gates: sampled-parameter rankRhat<1.01, bulk/tailESS>=400, zero divergences,
BFMI>=.3 per chain, tree-depth fraction<.01. Report every branch. No physical
posterior summary for a failed branch, no Bayes factors or significance from
sampled chi-square. A numerical pass remains provisional, not global exploration
proof, model validation, or external confirmation of a scientific finding.

If a branch still fails, stop this adaptation-only strategy and examine a
prior-preserving reparameterization or independently implemented sampler.

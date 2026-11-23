# EPTA Chain Diagnostic Protocol

Before reading numerical summary values, freeze prefix removals at 0%,25%,50%
of rows. Report all three, never select a cut for reference agreement. Report
5/50/95 equal-tail sample quantiles of labelled gw_hd_gamma and gw_hd_log10_A,
plus each of four consecutive equal-size blocks of the original chain.
Check finite labelled columns and original prior support logA[-18,-10],gamma[0,7].

These are descriptive file diagnostics, not qualified posterior intervals or
proof of MCMC convergence. Row ordering/thinning/burn-in are unverified; do not
call blocks independent chains, compute multi-chain Rhat from them, or assign
effective sample sizes before the file processing contract is known.

EPTA2306.16214v1 Table2 DR2new ENTERPRISE+GWB gives logA=-13.94 with deviations
[-0.48,+0.23], gamma=2.71 with deviations[-0.71,+1.18]; prose lower gamma
deviation is0.73 instead. The precise central/interval estimator is not yet
qualified. Do not treat equal-tail quantile differences as a failed physics
test or use those numbers to tune burn-in. No numerical reproduction pass/fail
tolerance is justified without a matched estimator and preprocessing contract.

The paper's production priors are broader in logA than NG15, and DR2new PL
uses9 frequencies, not14. Do not pool their posteriors. The chain format suggests
but does not prove PTMCMCSampler origin; no exact sampler version is established.

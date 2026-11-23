# DDO154 Cross-Method Protocol

New design following the fixed analytic calibration grid; this does not pass
or replace the earlier failed refinement control. No further control seed search.

Fit the same twelve DDO154 points, fixed distance/inclination, original priors
and normalized GP likelihood. Two mean models: iso_literal and iso_density.
For each use dynesty multi bounds, 800 live points, dlogz .02, maxcall 600000,
weight ESS >=2000 and final logZ error <.2. Proposal methods: rslice (5 slices)
and unif. Fresh seeds: rslice 10201/10202, unif 10203/10204, shared across models.
Eight workers, BLAS/OMP/MKL threads one. Maxcall is a soft sampler limit;
any calls >=600000 fails, including overshoot. No automatic cap increase.

Reuse the frozen refinement comparison: all parameter 16/50/84 quantiles
within .15 times the average central interval width; logZ difference <=max(.5,
3 combined reported errors); upper loglength>2.9 mass difference <=max(.001,
.5 times average mass). Each run must also pass its numerical gates.
Compare every pair among four runs for each model (six pairs, including
within-method and cross-method), and separately every new run to both old
400-live runs. Passing absolute tail tolerance does not validate rare tails
below .001. Comparisons are diagnostics, not independent confirmations.

Record protocol, source, identity and previous-result hashes before execution,
package versions, raw weighted samples, failures and all comparisons. Verify
hashes and finite coordinates/logweights/loglikelihood/final estimates afterward;
early logZ-error NaNs remain in raw traces. No model-odds, discovery or expanded
galaxy search claims. Stop and diagnose failures; do not tune gates afterward.

# Prespecified Conditional Shape Check

Freeze this statistic before examining real-data residual rankings. Integrals
and convergence outcomes have been inspected, so this is an exploratory local
protocol, not a blinded preregistration or independent validation.

## Primary Statistic

For a specified stellar-mass shape f and the original published-coordinate
velocity/error vectors y,sigma, define

Ahat = sum(f*y/sigma^2)/sum(f^2/sigma^2)
Tshape = sum[(y-Ahat*f)^2/sigma^2].

The nuisance amplitude is projected out analytically and is deliberately
unconstrained in this discrepancy, even though the physical likelihood retains
positive amplitude and its full original prior. Apply exactly the same projection
to generated replicates. This separates shape mismatch from a pure normalization
offset; it cannot diagnose effects absorbed into amplitude. Do not reinterpret
it as a fitted scientific model, independent holdout score or marginal evidence.

At a fixed known shape under the conditional independent-Gaussian error model,
replicate Tshape has chi-square(N-1) distribution. For unknown stellar parameters,
average the replicate exceedance probability over their full conditional posterior,
using the validated amplitude-marginal integration weights. This posterior
predictive probability is generally NOT uniform under the null and must not be
converted to sigma or treated as a discovery p-value.

At least two selected radii are needed; fewer means statistic unavailable, not
a good fit. Unknown/failed integral qualification also means unavailable, not
an omitted bad galaxy. All153 membership records remain in the output ledger.

## Validation Before Interpretation

1. Code controls: amplitude invariance, zero discrepancy for a pure amplitude
   curve, and seeded known-shape simulations with chi-square moments. These
   test the projection, not posterior predictive calibration.
2. Implement posterior-weighted expectation with both normalizer and numerator
   refinement checks. A stable evidence denominator does not ensure a stable
   discrepancy numerator.
3. Validate posterior predictive behavior using generated datasets, drawing
   latent parameters from the same priors and repeating inference. Keep seeds,
   all failures and sampling uncertainty. Never claim repeated-sampling tail
   calibration from the known-shape unit test alone.
4. Initial output is a model-checking table, not an anomalous-galaxy leaderboard.
   Testing147 informative galaxies requires global calibration before any
   population-level significance statement; unresolved integrals cannot vanish
   from that accounting. No alternate statistic scan in response to results.
5. Investigate gas normalization, radial covariance and geometry using explicit
   sensitivity models before interpreting any discrepancy physically. The frozen
   velocity-quality selection depends on measured velocities; the current check
   is conditional on the selected design, not a complete survey selection model.

Implementation: scripts/sparc_predictive_statistic.py. Tests use noise seed9401
for100000 known-shape curves. No real galaxy discrepancy was evaluated in this
batch. Discovery still requires a specified alternative physical prediction,
independent observations and independent review; RAR shape mismatch alone cannot
establish a quantum-gravity bridge.

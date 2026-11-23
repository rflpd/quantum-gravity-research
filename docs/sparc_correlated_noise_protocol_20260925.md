# Frozen Correlated-Noise Stress Test

This protocol is written before calculating the new probabilities. It tests
misspecification, not a measured SPARC covariance model or new physics.

Use all 32 prior-generated cases in sparc-predictive-control-v1/design.json.
Keep their truth, noiseless curves, marginal errors, radii and latent standard
normal draws (saved noise divided by errors). Do not select or drop cases.

For each case define K_ij=exp(-abs(log(r_i/r_j))/log(2)). Two fixed branches:
R=(1-rho)I+rho*K with rho=0.5 and rho=0.9. The correlation length is one
factor of two in radius. Generate noise=diag(errors)*Cholesky(R)*latent_draw.
Positive ordered radii and rho in [0,1) give positive-definite R with diagonal1.
The rho=0 identity must reproduce the saved independent-noise data.

Analyze both branches with the UNCHANGED independent-error predictive model,
same priors, all six fixed radii, and existing 32/32/128 versus 64/64/256 gates:
both log numerator and denominator changes <.01, probability change <.001.
This deliberate mismatch asks how error correlations affect that diagnostic.
It does not compare two correctly specified fitted covariance models.

Save 64 designs before inference; use up to32 processes with BLAS threads1.
Save every result/failure. Only summarize a branch if all its numerical gates
pass. Report paired mean changes and paired standard errors against original
probabilities, counts below .05/.01, and the probability range. Those thresholds
are descriptive, not calibrated significance. No pattern/strength scan, real
galaxy ranking, anomaly claim, or covariance fitting on observed residuals.

Next: based on these stress results, assess the need for an explicitly specified
covariance-aware likelihood and discrepancy, using synthetic controls first.
Actual galaxy covariance must come from defensible measurement information;
these chosen correlations cannot be treated as estimates for the archive data.

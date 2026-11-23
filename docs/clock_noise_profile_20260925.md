# Training Noise Likelihood And Stationarity Check

The previous real-data summary batch changed the next action and was progress.
This batch evaluates only the same selected training values. Their timestamp
and normalized-value hashes match the previous receipt; late values stay
unconverted. No sinusoid, periodogram or coupling is fitted.

## Model And Checks

Within each site separately, use covariance

    C_ij = sigma^2 [(1-f) delta_ij + f exp(-abs(t_i-t_j)/tau)].

Offset and slope are profiled by GLS. Total variance is profiled by maximum
likelihood, with divisor n (not n-2). Values are numerically scaled by 1e-15;
reported noise sigma is transformed back to fractional units. Scalar Kalman
innovations evaluate covariance whitening and log determinant exactly for this
model. `tests/test_clock_noise_profile.py` checks whitened covariance, determinant
and profiled likelihood against independent dense calculations; passed.

The bounded grid, specified in code before fitting, includes the exact white
boundary f=0 and f=0.05,0.1,0.2,0.4,0.7,0.9,0.99, with tau=600,1800,6000,
18000,60000,180000 seconds. This is a coarse-grid comparison, not a continuous
optimum or complete uncertainty analysis. At f=0, tau is undefined; its stored
600-second placeholder is not a measured correlation time.

Receipt `data/derived/clock-noise-profile-v1/checks.json` retains the entire grid,
source/reader hashes and conditional simulation checks. Reproduce with
`OPENBLAS_NUM_THREADS=4 .venv/bin/python scripts/clock_noise_profile.py`.

## Results

NPL grid best is white noise, sigma=6.49364e-16. Four models lie within delta
negative log likelihood <=2: white; (f,tau)=(0.05,600),(0.05,1800),(0.1,600).
This relative-likelihood neighborhood is NOT a calibrated confidence region.

PTB grid best has f=0.1, tau=600s, sigma=1.61408e-15. White-only negative log
likelihood is worse by 2.6411. Five grid models are within delta<=2, covering
fractions 0.05-0.2 and times 600-1800s. Best tau is at the grid's lower boundary;
the thinned data do not identify shorter correlations. Do not interpret this
small improvement as a significant discovery of a noise process: boundary,
grid selection and parameter-estimation uncertainty are not calibrated here.

## Stationarity Diagnostic

At each near-best grid model generate 2048 stationary Gaussian series on the
actual training timestamps, with its fitted mean trend and scale. Statistic:
absolute log ratio of ordinary sample variances in the two previously fixed
training halves. Same seed across models supplies paired, not independent,
simulation checks. No fitting is repeated within simulations; probabilities
are conditional on each fitted model, not a calibrated composite-null p-value.

- NPL observed statistic=0.40512. All four near-best grid models yield 0/2048
  simulations at least this extreme. Zero observed exceedances does not mean
  zero probability; the conditional Wilson 95% upper bound is about0.00187.
- PTB observed statistic=0.028435. Conditional exceedance fractions are
  0.6440-0.6548; at the best grid model 1323/2048=0.6460.

The NPL stationary model is not adequate to carry forward unchecked. This can
reflect operational changes, non-Gaussian behavior or other noise misspecification;
it does not identify a physical cause. PTB passing this one check does not
validate its complete covariance or instrument response. Neither result is
new physics, a calibrated detection significance or evidence of alpha variation.

## Next Action

Keep the late holdout sealed. Before any signal inference, audit NPL training
dispersion by fixed published daily file boundaries and compare robust MAD to
ordinary scatter, with counts and gaps retained. Consult campaign operational
metadata for documented changes; do not infer an intervention from scatter alone.
Use pre-existing day boundaries, not a change point optimized on a candidate.
Do not clip outliers, flatten variance by hand, or fit extra noise components to
make a signal significant. Record whether the change is concentrated in a few
days or distributed, then decide whether a documented heterogeneous-noise model
can be validated. Cross-site covariance and exact response remain unqualified.

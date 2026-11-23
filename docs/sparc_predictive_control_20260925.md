# Synthetic Posterior Predictive Check

## Result

The frozen shape statistic now has a posterior-weighted implementation. All34
synthetic cases pass the declared numerical checks: two saved controls and32
fresh prior-generated datasets. No observed galaxy residual statistic or ranking
was calculated. This is a conditional simulation check, not new physics.

For the32 prior-generated datasets:

- Mean posterior predictive probability0.46455; sample-based Monte Carlo
  standard error of the mean0.04820.
- Range0.01812 to0.89067;2/32 below0.05 and0/32 below0.01.
- These are descriptive counts, not proof of a uniform null distribution or
  accurate calibration of rare-event tails. Zero counts do not imply zero risk.

The mean is compatible with0.5 at this precision. The run is far too small to
calibrate extreme tails,147-galaxy multiple comparisons or discovery significance.
No significance threshold was selected from these outcomes.

## Calculation

For each stellar shape, evaluate the predeclared amplitude-projected Tshape.
At known shape, independent Gaussian velocity noise gives replicated Tshape a
chi-square(N-1) distribution. Integrate its survival probability at observed
Tshape over the stellar posterior, using the amplitude-marginal likelihood:

Ppp = integral prior(stars)*L_marginal(stars)*SF_chi2(Tshape;N-1) d(stars)
      / integral prior(stars)*L_marginal(stars) d(stars).

Both numerator and denominator are accumulated in log space. Stellar quadrature
weights already integrate the standard-normal priors, so the prior log density
included in the reused log_joint evaluator is removed once, not counted twice.
The result is a posterior predictive probability, not a uniformly distributed
frequentist p-value. It must not be converted directly to sigma.

Refinements(M/L,amplitude,physical-angle):32/32/128 and64/64/256. Acceptance:
both log-numerator and log-denominator changes<0.01, probability change<0.001.
Maximum observed changes1.21e-13,1.21e-13 and3.11e-15 respectively. This easy,
six-radius synthetic design does not qualify more concentrated real posteriors.

For saved seeds9301/9302, new denominators agree with the older synthetic
normalizers within8.19e-7 and7.55e-8. The older values used prior-CDF rather than
physical-angle integration; the small difference is preserved, not tuned away.

## Design And Reproducibility

All32 new cases use fixed seed range9500..9531 and the six-radius positive
gas/disk/bulge design from saved case9301. Independently draw distance and
inclination from their original truncated-normal priors and both stellar M/L
values from their original lognormal priors, then generate Gaussian velocities.
All six radii remain; no observed-velocity selection cut is reapplied. This is
conditional-design simulation, not a full survey-selection simulation.

Script: scripts/sparc_predictive_control.py. Output:
data/derived/sparc-predictive-control-v1/. The design file was written before
inference and records source hash, seeds, truth parameters, noiseless/noise/data
arrays, metadata, expected outcomes and implementation hash. Per-case results
were saved on completion. All34 identities checked;32 worker PIDs recorded.

Command: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_predictive_control`.
All40 SPARC tests pass, including log-weight normalization and scale invariance.
All sessions finished; historical failures and ledger unchanged.

## Next Evidence Batch

Before any real-data ranking, test whether the chosen discrepancy detects a
predeclared synthetic shape perturbation and how it responds to amplitude-only
changes that it is designed to ignore. Reuse paired truth/noise realizations;
freeze perturbation shapes and strengths before computing results. Report all
numerical failures and finite-simulation uncertainty, not just successful cases.
This is a sensitivity test, not an alternative quantum-gravity theory.

Then a single verified real control can receive a descriptive posterior check,
with fresh numerator/denominator refinement. Broad physical interpretation still
requires radial covariance, gas calibration, geometry and selection sensitivity.
The three unresolved bulge cases and other ledger categories remain explicit;
no all-sample significance or independent confirmation is established.

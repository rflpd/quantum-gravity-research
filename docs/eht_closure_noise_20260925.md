# EHT raw closure-product noise gate

## Decision

Do not fit the raw 10-second-labelled data with independent Gaussian closure
product errors. A conditional noise experiment on the April 18, 2021 band-3
network-calibrated data finds strongly non-Gaussian tails for most sampled
cycles. This changes the next action: use a forward visibility noise model
with shared-baseline covariance for injection/recovery, or validate averaging
before using approximate closure likelihoods. No discovery or axion bound.

Previous goal turn was progress (reader/topology checks). This turn adds an
executed noise experiment, source-checked algebra and regression tests.

## Sources and equation convention

Original definition acquired from https://arxiv.org/pdf/2010.00612:
`data/raw/eht-closure-definition-v1/paper.pdf`, 1563707 bytes,
SHA256 591bd1b16df9cc940f846138b09a15c95e5ea0005761cd4f83b8edafb0a0277c.
Unversioned URL is preserved with exact bytes/hash; do not assume future
responses are identical. Original page 2 Eq8 visually inspected.

Use V_AB = [[RR, RL], [LR, LL]], V_BA = V_AB dagger, and

    T_ABCD = tr(V_AB inverse(V_CB) V_CD inverse(V_AD))/2
    C_ABCD = T_ABCD T_ADCB

This follows the original definition and cancels arbitrary nonsingular
station Jones matrices under V_AB -> J_A V_AB J_B dagger. Our three tests
check this cancellation, unity for spatially uniform polarization, and the
vectorized implementation against explicit inverses. Matrix inverses in the
runner are implemented with linear solves; singular inputs are not clipped.

The pinned axion preprint 2311.01565v1 page 6 Eq10 prints a final `li`
subscript rather than `il`. Visually checked against the original definition;
the implementation uses the latter direction, independently checked by the
station-invariance test. This is a convention/transcription warning, not a
refutation of that paper's analysis, published-version audit or new physics.

## Executed experiment

`scripts/eht_closure_noise_gate.py` exits zero with warnings treated as errors.
`tests/test_eht_closure_noise_gate.py`: 3 tests pass.
Authoritative report: `data/derived/eht-closure-noise-v1/report.json`.
Raw source `data/raw/eht-visibilities-v1/05.uvfits` rechecked against SHA256.
No raw changes, averaging or removal of observations.

24666 complete finite positive-weight baseline records form 106671 four-edge
cycles. Select 64 evenly spaced entries from the deterministic time/station
cycle list, without ranking by amplitude, conditioning or apparent signal.
For each selected cycle, use 2048 independent complex-Gaussian perturbations
per measured correlation, seed 20260925. Sigma=1/sqrt(weight) is assumed to
be the error of each real/imaginary component. Both traces within each product
reuse exactly the same four perturbed baselines.

Define a diagnostic rho = smallest singular value / sqrt(2 sum sigma^2).
This is coordinate/calibration dependent, not an observable or significance.
Baseline rho quantiles [min,10%,50%,90%,max]:
[0.00333, 0.40822, 1.92743, 24.51315, 128.16619].
9776/24666 baselines exceed rho=3; only 3/64 sampled cycles have all four
baselines above that illustrative threshold. No data selection is imposed.

51/64 sampled cycles have empirical excess kurtosis >10 in at least one
real/imaginary product component. Across 128 components, std divided by the
halfwidth between 16th and 84th percentiles has median 1.886, 90th percentile
4.259, maximum 10.079. These are finite Monte Carlo diagnostics, not estimates
of guaranteed population moments. Inverse matrices near singularity can make
tails and sample variances unstable even when the observed matrix is invertible.

## Scope limitations

- Measured values serve as plug-in means; they are not a fitted true sky.
- Independent circular thermal noise neglects pipeline-induced correlations.
- Cycles are simulated separately, so this report cannot support a combined
  likelihood. Shared-baseline noise must be drawn once per realization in a fit.
- No physical axion template, plasma model, false-positive calibration or
  injection recovery was completed. The toy uniform-polarization unit test is
  not a physical sensitivity result.
- No basis for claiming the whole EHT release is unusable, or for dismissing
  published scan-averaged analyses based on this raw-data experiment.

## Next batch

Use an explicit polarized source model with the actual UV sampling, initially
within one band so unresolved effective-frequency provenance does not enter
a Faraday comparison. Establish physically admissible source polarization and
inject spatial EVPA modulation; global rotation is a required null control.
Generate noise once for each baseline and reuse it across all derived traces.
Compare raw and justified averaged recovery with plasma-variability nulls.
Do not promote any mass/coupling limit until nuisance sensitivity and coverage
are established. The physics goal remains open; all current processes terminal.

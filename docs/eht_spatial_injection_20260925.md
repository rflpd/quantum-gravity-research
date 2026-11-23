# Spatial polarization injection/recovery gate

## Result and next decision

An executed synthetic-sky experiment using the actual Apr18 band3 UV sampling
and visibility errors does not recover a spatial modulation with the chosen
sparse closure-product detector. The perfectly calibrated, fixed-sky visibility
benchmark has ample separation. Thus this experiment does NOT establish that
EHT lacks sensitivity. It identifies a limitation of our compressed statistic,
sparse selection, training and/or removal of calibration-dependent information.
Do not fit the real data with this detector or claim an axion limit.

Next compare noise-aware full closure traces with products on the same samples,
and quantify what survives station calibration freedoms and source nuisances.
Do not merely enlarge a mass grid or download more data to fix a detector that
has not demonstrated recovery. Full-release and scan-averaged analyses remain
untested; there is no reason to discard these measurements.

## Reproduction and provenance

Runner: `scripts/eht_spatial_injection_gate.py`.
Tests: `tests/test_eht_spatial_injection_gate.py` (3 passing).
Latest output: `data/derived/eht-spatial-injection-v2/` contains report, detector
weights, threshold, calibration scores and independent test scores.
Version1 is the same experiment before adding the analytic visibility benchmark;
both runs produce identical detector results. Raw file05 checksum reverified.
Previous goal turn was progress (conditional noise propagation); this turn adds
a forward source model and executed injection recovery, not just another plan.

Source visibilities use eht-imaging1.3.2's existing Gaussian component routine.
The package's Model.sample_uv calls np.sum(generator), which NumPy2.5.3 rejects.
A local wrapper uses Python sum around the unchanged per-component routine.
No installed package or original data file was edited. Initial unit tests caught
this compatibility error; final tests check flux/physical polarization,
Hermitian reversal and exact reuse of baseline noise for duplicate cycles.
The initial -Werror launch stopped on a library numpy.matlib import deprecation;
the actual completed runs used normal warning handling, with loader logs saved.

## Explicit synthetic assumptions

The positive source is 32 Gaussian components on a 42 microarcsecond diameter
annulus, each 5 microarcsecond FWHM, total0.6Jy, brightness proportional to
1+0.5cos(phi), and local linear polarization fraction0.2. Therefore pointwise
|P|<=I by construction; no circular polarization. Parameters are illustrative,
not fitted measurements of M87. UV coordinate and thermal-error conventions are
inherited from the checked EHT reader; effective frequency remains unresolved.

EVPA(phi,t) = phi + A cos(phi + 2pi(t-t_mid)/P).
A=0.3rad and P=4.8days. This is an axion-inspired spatial modulation, not a
calculated mass/coupling model or GRMHD prediction. Twelve deterministic,
approximately evenly sampled eligible timestamps span11.83h. Up to six cycles
per timestamp give63 complex products (126 real features). No observed signal
amplitudes, residuals or apparent significance guided the time/cycle selection.

Each Monte Carlo draw assigns one complex thermal-noise value per baseline
correlation and reuses it across both traces and all cycles at that timestamp.
Different baselines, correlations and times are assumed independent; actual
pipeline covariance is not supplied. This preserves shared-baseline covariance
in the synthetic experiment but is not a proof of real-data covariance.

Use fixed bounded features z/(1+|z|), z=C-1, to avoid direct use of unstable
closure-product moments. A linear discriminator is trained on512 synthetic
draws per class with a90% full /10% diagonal covariance mixture and1e-10 ridge.
The95th-percentile threshold is set from1024 independent null draws. Test draws
(1024 per hypothesis) are independent of training and calibration. Seed20260926.

## Recovery results

| Test sky | Exceedances /1024 | Fraction | Exact binomial95% interval |
| --- | ---: | ---: | --- |
| Unmodulated null | 39 | 3.81% | 2.72-5.17% |
| Injected time-dependent spatial pattern | 55 | 5.37% | 4.07-6.93% |
| Stationary version of spatial pattern | 36 | 3.52% | 2.47-4.83% |
| Uniform0.3rad rotation | 48 | 4.69% | 3.48-6.17% |

No practically useful recovery demonstrated. These intervals are conditional
on this trained detector and threshold; they do not cover training or source
uncertainty. Uniform rotation leaves the noiseless features unchanged within
4.44e-16, as required. An unrestricted plasma polarization model can reproduce
the injected pattern exactly; sensitivity alone would not identify axions.

## Ideal visibility benchmark

For two fully specified Gaussian visibility models with known identical noise
and perfect calibration, define

    D^2 = sum_baselines,correlations |mu1-mu0|^2 / sigma^2.
    optimal_power(alpha) = NormalSurvival(NormalInverseSurvival(alpha)-D).

This uses sigma for each real/imaginary component, so no extra factor of two.
It is an optimistic simple-versus-simple Neyman-Pearson benchmark using all
baselines at the selected times, not an achievable nuisance-adjusted forecast.
Its baseline set also includes data not used by the selected six cycles.

Injected versus unmodulated: D=41.6093, power rounds to1 at alpha=.05.
Injected versus stationary pattern: D=5.78851, power=.9999829.
Neither value is observed significance. Neither implies axion discovery or
exclusion. The contrast with near-null closure-product recovery motivates an
information-loss and nuisance analysis, not a detection claim.

All processes terminal. No physical data fit, external review or discovery.

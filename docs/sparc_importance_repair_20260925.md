# SPARC Importance Repair

## Outcome

The repair validates the weighting implementation on a known Gaussian integral
and the passing control UGC07089, but does NOT qualify either failed galaxy.
No full-sample expansion or physical inference is authorized by these results.

| Galaxy | Replicate range | Max refinement change | Min high ESS | Outcome |
| --- | ---: | ---: | ---: | --- |
| UGC07089 | 0.000380 | 0.000702 | 34364 | pass |
| IC4202 | not evaluated | not evaluated | not evaluated | boundary curvature fails |
| UGC05716 | 0.1183 | 0.3647 | 44.83 | fails unchanged gates |

UGC07089 high-resolution log integrals are -28.31357,-28.31395,-28.31369,
consistent with the prior-Sobol control (-28.31192,-28.31356,-28.31280).
UGC05716 values -50.74787,-50.68597,-50.80428 differ materially from the earlier
unstable calculation. Neither is a reliable physical significance measurement.

## Method And Reproducibility

Script: scripts/sparc_importance_repair.py. Results and failed-attempt receipt:
data/derived/sparc-importance-repair-v1/. All raw hashes verified and sample hash
retained. Original prior pilot results were not overwritten.

Coordinates are standardized physical distance and inclination, and standardized
log10 stellar mass-to-light ratios. The original truncated-normal and lognormal
priors are unchanged. Three bounded optimization starts (zero and two best of
512 separate Sobol prior draws, seed8101) define a Gaussian proposal. Its
covariance is twice the inverse finite-difference posterior Hessian.

Fresh seeds8201/8202/8203 at2^14/2^16 sample a mixture:20% exact original prior,
80% Gaussian proposal. Full normalized mixture density is used for importance
weights, not the selected component's density. Invalid physical/domain draws
receive zero target mass. The ratio estimator divides by a separately weighted
valid-prior-domain mass estimate, keeping the pilot's domain-conditioning rule.
Finite-sample ratio bias remains; domain estimates are recorded, not clipped to1.

Three galaxy workers, numerical-library threads1 each. Sixteen SPARC tests pass,
including a normalized Gaussian convolution integral (absolute log error<.01),
Hessian control, scalar/vector velocity likelihood comparison and prior tests.
Command: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_importance_repair`.
The script refuses to overwrite results.json.

The first execution aborted while serializing pooled outcomes because IC4202
raised an exception. The retained attempt_failure.json records it. The runner
was changed to return failed-curvature diagnostics per galaxy; no numerical
algorithm or physical assumptions were changed before the successful diagnostic
rerun. A completed program is not a passed integration gate.

## Failure Diagnosis And Next Decision

IC4202 catalogue inclination is90+/-1deg. All three optimizations terminate
at the imposed90deg upper boundary (standardized coordinate -1e-6). The central
Hessian's .001 step crosses the support boundary and evaluates the artificial
out-of-domain penalty, producing enormous spurious eigenvalues. This curvature
failure is an algorithm artifact, not nonphysical galaxy data or a gravity test.
Next repair must use boundary-aware coordinates/curvature or quadrature, not
eigenvalue clipping that conceals crossing the prior boundary.

UGC05716 has a narrow, non-Gaussian nuisance likelihood poorly represented by
one local Gaussian. Its proposal mode has disk log-M/L offset4.456 prior standard
deviations; that fitted coordinate is not a posterior exclusion or anomaly.
Distance and inclination act together through sqrt(D/D0)*sin(i)/sin(i0).
Exploit this exact amplitude dependence to reduce integration dimension rather
than launch unlimited Gaussian-proposal retries. Derive the induced amplitude
prior or integrate the one-dimensional distance dependence conditionally, keeping
inclination limits, density Jacobians and normalizations explicit. Validate the
reduced formulation against the passing galaxy and analytic controls first.

No data deleted, priors widened, nuisance fits promoted to held-out predictions,
new physics claimed or independent physical validation obtained.

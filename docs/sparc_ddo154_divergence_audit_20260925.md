# Divergence Diagnostic Audit

The previous posterior pilot remains immutable and all three GP branches remain
unqualified. This batch evaluated saved states only; no chains were extended or
restarted and no physical posterior estimates were promoted.

## Checks executed

Each GP branch includes every retained state associated with a divergent
transition, plus32evenly indexed nondivergent controls:34NFW,55literalpISO,
175density-consistentpISO states,264total. These are NOT the internal leapfrog
trajectory locations where the energy error arose. That limitation matters when
interpreting a passed gradient test.

The exact prediction-function AST from the immutable posterior script was used
for automatic differentiation, with an independently evaluated SciPy likelihood
for central finite differences. Evaluation used the sampler's unconstrained
coordinates: logits for bounded uniform parameters, identity for the Gaussian
stellar parameter, including the full transformation log-Jacobian.

The design and thresholds were saved before evaluation. Three difference steps
(1e-4,3e-5,1e-5) were checked at every point. Require absolute potential mismatch
<1e-7 and every scaled gradient error |FD-AD|/(1+|AD|)<1e-4. This scale avoids
unstable relative error when a gradient component is near zero.

| GP branch | Max potential mismatch | Max scaled gradient error | Max tested covariance condition number |
|---|---:|---:|---:|
| NFW | 3.67e-10 | 4.16e-6 | 2.35e7 |
| Supplied pISO | 1.59e-10 | 5.82e-6 | 2.60e7 |
| Density-consistent pISO | 8.63e-12 | 9.07e-6 | 1.15e7 |

All pointwise gates pass. Some covariance matrices are substantially conditioned,
but these values alone neither prove nor exclude a numerical cause. The selected
double-precision likelihoods and derivatives agree within the declared tolerances.

## Location evidence

For the supplied pISO branch, divergence-associated states preferentially occur
at longer correlation lengths/higher amplitudes than its other retained states.
For density-consistent pISO, they are more common at lower amplitudes and shorter
lengths. NFW has only two such states, too few for a reliable location pattern.
These comparisons describe an UNQUALIFIED sample for diagnostic purposes only.
They do not estimate actual galaxy noise, identify divergent trajectory points,
or establish the cause of the failures.

## Decision

No demonstrated gradient defect justifies changing the physical model or prior.
A bounded smaller-step adaptation trial is warranted: retain the same likelihood,
priors, starting-region selection, four chains,1000warmup,2000draws and original
qualification gates, changing target acceptance from.95 to.99 for the three GP
branches only. Save final step sizes and mass-matrix information in that trial.
Keep a fresh versioned output and seed set. Do not repeatedly increase acceptance
or sample counts if it fails; then inspect geometry/reparameterization or use
a genuinely different sampler crosscheck. This is the next batch, NOT run here.

Passing the next trial would still be a numerical qualification, not external
validation or proof of a unique global posterior. The reported formula issue
remains a methodological finding; no new physics established.

## Reproduction

Run: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 JAX_PLATFORMS=cpu .venv-sparc-posterior/bin/python -m scripts.sparc_ddo154_divergence_audit`.

Artifacts: `data/derived/sparc-ddo154-divergence-audit-v1/` stores design, sample
and source hashes, individual point gradients at all three step sizes, potential
differences, conditioning, transition acceptance/energy, and location summaries.
Three processes used four CPUs each. All jobs completed; prior sample/source
hashes reverified unchanged. Output directories must remain immutable.

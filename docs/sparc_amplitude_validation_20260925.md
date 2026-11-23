# SPARC Amplitude Validation

## Axis Audit

The predeclared separate-doubling test passes for all three pilot galaxies.
Starting at (stellar M/L,amplitude,inclination) orders (128,64,128), double only
one coordinate group at a time. The M/L order applies to each stellar dimension.
Absolute log-integral changes:

| Galaxy | Stellar | Amplitude | Inclination |
| --- | ---: | ---: | ---: |
| UGC07089 | 7.11e-15 | 0 | 7.78e-6 |
| IC4202 | 4.10e-8 | 0 | 1.58e-7 |
| UGC05716 | 6.89e-6 | 0 | 1.93e-9 |

All are below the fixed0.01 threshold. These are empirical numerical convergence
checks, not formal error bounds. No likelihood, prior, sample or model changed.
Three workers completed, with single BLAS/OpenMP threads. IC4202's audit took
62.74s; the other two about0.52s each. Earlier outputs are preserved.

Command: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_amplitude_quadrature --axis-check`.
Output: data/derived/sparc-amplitude-axis-v1/results.json, including acquisition
receipts, sample hash and all four evaluations per galaxy.

## Seeded Synthetic Check

Two six-radius datasets with gas, disk and bulge components were generated from
the known forward model. Both use distance ratio1.1, disk M/L.55, bulge M/L.75,
and independent Gaussian velocity errors10km/s. Case9301 uses reference
inclination60+/-5deg and generating inclination57deg; case9302 uses reference
90+/-1deg and generating89deg. Noise seeds and full data/noiseless arrays are
retained. There was no residual-based choice of noise or model parameters.

The reduced integral at orders128/64/128 agrees with direct original-parameter
Sobol integration to4.46e-6 and8.10e-6 in log integral. Reduced refinement changes
are4.62e-6 and2.21e-7. Both pass the frozen0.01 method-agreement/refinement and
direct-method replicate/ESS checks. The script requires the real-data axis audit
to pass before it will run.

Command: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_synthetic_validation`.
Script and output: scripts/sparc_synthetic_validation.py;
data/derived/sparc-synthetic-validation-v1/results.json.

This validates numerical integration on two generated datasets, NOT posterior
coverage, parameter recovery, model identification, real measurement covariance
or independent scientific confirmation. Generation and inference share the
forward model; the direct likelihood implementation is separately exercised.
Eighteen existing SPARC unit tests also pass after adding the axis-audit mode.

## Next Evidence Batch

Proceed to the complete labelled local153-galaxy baseline, with at most32 worker
processes, per-process numerical threads1, bounded chunks and per-galaxy saved
results. Keep all difficult galaxies. Evaluate the same three joint resolutions;
flag any change>=0.1 or nonfinite/domain failure rather than dropping rows or
retuning priors. For galaxies passing those checks, use separate axis checks
before treating their integrals as qualified. Preserve computation exceptions
per galaxy and never treat a completed batch as universal convergence.

Use the result to establish a trustworthy conditional baseline, not to rank
galaxies by raw evidence magnitude as anomalies. Statistical interpretation
requires predictive checks and systematic-error sensitivity, particularly gas
normalization, radial covariance and geometry. Observed-velocity-based selection
has not been normalized as a generative selection likelihood. The exploratory
folds are not independent validation and the known empirical RAR is not a
quantum-gravity prediction. The overarching research objective remains unmet.

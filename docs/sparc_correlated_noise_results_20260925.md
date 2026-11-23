# Correlated-Noise Stress Results

The frozen protocol is `sparc_correlated_noise_protocol_20260925.md`. All64
cases completed and passed numerator, denominator and probability refinement
gates with32workers and single-threaded BLAS. All original32 baseline cases
were retained. Input/protocol/implementation/baseline hashes were rechecked
after execution and remained unchanged. No new observed galaxy was scored.

Artifacts: `data/derived/sparc-correlated-noise-control-v1/` contains the design
written before inference,64individual results and summary. Run:
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_correlated_noise_control`.

| Synthetic noise branch | Mean predictive probability | Paired change (SE) | Below .05 | Below .01 |
|---|---:|---:|---:|---:|
| Original independent | .464547 | Reference | 2/32 | 0/32 |
| rho=.5 | .520244 | +.055697 (.008042) | 1/32 | 0/32 |
| rho=.9 | .579080 | +.114534 (.015741) | 0/32 | 0/32 |

Here rho mixes identity with an exponential log-radius correlation kernel;
it is NOT the correlation between every pair of radii. Marginal error variances
are unchanged. Identical saved latent draws and truths pair the three branches.
The inference deliberately retains the original independent-error likelihood.

For this design, positive correlations shift this diagnostic upward. Thus a
numerically stable, large predictive probability cannot by itself establish
that the observation-error model is adequate. This does not measure the actual
SPARC covariance, demonstrate that a physical signal was missed, or calibrate
rare false-positive rates. Only32paired cases and two fixed kernels were tested.

The adaptive real-control calculation also passed; see
`sparc_predictive_crosscheck_20260925.md`. All48SPARC tests pass, including
correlation identity, marginal variances, Cholesky reconstruction, invalid input
rejection, and restrictions on the adaptive tail-bound domain.

## Next bounded batch

Implement the known-covariance synthetic likelihood and shape discrepancy using
Cholesky whitening. Preserve the normalized likelihood determinant and apply
the same whitening to data, shapes and replicates. Check the diagonal limit
against current results, analytic known-shape chi-square moments, and paired
synthetic recovery under these same kernels. Do not fit arbitrary covariance
to a real anomaly to explain it away. Actual covariance inference requires
measurement provenance not provided by this stress test.

The unresolved numerical ledger stays unchanged. No independent external
validation or new physics; the research goal remains open.

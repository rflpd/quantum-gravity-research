# Known-Covariance Recovery

The frozen protocol is `sparc_known_covariance_protocol_20260925.md`.
All64unchanged synthetic cases passed both log-integral and probability
refinement gates using32workers. No new real galaxy was scored.

| Correlation branch | Diagonal-analysis mean | Known-covariance mean | Paired change (SE) | Below .05 |
|---|---:|---:|---:|---:|
| rho=.5 | .520244 | .466347 | -.053897 (.008604) | 3/32 |
| rho=.9 | .579080 | .467923 | -.111157 (.016964) | 3/32 |

Neither branch has a value below.01. The original independent-noise mean was
.464547. Recovery near that mean is a result, not an enforced acceptance gate;
posterior predictive probabilities need not be uniform or invariant under
changes to covariance. These32paired realizations per branch do not establish
rare-tail calibration or detection power for physical alternatives.

The covariance-aware implementation uses Cholesky solves, retaining the full
log-determinant normalization. The same whitened geometry enters the amplitude
likelihood and projected discrepancy. Physical amplitude priors remain positive;
the diagnostic projection remains unconstrained. Nonpositive-definite inputs
are rejected, not repaired with unrecorded jitter. Covariance is supplied and
fixed, not fitted from residuals.

All52SPARC tests pass. Added tests cover normalized likelihood agreement with
SciPy multivariate_normal at several amplitudes, diagonal-limit integrals,
100000known-shape draws' chi-square moments, and invalid covariance rejection.

## Provenance

Artifacts: `data/derived/sparc-known-covariance-control-v1/` includes design,
64individual results and summary. Input cases come unchanged from the earlier
correlated-noise design. Source hashes verified before and after execution.

Run: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_known_covariance_control`.

The previous amplitude implementation was archived BEFORE the new optional
covariance argument at
`data/derived/sparc-correlated-noise-control-v1/amplitude_quadrature_before_covariance.py`.
Its hash matches the prior design's recorded implementation hash. Earlier hash
records are not rewritten; resolve that historical dependency to this snapshot.
The original no-covariance path is retained and passes the regression suite.

## Decision

Known covariance corrects the demonstrated synthetic misspecification effect.
It does not establish which covariance should be used for any actual galaxy.
Before more synthetic variations or a real anomaly scan, audit the existing
published covariance-aware methods and accessible supplementary code listed in
`sparc_covariance_prior_art_20260925.md`. Separate measurement-error covariance
from a fitted process that can absorb physical model discrepancies.

No new physics, no independent external validation, no change to unresolved
numerical cases. All worker sessions completed; the broader goal remains open.

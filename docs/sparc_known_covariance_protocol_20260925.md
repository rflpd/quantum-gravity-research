# Known-Covariance Synthetic Recovery Protocol

Frozen before computing recovery probabilities. Use all64 saved synthetic cases
from sparc-correlated-noise-control-v1, unchanged data, truths, radii and errors.
Set the likelihood covariance to the actual generating covariance
C_ij=error_i*R_ij*error_j. No covariance parameters are estimated or tuned.

With C=L L^T, whiten observed velocities and model shapes by solving Lx=v.
Compute the projected discrepancy in whitened coordinates, and retain the
Gaussian likelihood normalization N log(2pi)+log(det C). The unconstrained
amplitude projection defines the discrepancy only; likelihood integration still
uses the original positive physical amplitude prior. The known-shape replicate
discrepancy remains chi-square(N-1). Stellar posterior weighting uses the new
normalized likelihood and the same original nuisance priors/domain.

Before use, verify diagonal-covariance equivalence to the existing predictive
calculation, normalized amplitude likelihood against scipy multivariate_normal,
and fixed-seed100000 known-shape draws (mean within.04 of5, variance within.2
of10 for6radii). Reject nonsymmetric/nonpositive-definite covariance; no jitter.

Run32/32/128 and64/64/256 stellar/amplitude/angle orders. Both log-integral
changes <.01 and predictive probability change <.001 are required, unchanged.
Use32workers, single BLAS threads. Save design/hashes before inference, retain
all results/failures. Summarize branches only when all numerical gates pass.

Report each branch mean, ranges, descriptive .05/.01 counts, and paired changes
relative to the same data analyzed with diagonal errors. Do not require the
mean to equal.5 or the prior independent-noise baseline: posterior predictive
probabilities are not uniform, and the information geometry changes with C.
No real-galaxy covariance or new physics may be inferred from this exercise.

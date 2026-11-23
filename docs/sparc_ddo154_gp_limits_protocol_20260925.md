# GP Likelihood Limit Check

No new posterior inference. Use all eight cross-method archives, separately.
In each previously frozen loglength bin choose distinct saved rows with minimum
logvariance, maximum logvariance and maximum logweight (ties: first row).
At most144 states. Preserve selected row indices and archive/source hashes.
This is a diagnostic selection, not a probability sample or a new qualification
of failed runs.

Let d_i be measurement variance, residual r_i, GP variance A, and
S=sum(1/d_i), m=sum(r_i/d_i)/S. The constant-kernel limit C=D+A11^T has

    logdet(C) = sum(log(d_i)) + log(1+A*S)
    r^T C^-1 r = sum((r_i-m)^2/d_i) + m^2*S/(1+A*S).

This centered expression avoids subtracting two nearly equal large quadratic
forms. Compute the full normalized likelihood from it, independently of dense
matrix inversion. A=0 returns the diagonal likelihood. This is a check of known
linear algebra and the implemented model, not new physics.

For each selected state:
1. Compare exact constant-kernel formula to dense Cholesky, absolute logL error
   <1e-6. Use the unchanged model mean, isolating covariance evaluation.
2. Compare actual finite-length production logL to a whitened symmetric
   eigendecomposition of I+A D^-1/2 K D^-1/2, absolute error <1e-6.
3. Diagnostic-only limits outside the inference prior: set logvariance=-16 and
   compare production logL to diagonal; set loglength=8 and compare production
   logL to exact constant-kernel formula. Absolute errors <1e-6. Never interpret
   these changed parameters as posterior draws or silently change the prior.
4. Report actual finite-length minus constant-limit logL. It need not be small.
   Set E=L^-1(C_actual-C_constant)L^-T, C_constant=LL^T, eta=||E||_2.
   When eta<1, the absolute logL difference is bounded by
   .5*[n*(-log(1-eta)) + Q_constant*eta/(1-eta)].
   Check this bound with1e-6 numerical slack. eta>=1 means this particular
   bound is unavailable, not that the actual covariance is invalid.

Retain all failures; no tolerance adjustment or posterior refit in this batch.
Finite test coverage cannot prove global numerical accuracy or mode exploration.

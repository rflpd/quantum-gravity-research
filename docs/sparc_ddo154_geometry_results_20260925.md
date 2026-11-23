# DDO154 Forward-Model Geometry

## Main Result

The supplied literal pISO formula has a concrete large-core mass/concentration
degeneracy visible at selected high-mass diagnostic states. This is known-model
geometry, not new physics and not a globally qualified posterior explanation.
The selected density-consistent states do not lie in that same large-core limit.
Do not transfer the literal-model diagnosis indiscriminately to both formulas.

With f(x)=1-atan(x)/x and x=r*c/R200, the large-core limits are

    density: Vh^2 = 100*H^2*c^2*r^2/(3*f(c)) + higher-order terms
    literal: Vh^2 = G*M*c^2*r/(3*R200^2*f(c)) + higher-order terms.

Thus the density expression loses leading-order mass sensitivity in this limit;
the literal expression depends mainly on the combination M^(1/3)*c^2/f(c).
The different radial powers also reproduce the previously identified constant-
density versus supplied-formula distinction. These deductions do not imply
that either asymptotic expression can replace the exact model over all radii.

## Saved-State Checks

Selected16actual archived rows: inverse weighted empirical mass quantiles
.16/.5/.84 and maximum-weight row for each model/repetition. All are diagnostic
states from unqualified runs. Analytical total-speed mass/concentration
derivatives agree with two finite-difference steps: maximum scaled discrepancy
8.71335e-7, below fixed1e-4gate. All18asymptotic model/fixture comparisons pass
(nine concentration/core-size fixtures, two formulas).

Literal high-mass examples:

| Seed/state | logM | xmax | Maximum asymptotic Vh^2 relative error | Fixed-GP weak/strong Jacobian singular ratio |
|---|---:|---:|---:|---:|
|10401 mass84row|11.9432|.07993|.00383|.00326|
|10401 maxweightrow|12.5691|.02175|.000284|.000486|
|10402 mass84row|11.2145|.19180|.02198|.00912|
|10402 maxweightrow|11.9531|.06342|.00241|.00244|

These weak directions are quantitatively compatible with difficult mass/
concentration-tail exploration. Their true posterior weights and total effect
on quantile uncertainty are not established by this local calculation.
Lower-mass literal states have xmax~.65to1.62 and cannot uniformly use the
large-core approximation.

All eight selected density-consistent states have xmax2.72to4.37; large-core
Vh^2errors are3.46to8.19, so the approximation is invalid there. Their fixed-GP
singular ratios are .141to.527, without the extreme two-column degeneracy of
the literal high-mass examples. This does not establish global identifiability:
stellar M/L and GP parameters were held fixed in the Jacobian, and local
derivatives do not characterize the full posterior.

Whitening with GP covariance can change the singular-value ratio in either
direction. A larger ratio does not imply that adding noise created information;
absolute singular values and nuisance freedoms also matter.

## Region-Probability Precision

Applied J=diag(p)-p*p^T to nominal conditional logZ uncertainties, retaining the
covariances induced by probability normalization. For the density model's
region0difference -.0532404, nominal combined standard error is .0308624:
standardized difference -1.72509. Other density regions have magnitudes <=1.074;
literal regions <=1.802. These are numerical diagnostics, not discovery sigma
levels or calibrated p-values. The earlier .03precision gate remains failed;
the calculation argues against treating that failure alone as proof of bias.

## Verification And Records

`data/derived/sparc-ddo154-geometry-v1/` retains source/input hashes, selected
archive row indices, parameters, exact/approximate checks, Jacobian singular
values/directions and region probability covariance matrices. Input archives
match their prior SHA256 receipts; source/input hashes reverified after execution.
Runner `scripts/sparc_ddo154_geometry.py`; frozen protocol in the matching
`geometry_protocol_20260925.md` document. No fitting, downloads or prior changes.

82SPARC tests discovered:80pass,2mpmath-dependent skips in isolated environment.
New tests verify small-x functions, asymptotic mass scaling and normalization-
constrained probability covariance. All jobs finished. No external review or
new-physics discovery; quantum-gravity objective remains unmet.

## Next Bounded Decision

Before any new sampler run, follow a finite set of prior-respecting displacements
along the literal model's derived large-core combination at the selected high-
mass states. Compare exact predicted curves, not just derivatives. Record when
the concentration prior boundary prevents continuation; never clip to it or
alter priors. Use fixed covariance only to measure curve separation, not to
construct confidence intervals or assign physical significance.

This can determine whether a finite mass change leaves the predicted curve nearly
unchanged and whether the prior, rather than the observed radial range, truncates
that direction. If so, document the limitation in the review packet and stop
trying to turn this dataset/model into a precise halo-mass correction. No automatic
new sample grid: the publication's actual production-code question and externally
reviewed correction remain distinct from this limited local impact study.

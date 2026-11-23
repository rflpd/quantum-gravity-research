# Approved follow-up: steps1-5

2026-09-22. User approved all five follow-up steps. Keep v1 immutable.

1. Investigate calibration covariance compatibility using original repository
   history, readmes and numerical representation diagnostics. Never infer an
   additive calibration covariance merely from a filename or clip an indefinite
   difference to make a fit possible. An unresolved provenance requirement must
   remain unresolved, not be called completed.
2. Independently implement the released SN likelihood prescription, using
   Astropy distances and direct covariance precision projection rather than v1's
   quadrature/triangular likelihood. Compare a fixed grid Omega_m=0.25,0.30,
   0.331575777,0.334,0.40 and the optimum. Check a one-dimensional flat-prior
   posterior against the original published chain; no new SN significance test.
   Numerical agreement target1e-6 in chi-square and1e-5 in optimal Omega_m.
   Do not assume posterior-vs-profile explains the existing discrepancy.
3. Freeze a follow-up predictive contract AFTER metadata/provenance checks but
   BEFORE inspecting the new probe's residuals. Keep the one v1 model and its
   BAO-trained parameters; no model or sample shopping. Account explicitly for
   calibration uncertainty and disclose unresolved old SN calibration confounding.
4. Prefer a distinct observable to another overlapping SN compilation. The
   author-maintained cosmic-chronometer release is the first feasibility target.
   Inspect covariance recipe, sample provenance and known prior art. Only run a
   test if its required inputs are available and meaningful predictions survive
   its nuisance freedom. Old observations newly used here are not newly acquired
   by astronomers, truly blind data, or automatically independent in all errors.
5. Advance only a model with a prespecified reproducible predictive improvement
   robust to calibration. Otherwise retire this candidate from discovery pursuit,
   not all scalar-field theories. An unresolved input gate cannot certify success.

Bounds for this approved batch:64MiB new source payload,50MiB compressed retained
sources,100GiB free floor, parent10GiB acquisition ceiling. Starting cumulative
2,316,617,622bytes. Metadata, original likelihood source (read, not executed),
one compact original SN chain, and compact chronometer data/recipe only. No
installs, author contact, paid work or bulk catalog downloads. At most32 process
workers with native threads1. Up to4096 simulation cases if justified by the
new frozen contract, not additional v1 simulations to chase its p-value. One
hour computation cap; preserve failures and report partial steps honestly.

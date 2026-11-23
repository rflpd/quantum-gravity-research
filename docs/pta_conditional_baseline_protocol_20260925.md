# Conditional PTA Baseline Protocol

Written before evaluation of the parameter grid. This is a conditional
compressed-data calculation, not a validated reproduction or a discovery test.

Source: NG15 evidence paper 2306.16213v1, Appendix B Table 1. Variance parameter
log10 bounds [-18,-8] map to RMS log10 bounds [-9,-4]. The transformation is
linear in these log coordinates, so the reference density in log10 RMS is
constant 1/5 within its support. It contributes only an additive likelihood
constant for a fixed set of bins. No additional amplitude Jacobian belongs in
the log-RMS KDE evaluation. This establishes the original production prior;
preservation in the 2026 rerun remains an explicit unverified assumption.

Use only HD-only corrected v2.0.0 KDE, first 14 bins, fixed by published
convention before fitting. Variable-slope baseline priors are uniform log10 A
in [-18,-11] and gamma in [0,7], as in the production table (not tutorial's
[-18,-14] amplitude prior). Year = 365.25 days, explicitly fixed here.

Use midpoint rectangular quadrature at 350x350 and 700x700 points, with the
inspected Ceffyl bin lookup and grid-spacing constant. Normalize in log space.
Report 5/50/95 percentiles, posterior mass for any predicted log RMS below -9,
and mass within 0.1 of each parameter-prior edge. Compare with a labelled
support-restricted calculation rejecting any out-of-support prediction.
Do not silently replace the official low-power clamping convention.

Numerical convergence criterion: each reported quantile must change by less
than 0.02 in its parameter's units on refinement; floor-mass change <0.005.
Failure means unresolved quadrature, not new physics. This tolerance is only
for numerical integration, not agreement with a published parameter posterior.
No matched corrected timing-posterior reference has been qualified.

No model comparison, selected-bin scan, curvature fit, or tension significance.
A slope unlike 13/3 need not contradict GR: astrophysical populations, finite
source counts, noise and compression assumptions remain relevant. No independent
validation is supplied by agreement between local implementations.

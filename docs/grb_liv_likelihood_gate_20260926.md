# GRB spline likelihood decomposition

## Bounded result

For all32bursts, linear log10(E_QG/GeV)={14,16,18,20} and quadratic
{6,8,10,12}, the released spline likelihood's scale dependence is reproduced
by holding the fitted timing residual fixed and varying ONLY its error model.
This is a local implementation finding, not a new physical signal, externally
reviewed criticism, or reproduction of the published population limits.

Runner: `scripts/grb_liv_likelihood_gate.py`.
Report: `data/derived/grb-liv-likelihood-gate-v1/report.json` (256evaluations).
Pinned source commit and data are in `grb_liv_spline_gate_20260926.md`.
All37input SHA256 values reverified before execution.

Five explicitly reviewed function definitions were AST-extracted from the
author script: flatuniverse, k_factor_function, fit_int_spline, LIV_lag,
loglike. No top-level code, sampler, imports or author output writes executed.
An independent NumPy/SciPy implementation uses the same underlying spline and
quadrature libraries, so this is not an independent numerical-library check.

## Quantitative checks

- Independent likelihood vs author functions: max absolute difference4.27e-13.
- Replacing refitted residual by no-LIV residual: max loglike difference7.93e-13.
- With energy errors disabled: max loglike change across tested scales5.01e-13.
- With energy errors propagated through TOTAL fitted-lag derivative: max
  loglike change9.24e-13.
- Original likelihood change relative to the no-LIV baseline ranges from
  -54.5491 to+0.429027 across the256evaluations.

These maxima are fixed-grid diagnostics, not confidence intervals or global
statements over the extremely wide author prior. Low-scale numerical
cancellation may require special handling in any full replay.

## Mechanism and limits

At a fixed redshift write total predicted lag as s(E)+A*(E^n-E0^n), where
s is the freely refitted intrinsic spline. The shift in s can absorb the
polynomial propagation term. The source code sets

    variance = lag_error^2 + [LIV_lag_derivative(E)*energy_error]^2.

Thus the Gaussian normalization and residual weighting depend on A even when
the fitted mean does not. The stored report separates both terms. Keeping
residuals fixed does not mean the quadratic likelihood term is fixed: its
denominator still changes.

If energy uncertainty belongs to the SAME latent energy in both intrinsic
and propagation terms, elementary first-order propagation instead uses the
derivative of their sum. The two derivative shifts then cancel as well. This
motivates the total-derivative control but is not a completed generative model:
bandwidth versus energy-measurement uncertainty, cross-channel covariance,
source selection, reference-band errors and spline-estimation uncertainty
still need qualification. Do not substitute this control as a new likelihood
or publish a replacement bound from it.

Three focused tests pass: polynomial and derivative cancellation evaluated
also between sample energies; Gaussian normalization alone can change a
likelihood with unchanged mean; scalar Gaussian reference calculation.

## Prior-art boundary and next step

Bounded web searches for the paper identifier with spline/uncertainty criticism
and GRB spline degeneracy returned no verified direct prior critique. That
does NOT establish novelty. Polynomial nuisance degeneracy is elementary.
The paper https://doi.org/10.3847/1538-4357/ae3374 itself recognizes intrinsic
model uncertainty; current checks concern its released implementation.

Next inspect the original measurement extraction (Liu2022,
https://doi.org/10.3847/1538-4357/ac81b9) to establish the meaning of the energy
error column. Check published versus preprint conventions and, if warranted,
prepare a compact UNSENT reproducibility note with the precise conditional
finding. No external contact. Do not begin a new-physics posterior campaign
before this inference issue is resolved. All processes terminal; goal active.

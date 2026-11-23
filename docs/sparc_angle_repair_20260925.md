# Inclination-Tail Audit And Repair

## Verified Numerical Cause

Prior-CDF Gauss-Legendre quadrature missed important rare-inclination contributions
to the induced amplitude prior for CamB and UGC08837. Adaptive integration in
physical inclination with the SAME normalized truncated-normal prior confirms
the discrepancy. This is an integration artifact, not a new gravitational effect.

At the nominal-M/L amplitude likelihood peak:

| Galaxy | Amplitude | Old CDF256 log density | Adaptive log density |
| --- | ---: | ---: | ---: |
| CamB | 0.5526314 | -27.4502693 | -20.6028424 |
| UGC08837 | 0.6925690 | -35.0987782 | -23.0904660 |
| UGC07089 control | 0.7971479 | -1.8559125 | -1.8559068 |

The adaptive integrand peaks at inclination33.20deg and46.32deg for the two
failed cases, well into their respective65+/-5deg and80+/-5deg prior tails.
These are numerical integrand peaks at fixed nominal M/L, NOT posterior parameter
estimates or exclusion significances. No priors were widened or refitted.

## Independent Formulation Check

The physical-angle fixed quadrature integrates over[0,90]deg with the truncated
normal density explicitly in its weights. Adaptive scalar quadrature computes
the same prior using a log-scaled kernel and exact amplitude Jacobian. Tests
cover normalization including edge-on priors and fixed-versus-adaptive agreement.

Fixed audit grid:11 equally spaced amplitudes0.25..1.5 plus the nominal-M/L
likelihood peak, for each of the two affected galaxies and the control. Physical
angle order256 versus adaptive log-density maximum differences are4.34e-12,
1.56e-7 and3.20e-14 respectively. Tightening adaptive tolerance from1e-9 to1e-11
changes log densities by at most1.43e-14. These checks apply to the tested grid,
not every possible parameter value or every galaxy.

## Full Conditional Integral Repair

Keeping all data, priors, stellar quadrature and the empirical RAR fixed, replace
only the inclination integration formulation. Refinements at orders
(M/L,amplitude,inclination)=(64,64,128),(128,128,256),(256,128,256) give:

| Galaxy | Revised log integral | Change from old finest | Maximum refinement change |
| --- | ---: | ---: | ---: |
| CamB | -22.0476103 | +1.2465464 | 1.07e-14 |
| UGC08837 | -34.3133053 | +0.9179023 | 1.43e-14 |
| UGC07089 | -28.3138317 | +0.0000106 | 7.11e-15 |

The two old failures now pass this separately recorded repair's<0.01 refinement
criterion. Historical full-baseline statuses remain unchanged. Near-roundoff
refinement differences do not prove near-roundoff absolute accuracy.

## Reproducibility

- Prior audit: scripts/sparc_angle_prior_audit.py;
  data/derived/sparc-angle-prior-audit-v1/results.json.
- Full repair: scripts/sparc_angle_repair.py;
  data/derived/sparc-angle-repair-v1/results.json.
- Both verify raw receipts/sample hashes; repaired implementation hashes saved.
- Original amplitude-quadrature implementation copied BEFORE its optional
  prior_factory argument was added, to
  data/derived/sparc-angle-prior-audit-v1/amplitude_quadrature_before_factory.py.
  Its SHA matches the original full-baseline provenance. Default behavior is
  unchanged; the repair explicitly selects PhysicalAnglePrior.
- Twenty-six SPARC tests pass, including all previous tests. All sessions finished.

Commands use OPENBLAS_NUM_THREADS=OMP_NUM_THREADS=MKL_NUM_THREADS=1 and
`.venv/bin/python -m scripts.sparc_angle_prior_audit` or
`.venv/bin/python -m scripts.sparc_angle_repair`.

## Next Decision

Five stellar-integration failures remain unresolved. Eight other original coarse
failures still await explicit refined-policy qualification. Before any predictive
interpretation, cross-check the apparently qualified integrals with the independent
angle formulation: resolution agreement within one quadrature family can miss
tail mass. Do not assume all132 earlier passes are immune to this failure mode.

For stellar integration, retain the same priors and first test adaptive
one-dimensional stellar integration on NGC2403 plus the passing control. Do not
perform unlimited uniform grid doublings. The frozen predictive protocol remains
unexecuted on real residuals; integration accuracy alone is not a complete
observational model or evidence for a quantum-gravity theory.

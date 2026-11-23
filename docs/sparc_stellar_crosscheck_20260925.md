# Stellar Cross-Rule Check

## Result

The adaptive result is cross-checked with a distinct fixed stellar quadrature.
NGC2403, NGC5055 and control UGC07089 pass all declared numerical gates. NGC5055
is newly repaired; its old failure is preserved. The calculations share the
forward model and inner amplitude/angle integration, so this is an outer-rule
cross-check, not an independent scientific confirmation.

| Galaxy | Fixed/adaptive log-integral difference | Last fixed-order change | Adaptive change |
| --- | ---: | ---: | ---: |
| NGC2403 | 1.19e-6 | 7.83e-4 | 1.14e-13 |
| NGC5055 | 1.26e-9 | 2.66e-5 | 0 |
| UGC07089 | 2.13e-14 | 1.07e-14 | 6.04e-14 |

All three differences must be<0.01. The refined adaptive relative-error estimate
and relative omitted-tail bound must each be<1e-6. These rules were implemented
before inspecting outcomes. Fine-grid agreement is not a total-error proof.

## Method And Provenance

- Script: scripts/sparc_stellar_crosscheck.py.
- Results: data/derived/sparc-stellar-crosscheck-v1/results.json.
- Fixed Gaussian stellar orders512,1024,2048, with physical-angle order512 and
  amplitude order128. No physical priors or data changed.
- Adaptive stellar bounds[-32,32] and[-48,48], inner orders64/256 and128/512.
  The omitted-tail bound uses the normalized Gaussian likelihood upper bound,
  not an assumed extrapolation of the sampled likelihood.
- Raw receipts verified and sample hash retained. All earlier failures and
  results unchanged. Twenty-eight SPARC tests pass. All sessions finished.
- Command: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_stellar_crosscheck`.

Component inspection of the original rotation files confirms NGC2403, NGC5055
and UGC07089 have no bulge component. UGC02953, UGC05253 and UGC09133 have nonzero
bulge contributions and remain unresolved; no absent-bulge approximation was
applied to them.

## Next Bounded Batch

The next stellar repair needs joint disk/bulge priors. Keep both positive
lognormal stellar components and normalized amplitude prior. Use a bounded
two-dimensional adaptive strategy or nested one-dimensional integration, with
explicit tail bounds, inner error propagation and a two-component synthetic
control. A one-dimensional success cannot qualify the bulge cases.

Before predictive interpretation, cross-formulation checks of previously
qualified galaxies remain necessary because the inclination-tail issue can
escape same-family refinement. The132 earlier passes and eight high-resolution
stable coarse failures retain their existing status pending that audit.

There is no observed predictive residual ranking, new empirical law or
quantum-gravity claim. These repairs improve the reliability of a known-physics
baseline; scientific model criticism still requires the frozen predictive
protocol, calibration, systematic-error checks and independent validation.

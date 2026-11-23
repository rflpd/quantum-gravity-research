# PTA Spatial-Nuisance Sensitivity Results

## Outcome

The preceding goal turn was progress: first conditional fit and tests completed.
This batch completed a bounded reference search and a preregistered nuisance
sensitivity check. The nominally narrow HD-only slope inference does not remain
narrow when additional spatial components are allowed. No new physics inferred.

## Reference Audit

Snapshots and SHA256 receipts: `data/raw/pta-reference-audit-v1/`, acquired by
`scripts/pta_reference_audit_sources.py`. Four JSON payloads retained.

- Release21844115 API lists only `ceffyl_data.zip`; no separate production
  configuration or direct power-law chain is attached there.
- Companion repository commit a3e8b877 dates to 2025-08-11, predating the
  2025-10 sampler correction; it is not a corrected-run configuration.
- [Maintainer issue72](https://github.com/andrea-mitridate/PTArcade/issues/72)
  links the corrected release and reports small changes for standard HD/CURN
  spectra, with larger effects on multi-free-spectrum models. No comments or
  additional reference/configuration links appeared in its API snapshot.
- [Erratum institutional abstract](https://cris.bgu.ac.il/en/publications/erratum-the-nanograv-15-yr-data-set-constraints-on-supermassive-b/)
  reports unchanged central astrophysical conclusions. This is not a substitute
  for reading the full erratum or obtaining the exact corrected configuration.

No matched corrected direct posterior was located in this bounded search.
That does not establish none exists anywhere. Keep the prior-preservation
assumption explicit. Stop repeating these same endpoints absent new evidence.

## Fixed Comparison

Protocol: `pta_spatial_sensitivity_protocol_20260925.md`, written before run.
Command: `.venv/bin/python scripts/pta_conditional_baseline.py --spatial-nuisance`.
Results: `data/derived/pta-spatial-sensitivity-v1/results.json`.
The released HD marginal includes simultaneous HD, monopole, dipole and
uncorrelated common processes upstream. Same observations as baseline; never
combine as independent measurements or compute a difference significance.
Its own frequencies were used, first bin1.9756206614927734e-9 Hz.

700x700 quadrature, 5/50/95 conditional percentiles:

| Treatment | log10 A | gamma |
| --- | --- | --- |
| Official lower clamp | [-15.8327, -14.4454, -14.0257] | [2.2965, 3.5259, 5.1505] |
| Explicit support restriction | [-14.8679, -14.3931, -14.0112] | [2.4084, 3.4563, 4.4873] |

With official clamping, 13.2006% of probability mass has at least one predicted
RMS below the reference-prior floor, versus 0.003286% for the HD-only baseline.
Thus the small boundary sensitivity of the original fit does not generalize.
The support-restricted result is a changed analysis, not the uniquely correct
repair or proof of robustness. Both conditional intervals contain 13/3.

Median shifts relative to HD-only: log10 A -0.2470, gamma +0.2757.
No sigma or Bayes-factor interpretation is licensed. Grid refinement passes
frozen criteria: largest quantile change <0.000456 and floor-mass change
0.00003475. Numerical stability does not remove physical-model dependence.

Eight tests pass, including vector-to-pinned-upstream agreement on both actual
HD and joint-spatial 14-bin inputs. No independent scientific validation.

## Next Decision

Do not promote the HD-only slope into a departure from GR or begin a flexible
quantum-gravity spectral scan. The nuisance check already undermines that route
as a clean anomaly test. Preserve this negative result and all small inputs.
Next assess an independently released PTA spectrum/likelihood and its pulsar
overlap before any cross-array claim; seek a reproducible baseline first.
Do not multiply PTA posteriors without accounting for shared pulsars, shared
signal and analysis priors. Full research goal remains active and unachieved.

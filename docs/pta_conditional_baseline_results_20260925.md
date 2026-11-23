# Conditional PTA Baseline Results

## What Changed

Previous goal turn made progress by identifying the 14/30-bin mismatch.
This batch obtained the production-prior source and executed the first
conditional fit under the prewritten protocol, rather than another source-only
gate. No discovery or independently validated inference is claimed.

## Source And Assumptions

Retained https://arxiv.org/pdf/2306.16213v1 (3,095,832 bytes), SHA256
`3a33495ae465768f832d5e55efff0769a6a6c41564ce8714e3f51ba929785aeb`.
Acquisition script: `scripts/pta_production_source.py`; receipt and paper under
`data/raw/pta-production-source-v1/`. Appendix B Table 1 confirms the variance
log-prior [-18,-8] and variable-slope amplitude prior [-18,-11], gamma [0,7].
Thus RMS log-prior is uniform [-9,-4]. This is not inferred from grid bounds.
The tutorial's narrower amplitude prior is not used.

We have not verified that the corrected rerun preserved every production
setting, nor qualified a corrected direct timing posterior. The fit assumes
the original reference prior remains applicable. KDE frequency factorisation
and nuisance marginalization remain approximations; selecting 14 marginals
from a 30-bin free-spectrum fit is not identical to a direct 14-bin timing fit.

## Conditional Results

`scripts/pta_conditional_baseline.py` uses HD-only corrected KDE, bins 1-14,
and deterministic midpoint quadrature. Protocol:
`docs/pta_conditional_baseline_protocol_20260925.md`.
Machine-readable results: `data/derived/pta-conditional-baseline-v1/results.json`.

700x700 grid, official low-power clamping, 5/50/95 percentiles:

| Parameter | 5% | Median | 95% |
| --- | ---: | ---: | ---: |
| log10 strain amplitude | -14.4610 | -14.1984 | -13.9669 |
| spectral slope gamma | 2.6466 | 3.2501 | 3.8873 |

These are conditional equal-tail intervals, not total systematic uncertainties.
Probability mass with any predicted RMS below prior floor: 0.000032859
(0.003286%). Mass within 0.1 of any parameter-prior edge: 2.35e-11.
Explicit support restriction shifts slope median by about 0.0000153 and its
95th percentile by about 0.000126. This particular boundary convention is not
driving the result; it does not validate other assumptions.

Refinement from 350x350 to 700x700 changes amplitude quantiles by at most
0.000670 and slope quantiles by at most 0.000237 across both boundary treatments.
Floor-mass change is 8.45e-7 or less. All predeclared numerical criteria pass.
No published-reference agreement criterion was set or claimed.

Seven tests pass across `test_pta_conditional_baseline` and
`test_pta_evaluator_contract`, including new vector evaluator comparison to
the actual pinned upstream function on 14-bin inputs. Internal numerical
agreement is not independent scientific review.

## Interpretation And Next Step

Do not turn the slope's location relative to 13/3 into a GR violation or a
quantum-gravity claim. A real finite astrophysical population need not follow
the idealized circular, GW-driven ensemble spectrum exactly, and unresolved
noise/compression assumptions may shift inference.

Next qualify a direct production reference/configuration for the corrected
release, or explicitly establish that none is publicly available after a bounded
source search. Do not add curvature parameters or cherry-pick bins first.
The scientific value of this batch is a reproducible baseline with measured
numerical/boundary sensitivity, not the discovery of new physics.

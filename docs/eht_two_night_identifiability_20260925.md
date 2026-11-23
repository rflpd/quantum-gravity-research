# Two-night temporal identifiability

## Decision

Do not proceed to an empirical axion limit using a fixed nightly polarization
map. In the illustrative4.8day model, apparent temporal sensitivity depends
strongly on excluding ordinary within-night spatial-polarization drift. This
holds in the full eligible two-night dataset, not just the previous sparse test.
The outcome is conditional synthetic-model evidence, not a discovery, actual
constraint, universal no-go, or reason to delete the data.

Next obtain a defensible source-variability/calibration model from the release
paper and relevant primary analyses before selecting any further physical fit.
Do not remove plausible drift nuisances just to recover sensitivity. If their
size/correlation cannot be justified independently, this particular period and
signal-amplitude study should remain closed to empirical claims. Other periods,
source models, campaigns and additional bands are not ruled out by this test.

## Work and provenance

Previous goal turn was progress (trace comparison and calibration projection).
This batch executes a two-quadrature coherent oscillation comparison using both
2021 band3 files02 and05. Raw SHA256 checks pass; metadata and loader warnings
are retained. No real visibility amplitude residuals are fitted.

- Runner: `scripts/eht_two_night_identifiability.py`.
- Sparse24time report: `data/derived/eht-two-night-identifiability-v1/report.json`.
- Full report: `data/derived/eht-two-night-identifiability-full-v1/report.json`.
- Both directories retain projected signal and nuisance matrices in NPZ.
- Reproduce full run with `--all-times --output <new-version-directory>`.
- Three new tests cover added-nuisance monotonicity, arbitrary phase rotation,
  and exact equivalence of cached visibility slices to individual evaluations.
  The preceding14-test combined run passed, and the final3-test module passes
  after adding the caching test (15 distinct tests across these modules).

The established eht-imaging Gaussian component model and previous calibration
Jacobian are reused. Source visibilities/derivatives are cached for all UV rows
per night to avoid regenerating identical source parameters at each timestamp.
No installed packages, raw data or past results were altered.

## Model and comparisons

Retain the illustrative0.6Jy,42microarcsecond annulus,20%local polarization and
diagonal thermal covariance. Linearize at zero injected amplitude. At each
timestamp, project out arbitrary complex2x2 station Jones matrices using the
previous verified Jacobian. Both cos(phi) and sin(phi) spatial-EVPA derivatives
are retained. The oscillation has two quadratures (unknown phase), fixed4.8day
period, and assumed coherence across the two2021 nights.

Nuisance comparisons after station projection:

1. No additional spatial nuisance (label `none` does NOT mean calibrated data).
2. A shared stationary cos/sin spatial pattern across both nights.
3. Independent stationary cos/sin amplitudes on each night.
4. Independent constant and linear-in-time cos/sin amplitudes on each night.

Nuisance4 permits an ordinary local EVPA pattern to drift. This is a physically
admissible local alternative, not an empirically established plasma model. No
amplitude prior on those drifts is imposed. A coherent axion-inspired oscillation
over only a small fraction of a cycle resembles constant-plus-linear drift.

Compute F = G_perp^T G_perp after nuisance projection. Its two eigenvalues give
the most/least locally identifiable oscillation phase directions. Epoch changes
rotate quadratures and preserve eigenvalues. The per-night stationary-profiled
matrices add to the jointly profiled matrix; this equality is asserted in code.

## Coverage

Full mode keeps timestamps with at least6 complete finite-positive-error
baselines. This is a deterministic geometric/error-availability criterion,
not a cut on observed amplitudes or apparent signal.

| File/night | Eligible timestamps | Baseline records | Time span |
| --- | ---: | ---: | ---: |
| 02, Apr13 | 938 | 12058 | 7.7944h |
| 05, Apr18 | 1410 | 23407 | 11.8306h |

"Full" means all such eligible timestamps in these two files, not all EHT data,
not continuous exposure, and not inclusion of records with missing correlations.
Zero INTTIM metadata and pipeline covariance limitations remain unresolved.

## Results

Full-data local information eigenvalues:

| Spatial nuisance | Smaller eigenvalue | Larger eigenvalue | Formal0.3rad distance range |
| --- | ---: | ---: | --- |
| None, station Jones still free | 89175.400 | 175453.764 | 89.59-125.66 |
| Shared stationary pattern | 1194.603 | 1886.557 | 10.37-13.03 |
| Separate nightly stationary patterns | 903.455 | 1445.616 | 9.02-11.41 |
| Separate nightly patterns plus linear drift | 4.304 | 6.308 | 0.622-0.753 |

The distance column is0.3sqrt(eigenvalue), a local derivative diagnostic, NOT
observed significance or nonlinear finite-amplitude power. It assumes the
synthetic geometry and source polarization, and cannot justify a measured
sigma level or a mass/coupling bound. Finite-amplitude nuisance fitting and
coverage have not been demonstrated.

Sparse24timestamp nightly-drift eigenvalues were0.02959/0.04741 (formal
distance0.0516-0.0653). Full sampling improves sensitivity but does not remove
the strong degeneracy in this particular local model. No extrapolation from
the sparse result was used to make that assessment.

## Limits on interpretation

The free drift model may be more permissive than independently calibrated
astrophysical knowledge allows, or less permissive than real plasma variability.
The point is to identify that missing empirical input, not assume either answer.
Station nuisance projection holds the noise covariance fixed. The sky geometry
is the same on both nights at the expansion point; real source evolution could
add further degeneracies. Neither the period nor source parameters were scanned
to maximize an observed feature. No external review or new physics claim.

Both research runs and all tests are terminal. Goal remains active.

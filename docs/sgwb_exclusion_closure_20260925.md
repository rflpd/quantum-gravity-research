# SGWB Historical Replay Closure

Previous estimator/rounding audit was progress. This final bounded exclusion
check closes the unresolved historical exact-reproduction task; it does not
close all SGWB research or assert a scientific anomaly.

## Exclusions

Rehashed the same historical spectrum, without changing any mask or amplitude.
All 54,593 rows have finite frequency, estimator, sigma and mask. All sigma
values are positive; inverse variances are finite and nonzero. No zero estimator
values or numerical zero-weight sentinels were found. Arbitrary finite values
were not classified as sentinels or deleted based on size.

The mask excludes 4,600 bins: 8.42599% overall, and 2.74523% in inclusive
20-300 Hz. These match the rounded 8.4% and 2.7% described in the
[original paper](https://arxiv.org/html/2508.20721v1), section III.5. Agreement
of fractions does not prove that every individual notch is identical.

The directory URL returned HTTP200 but its body is a DCC homepage, not a file
listing. This is explicitly NOT successful directory discovery. Retained body
and response receipt are in `data/derived/sgwb-exclusion-audit-v1/`.
The listed readme_astro.md covers population posterior products, not the
cross-spectrum estimator configuration. No hidden notch list was recovered.

Decision: stop numerical variants of the old alpha=0 replay. The original
rounding mismatch stays failed and unexplained; calibration/processing/release
differences are possibilities, not established causes. No inference that the
publisher result is wrong. No scientific-data deletion.

## Current Summary Check

Independently read the retained P2600217-v10 PDF, printed Table III. For alpha=0,
revised O1-O4a gives (1.1 +/- 4.8)*1e-9 and disjoint O4b-O4c1 gives
(0.3 +/- 4.9)*1e-9. Combining rounded summaries under independent Gaussian
errors gives (0.7082465 +/- 3.4289212)*1e-9. This matches the printed combined
(0.7 +/- 3.4)*1e-9. Their difference is 0.11663 standard deviations under the
same assumptions. No evidence for period inconsistency at this summary level.

This checks arithmetic on published results; it is NOT independent replication
from observations, new constraints, or a qualified arbitrary-spectrum likelihood.
Different spectral-index rows share data and cannot be multiplied as independent
measurements. The old unrevised O4a point estimate is not mixed into this check.
See the [current paper](https://dcc.ligo.org/public/0207/P2600217/010/O4bc1_Isotropic.pdf).

Script: `scripts/sgwb_exclusion_audit.py`. Machine-readable results, source
hashes and retrieval outcomes: `data/derived/sgwb-exclusion-audit-v1/checks.json`.
The previous raw replay and its failed comparison receipt remain unchanged.

## Next Research Action

Do not repeat the old mask/rounding/directory checks. The available current
summary validates only one fixed spectral shape. It cannot distinguish a
primordial component from an astrophysical foreground of similar shape.
Before new models, make one targeted check of the official GWOSC publication
data links for the revised isotropic search (arXiv2608.23477), rather than
revisiting the unchanged DCC page. If no current per-frequency release is
verified, record that source-access limitation and redirect to a dataset with
a verified likelihood. Do not replace missing measurements with projected O5
curves or claim progress toward new physics by merely recombining published rows.

Ultimate goal active, no significant independently checked discovery.

# Holometer source and inference gate

## Outcome

New route screened, not an empirical analysis or discovery. Official data link
identified, but local download returns HTTP 403. No access workaround attempted.
Two primary papers acquired with hashes in
`data/raw/holometer-source-v1/receipts.json`; no measurement CSV acquired.
Previous goal turn was a user-requested status explanation, not research progress.
This batch adds source evidence and changes the acquisition/inference decision.

## Sources and actual access

- Official listing: https://holometer.fnal.gov/ (readable via web tool).
- Listed measurement: https://holometer.fnal.gov/data/holo_data_PRL2016.csv
  (web tool cannot render CSV; local ordinary HTTPS request returns 403).
- Original measurement: https://arxiv.org/abs/1512.01216v2
  PDF acquired, 719697 bytes, SHA256
  `a3b6269430931da431f42678fb0221927001a55b6770e9f83aea35bc9e7b3fdd`.
- Recent theory: https://www.nature.com/articles/s41467-025-67313-3
  published 23 December 2025, journal volume dated 2026. HTML acquired.
  The article explicitly says QUEST data were provided with limited access and
  cannot be publicly shared by its authors. No QUEST download/contact attempted.

Acquisition script: `scripts/holometer_source_fetch.py`. Immutable output,
45-second per-source timeout, 8 MB cap, receipts for failures and successes.
Hashes pin acquired bytes, not independent publisher authentication.

## Evidence affecting the next analysis

Original measurement text (PDF pp. 4-5) describes a real cross-spectrum,
auxiliary-channel frequency vetoes, a 10% calibration uncertainty, and small
adjacent-bin correlations included in its integrated test. Its published null
result constrains a particular predicted shape, not quantum gravity generally.
These are paper statements, not locally reproduced results.

Recent article's parameter-constraint section instead compares predicted PSD
with measured spectral density at each frequency, treating measurement
uncertainty as negligible for the selected data. Its ranges 0.4 <= nu <= 4
(Holometer) and 0.38 <= nu <= 1.8 (QUEST) are DIMENSIONLESS frequencies, not MHz.
This is an envelope constraint; it must not be relabelled a calibrated 95%
likelihood limit or a detection. The papers can use different spectral products
and selections. No contradiction or paper error has been established.

Relevant unresolved question: which measured statistic was used in the recent
envelope comparison, and how is its response related to the two-instrument
cross-spectrum rather than a single-instrument auto-spectrum? Need geometry,
separation, sign/phase, units, binning, covariance and veto provenance.
Do not insert an auto-spectrum template directly into a cross-spectrum fit.

## Next bounded work

1. Inspect the recent supplementary derivation and references to determine
   the actual measured statistic and two-instrument response assumptions.
2. Locate an independently hosted official/author measurement release, if one
   exists. Do not repeatedly retry the denied endpoint, invent CSV columns,
   digitize plots as precision data, or use restricted QUEST data.
3. Only after data access and statistical conventions are established, replay
   the published null test before testing a prespecified alternative shape.
4. If no suitable public data product is available, close the empirical branch
   for now and retain the theoretical response question as unqualified.

No fit, new bound, anomaly, or new physics claimed. All acquisition processes
finished. Broad research goal remains incomplete; this is a route-specific
access limitation, not a global impasse.

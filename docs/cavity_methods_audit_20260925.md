# Cavity methods audit

## Source acquisition

Previous batch made progress by computing a defined stability diagnostic.
This batch acquired and inspected the actual two-page supplement, including
its four plotted panels. It does not resolve the estimator convention.

Source URL:
https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41467-021-27884-3/MediaObjects/41467_2021_27884_MOESM1_ESM.pdf

Local file: `data/raw/cavity-methods-v1/supplement.pdf`.
SHA256: `b1ae8fcacf60f73df7132cc9a8cebb8eeac5f69572d3593ffd6aa92b65d3eb35`.
Downloaded using curl with 30-second and 4-MiB bounds. Browser endpoint failed
with cache miss; direct public GET succeeded. PDF file type verified, text
extracted and page 1 visually inspected. No external code executed.

## Findings

The [main figure 2 caption](https://www.nature.com/articles/s41467-021-27884-3)
identifies blue circles as the combined distant-laser instability, with a
40 mHz/s linear drift removed. It distinguishes local clock comparisons and
the theoretical noise curve. Thus our diagnostic should not be divided by
sqrt(2) to force a match with a single-laser value.

The supplement supplies additional windows: 222000-232000, 270000-288000,
754000-765000 and 832000-890000 seconds from 2019-07-06 UTC. It repeats the
drift correction and links the same Zenodo release. There is no implementation
or explicit gap/window estimator in its two pages. Its last window overlaps
the acquired figure-2 segment, so it cannot be independent confirmation.

## Decision

Do not mark exact published-curve reproduction complete. The current result
remains a complete-valid-window diagnostic on already weighted measurements.
No arbitrary normalization, extra detrending, gap compression, or estimator
selection based on closeness to 7e-17. The inspection rules out a simple
single-versus-combined attribution as a justified explanation; it does not
identify the cause of the numerical difference.

There is no need for another search for this same supplement. The useful next
bounded calculation is independent verification of the discrete MDEV definition
against a maintained reference implementation on contiguous synthetic series,
followed by a fixed selection/transfer-function audit. That would verify our
implementation, not recover the authors' missing-window rule. A discovery
spectrum stays unqualified until instrument/noise assumptions are defensible.
Do not equate five local passing tests with external experimental validation.

Theoretical corrections and prior branch closures remain unchanged. No new
physics, physical exclusion, fit significance, or live process.

# Radiation-collapse frontier and public event acquisition

## Goal accounting

Previous goal turn: progress, published aggregate calculation executed and
documented. Current turn: progress, new primary papers and actual public
event data acquired and validated. Overall goal active, not complete or
globally blocked. No discovery and no new empirical exclusion.

## Current literature

Downloaded pinned arXiv PDFs2506.05507v2 and2608.07205v1 using
`scripts/radiation_frontier_sources.py`; URLs, sizes, hashes, failure receipts
in `data/raw/radiation-frontier-v1/receipts.json`.

XENON collaboration, PRL136,120201 (23March2026):
https://doi.org/10.1103/2jm3-4976 . Version-of-record PDF also acquired from
https://publikationen.bibliothek.kit.edu/1000191643/177588474 .
Do not rely solely on arXiv's HTML transcription (some ranges/uncertainties
are malformed and its supplemental link is a placeholder).
Paper tests Markovian CSL/DP with1-140keV reconstructed energy and an unbinned
likelihood. Relative to the2022 ER analysis, efficiency changes affect the
CSL/DP results by approximately17%/6%. Background treatment also changes.
Version-of-record data availability explicitly says supporting data are not
publicly available and can be requested from authors. No request sent.
These published constraints are prior art, not our results.

Manti et al., arXiv:2608.07205v1,7August2026:
https://arxiv.org/abs/2608.07205v1 . Proposed atomic radial-distribution
calculation modifies low-energy radiation spectra for Ge/Xe. This is an
unvalidated-by-us preprint, not a discovery by this project. Interatomic
crystal/liquid correlations are left for future work. No claim that this
omission is detectable or novel to address.
Its advertised https://github.com/simonemanti/collapse returns404 via web
and public GitHub API. Zenodo record21234978 is retrievable as metadata but
has `access_right=restricted` and `files=[]`. No restricted content accessed.
Earlier commentary saying it "supplies code" described the paper's claim;
actual public availability is NOT verified and currently fails this check.

## Actual public data

Official collaboration page https://xenonexperiment.org/public-data/ links
https://zenodo.org/records/7992017 (v2), supplementing PRL129,161805(2022).
`scripts/xenon_er_release_fetch.py` acquired metadata and the approximately
29kB ZIP; publisher MD5 `fab7d9ea3e9b3a2d8ba837554d3bf315` and size matched.
Archive members were checked for unsafe paths and total unpacked size before
extraction. Local receipts and per-file SHA256 inventory:
`data/raw/xenon-er-release-v1/`.

Readme and numerical arrays inspected. Integrity command
`.venv/bin/python -W error scripts/xenon_er_integrity.py` passed, exit0.
Output: `data/derived/xenon-er-integrity-v1/report.json`.

-433 event energies,1.698969841 to29.984901428keV; matches release count.
-787 efficiency samples,0.1 to29.876654718keV, values0 to0.820908045.
-300 best-fit background samples,0.05 to29.95keV, nonnegative and finite.
 Background units events/(tonne year keV), energy reconstructed keV.
-All member hashes match acquisition inventory; energy grids strictly increasing.
-Other included files are published dark-matter/axion limits, not collapse
 likelihoods and not additional events.

## Decision for the next batch

This supplies genuine low-energy event data, but not the complete2026
collapse analysis. Do not extrapolate433 events to1-140keV, reuse the old
efficiency as updated calibration, or freeze a fitted background and report
discovery significance. The release contains a total best-fit background,
not component nuisance templates/covariance. Its efficiency grid does not
quite cover the full advertised event window: no silent endpoint extension.

Next bounded task: determine from the2022 methods whether the background
curve already includes efficiency, pin exposure and resolution, and assess
whether a predeclared conservative signal-only test within a supported
window can be physically calibrated. Separately, check whether the2026
published supplement provides a reproducible atomic signal model despite
the inaccessible newer code. Stop before fitting if response normalization
or model validity cannot be established; do not manufacture an anomaly by
treating absent calibration information as known.

Older Gran Sasso repository check: CREF788 lists only a restricted article
PDF, no numerical files. Trieste record web open failed. No further repeated
search for those same missing spreadsheets scheduled. No data deleted,
no messages sent, all processes terminal.

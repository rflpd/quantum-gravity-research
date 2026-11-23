# Photon-survival numerical release audit

Date: 2026-09-26. Previous goal turn: progress (primary-source acquisition and
identification of required likelihood inputs). Current batch: completed two
release checks. No inference or new bound.

## HAWC

Acquired arXiv:1911.08070, internally labeled v2, 25 March 2020:
`data/raw/hawc-decay-gate-v1/paper.pdf`, 766409 bytes, SHA256
`95618c8ef2e95320d1dcac13e29ad2d256eb52e51b3426fe85204e1da4cac9b1`.
The bounded acquisition helper recorded a certificate-verification failure for
the official data index; no certificate bypass or repeated download attempted.
Web index retrieval also timed out. This is an access failure, not proof that
the observatory has no public likelihood products.

[HAWC paper](https://arxiv.org/abs/1911.08070v2), supplement page 8, was visually
inspected. Table IV supplies seven summed count bins. Its migration column uses
a different cutoff at each bin's lower edge, not a single common-cutoff model.
The analysis uses a source-resolved likelihood and energy response, not this
summed table. Neither a response matrix nor the necessary source-resolved counts
was acquired here. Do not fit these seven entries as the published likelihood.
No new constraint is obtained by retaining only the highest bin.

## BOAT spectral release

Followed the older Zenodo record's latest-version link to
[record 20345064, v4, May 22 2026](https://zenodo.org/records/20345064).
This is an author release for arXiv:2511.15542, not a collaboration detector
likelihood. It lists spectral plotting data, computed attenuation curves, and
instrument sensitivity curves. A sensitivity curve is not a response matrix.

Acquired `data/raw/boat-survival-gate-v1/record.json` (10851 bytes) and
`spectrum.csv` (583 bytes). Receipts preserve URLs, timestamps and SHA256.
`scripts/boat_survival_release_gate.py` verifies the publisher MD5, parses the
whitespace-separated table despite its .csv suffix, and checks finite positive
values and increasing energies. Output:
`data/derived/boat-survival-release-gate-v1/report.json`.

Verified MD5: `5d2aecf5c7b7c7c6629bcf8fe442d145`.
Eight rows, four columns: energy, flux, lower error, upper error.
Energy range: 0.2359-5.241 TeV. Zero points above 30 TeV.
The actual file includes asymmetric errors although the landing-page column
description mentions only energy and flux. No covariance or count-level
response accompanies this inspected table. The other listed high-energy
attenuation tables are model products, not extra measured spectral points.

## Decision and next action

Neither inspected product qualifies the desired independent photon-survival
likelihood. This is not a claim that the publications are wrong or their full
analyses cannot be reproduced through other releases. Do not download all
attenuation curves just to fit model predictions to themselves.

Next inspect arXiv:2511.15542 and its explicit observational references to
establish what evidence, if any, supports the above-30-TeV motivation and whether
the distinction between prospective sensitivity and actual data matters there.
Stop that branch if it only supplies forecasts or source-assumed extrapolations;
do not count a conditional forecast as progress toward a detected violation.
Existing timing degeneracy and joint photon/electron assumptions still apply
where relevant. No external contact. All jobs terminal; broad goal incomplete.

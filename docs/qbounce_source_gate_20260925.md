# qBounce Source And Epoch Gate

## Why This Lead

Previous goal turn made progress by closing a degenerate boson statistic.
Local route review and text search found no completed qBounce analysis.
This lead concerns gravitationally bound neutron quantum states, not light
curves, clocks or the closed atom-WEP fit. Quantum matter in a classical
gravitational potential does not itself demonstrate quantized gravity.

## Primary Evidence

[Micko et al., 2023 proceedings](https://arxiv.org/html/2301.08583v1)
report 2021 data: g=9.8120 +/- 0.0018 m/s^2, versus local corner-cube
g=9.804925 m/s^2. Their reported 3.94-sigma offset is not our discovery.
The two measured transitions are 1->6 and 2->7. Sections 4 and 5 discuss
rotation, phase offsets and multistate corrections; some corrections are
already in the numerical model. They must not be applied twice. The paper
names experiment DOI 10.5291/ILL-DATA.3-14-412.

[Lachaume, 2026 thesis](https://repositum.tuwien.at/handle/20.500.12708/228705)
is a different measurement, not a new version of the older dataset. Its
conclusion (printed p.77) reports the 1->7 and 2->9 transition analysis:
g=9.7896 (+0.0074/-0.0070 statistical) (+/-0.0005 systematic) m/s^2,
approximately two sigma below the classical value. Section 4.2.3 discusses
systematic corrections. This is opposite in sign to the older offset.
The abstract also reports no significant spin-dependent shift. We inspected
the record, selected results/systematics sections and conclusion, not the
entire thesis. It is a dissertation, not independent external validation of
our analysis. Do not combine quoted errors as independent likelihoods.

## Access And Provenance

The [ILL experiment record](https://doi.ill.fr/10.5291/ILL-DATA.3-14-412)
returned HTTP 200 locally, despite a browser-tool access error. Its body is
an actual experiment landing page, not the experimental data. It states that
ILL credentials are needed for downloads and supplies
`https://data.ill.eu/proposal/?infoView=data&proposalId=85564`.
No login, authentication bypass or data download was attempted. The record
also says the experimental report is unavailable for download.

`scripts/qbounce_source_gate.py` retains four payloads with timestamps, exact
URLs, response metadata and SHA256 in `data/raw/qbounce-source-gate-v1/`:
2023 HTML, thesis metadata HTML, thesis PDF, ILL landing HTML. Total
14,777,368 bytes. Thesis PDF hash:
85a05d00cbb2259e5fafe7e08ae8d7efe449f3fa50d5d22db4f9904a1be71304.
PDF text was inspected using `pdftotext -layout`; temporary extraction is
`/tmp/qbounce-thesis.txt`, regenerable from the retained PDF. The 2025
conference record was bibliographic only, not a verified data release.

## Decision

The historic positive offset is not a presently replicated, common-sign
anomaly established by this screen. Opposite signs do not prove incompatibility
without a shared physical model, selection analysis and covariance. Neither
result establishes a gravity violation. A single effective-g shift would
need to explain both rather than select the more significant result.

No raw baseline replication, numerical inference or new-physics fit is
qualified. The known ILL route needs credentials; do not repeat download
attempts at the same URL. Before selecting this as a production route, perform
one bounded check for a separately published numerical scan table and associated
calibration/covariance release linked by the thesis or its cited experiment.
If absent, retain this as an unqualified lead and move on, without digitizing
plots into an invented precision likelihood. No request to the user is needed
for this bounded public-source check. Overarching research goal remains open.

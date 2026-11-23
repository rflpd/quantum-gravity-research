# Higher-S2 window: physical benchmark below competitive sensitivity

Previous turn: progress through a domain-overlap gate. This batch: progress
through an explicitly normalized published radiation model folded through
the public response. No discovery, calibrated limit or goal completion.

## Model and protocol

Source: arXiv2506.05507v2 supplemental EqS1/TableS1, PDFpage8, visually
inspected. Local SHA256991e1b9b76ddcd6d7b6dc4d65bdead0a224b2caec3df616507dc534756120526.
https://arxiv.org/pdf/2506.05507v2 . This is the published authors' clamped-
orbital approximation, not the unavailable newer radial-distribution code.
CSL is used here as a comparator for collapse phenomenology; it is not a
gravity-derived DP prediction, nor a bridge between GR and quantum theory.
The formula assumes r_C >=1.15e-8m and depends on lambda/r_C^2.

Fixed1000-3000PE window chosen for higher-energy support, before this batch's
calculation; no event-dependent scan. Science event values were not read in
this runner (file hashes were verified). Only1-10keV photon contributions
included, with complete local ER deposition assumed. This is not a full
signal prediction or a bound on missing-energy contributions.

## Computation and verification

`scripts/xenon_csl_feasibility.py`, `-W error`, exit0.
Artifact `data/derived/xenon-csl-feasibility-v1/report.json`.
SI constants, reference proton mass, xenon molar mass0.131293kg/mol,
86400seconds/day,356770kgdays. Conversion from per-joule to per-keV cancels
the energy-unit factor in1/E. Approximation and constants recorded in output.
Photon rates integrated within energy bins; released response held constant
per bin. Fractional S2 edge acceptance uses uniform density within bins.

Three unit tests passed: neutral-charge cancellation atzero photon energy,
high-energy incoherent limit2970, explicit ordered versus unordered orbital
pair sum, alternate fine-structure-constant normalization and linear scaling.
These are internal controls, not external validation of the atomic model.

At benchmark lambda/r_C^2=0.0037 s^-1 m^-2:

| Orbital alpha | Expected selected events |
| --- | --- |
| 1.00 | 0.57070089 |
| 1.25 | 0.54127384 |
| 1.50 | 0.50937280 |

At0.01 s^-1 m^-2 central prediction is1.46290events. Alpha variation is
not a complete theory/detector uncertainty assessment. No backgrounds fitted
or subtracted, no observed-window significance calculated.

For this proposed background-free counting procedure, even zero observed
events has95% Poisson upper mean -ln(0.05)=2.99573. The most favorable of
these three nominal templates would yield a parameter floor0.0194221,
over5times weaker than the0.0037 benchmark. This is a conditional sensitivity
comparison, NOT a universal information-theoretic bound or full likelihood
statement. Other windows, omitted photons, and alternative models are not
excluded by this calculation.

## Decision

Close a white-noise CSL parameter scan for this particular1-10keV,
1000-3000PE construction. It is not competitive even under the hypothetical
zero-count outcome with the nominal response and full local deposition.
No reason to improve numerical precision or invent missing detector
uncertainties for this fit. Keep the response and code as a reproducible
benchmark, not a newly constrained model.

Do not transfer the CSL result into a DP limit: gravity normalization,
spatial kernel, smearing convention and spectral shape differ. The source
also notes an8pi difference between named DP conventions, so previous
published radius bounds cannot be combined by matching symbols alone.

Next research selection should require evidence of competitive sensitivity
and a model distinction before another event acquisition. This does not
establish that all collapse tests are dead ends. Radiation work has produced
reproductions and rejected pairings, not a candidate anomaly. No external
review/messages, all jobs terminal, no deletion. Goal remains active.

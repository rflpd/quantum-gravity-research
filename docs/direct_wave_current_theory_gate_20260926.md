# Current theory and source-alternative gate

Date: 2026-09-26. Previous turn: progress (forward-filter prediction control).
This batch refreshes primary literature before expanding source models.

## Acquired primary sources

`data/raw/direct-wave-source-alternative-v1/` retains URLs,UTC and hashes.
evolution.html: arXiv2608.23209,370305 bytes,SHA256
1700291d45c55e6ec59d6ff2b29963ee4752a2a051231a20e6f8218e73a6a7c6.
Current abstract identifies v2,2026-09-19. Read relevant full-text paragraphs
on response filtering, model limits and NR calibration, not only abstract.
https://arxiv.org/abs/2608.23209v2

eob.html: arXiv2303.18039,1627763 bytes,SHA256
e11c14c1afe9eceb34181479727720d37b49639c71a6c0633f5c5021873fcdaa.
Current abstract identifies v2,2026-07-17. Acquired unversioned HTML URLs,
so content identities are hashes, not assumed immutable URL paths.
https://arxiv.org/abs/2303.18039v2

Companion2609.09531v1 (2026-09-08) abstract screened only, not acquired or
equations validated: https://arxiv.org/abs/2609.09531v1.
It motivates a rational Green-function model with physical residues and
horizon-frequency zeros, rather than only a list of QNM frequencies.

## Consequences for our interpretation

The current evolution paper explicitly treats the extracted direct wave as
a response-filtered representation of source information. It discusses0178
and limits of the simple plunge model, rather than treating finite-time
frequency disagreement as new physics. It also requires NR calibration for
quantitative interpretation. These are existing scientific discussions, not
our discoveries. No conclusion about its claimed late-time asymptote has
been independently validated in our local work.

IMPORTANT refinement: a generic source-filter distortion control is valid
mathematically, but forward-filtering an approximate h_DW a second time is
not automatically the correct physical prediction for a response-filtered
observable. We have not established whether that analytic h_DW should be
interpreted as an unfiltered component, a source proxy or an already
response-filtered approximation in each usage. Our last two fit variants
test explicit constructions; neither alone settles that model mapping.
Do not describe the last forward-filter fit as resolving the full physical
filtering ambiguity. Its injection gate validates numerical consistency only.

To test the physical chain, define source I, response G and filter F, then
compare F[G I] with filtered simulation data. Substituting F[h_DW] requires
justifying h_DW=G I, not merely knowing it has a plausible evolving frequency.
This is a bookkeeping/interpretation correction, not a newly derived theory.

## EOB independence gate

SEOBNRv5HM is NR-calibrated (442 simulations plus13 perturbative waveforms),
including waveform and merger-ringdown information. A full EOB waveform can
be a useful GR reference but is not an automatically independent source-only
prediction of the NR ringdown. Whether0305 itself is in a specific calibration
set remains UNVERIFIED: text search did not establish inclusion or exclusion.
Do not label it held-out, nor treat absence of an ID string as proof.
No pySEOBNR installation, EOB fit or renewed event sampling performed.

## Decision and next gate

Do not add unconstrained EOB trajectories to the current formula or expand
fits until source-response mapping is explicit. Next inspect companion
2609.09531's primary equations and code/data availability for an independent
G*I forward calculation. Require physical residues/normalization, full
source prescription, boundary conditions and reproducible coefficients.
If no bounded reproducible route exists, close direct-wave inference here
and retain the numerical diagnostics as falsified shortcuts. They are not
a validated quantum-gravity observable or evidence for horizon deviations.
All jobs terminal; no discovery; ultimate goal incomplete.

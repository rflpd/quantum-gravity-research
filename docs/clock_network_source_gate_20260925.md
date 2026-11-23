# Multi-Site Clock Source Gate

## Outcome

Two concrete public time-series releases located; both metadata API requests
returned200. This changes the next action from generic source searching to a
bounded archive metadata inspection. It does not qualify a discovery analysis.
The previous single-baseline discrimination batch was progress and remains
closed; none of its holdout amplitudes were opened here.

| Campaign | Record | Archive bytes | Publisher MD5 |
| --- | --- | ---: | --- |
| 2022 ROCIT | 17107693 | 83530540 | 4ae290f559c90b462991286c933a1147 |
| March2023 | 16539534 | 87204378 | d72833aa30a5f43f500ca111329bf412 |

These sizes/checksums are publisher metadata, NOT locally verified archive
payloads. No measurement archive downloaded this turn. Two JSON metadata files
total26932bytes retained by `scripts/clock_network_metadata.py` with bounded
2MiB/request,30second timeouts. URLs, byte counts, SHA256 and file links in
`data/raw/clock-network-metadata-v1/receipt.json`; original records alongside.

## Source Evidence

[2022 release](https://zenodo.org/records/17107693) describes one-second
fractional-frequency ratios with MJD timestamps, validity flags and per-pair
YAML metadata. Only fiber-network comparisons are included, not every satellite
comparison in the associated paper. The server's archive preview lists local
and remote pairs and daily files, including INRIM/SYRTE and PTB/INRIM.
Coincident dates are not proof of overlapping valid timestamps.
The record warns about inconsistencies.

[Lindvall et al., Optica2025](https://doi.org/10.1364/OPTICA.561754)
discusses clock/link discrepancies, including an INRIM GNSS-distribution issue
and possible Sr clock shifts. Do not transfer a satellite-link problem to a
fiber-only record without checking the channel mapping. Some remaining offsets
could involve reference values rather than an identified experimental failure.

[2023 release](https://zenodo.org/records/16539534) also advertises one-second
ratios, MJD, flags and YAML, covering seven clocks at four institutes. It is
the release cited by [Pizzocaro et al., 2026](https://arxiv.org/html/2604.27963v1).
The paper excludes published frequency-ratio values involving PTB-Sr3 because
of a laser-induced shift that cannot be retrospectively corrected. Shared
clocks correlate different ratios; the appendix gives correlations between
reported averaged measurements. That matrix is NOT a sampled noise covariance
for oscillation searches. The archive may still contain affected channels.
Its DOI was described as reserved in the preprint, but the public record now
responds successfully: do not reject it solely from that older wording.

## Prospective Measurement Contract

This is atomic-clock comparison data, not the previous equal-cavity observable.
Derive the species-dependent response before applying any dark-matter template.
Pairwise ratios sharing a clock are not independent detectors. A triangle
closure also cancels any purely clock-based scalar signal at synchronized times;
it can diagnose link inconsistency, not serve as a guaranteed discovery channel.
Multiple baselines alone do not defeat arbitrary per-clock systematics.

Prioritize2023 for a bounded metadata-only archive inspection: newer campaign,
explicit multi-site channels and published systematic caveats. Before acquisition,
read the linked optical-link format and processing conventions, and enumerate
metadata entries through the server preview or bounded range access if supported.
Do not execute the released Python package. If remote metadata cannot be obtained
alone, a single checksum-verified archive within90MiB is sufficient; do not fetch
both campaigns preemptively. Maintain100GiBfree and preserve all provenance.

Freeze the next gate before reading amplitudes:

1. Identify clock species, numerator/denominator convention, time scale,
   counter weighting, applied shifts, filters and validity flags from metadata.
2. Map shared clocks and links; provisionally quarantine PTB-Sr3 from discovery
   work pending the documented correction issue, without deleting its evidence.
3. Check actual simultaneous valid coverage and independent baseline geometry.
4. Determine whether sufficient calibration and time-series noise information
   exist for a shared-field model; aggregate uncertainty tables alone do not pass.
5. Stop if essential timing/response information is missing. Otherwise predeclare
   one model and calibration/holdout split before inspecting spectral outcomes.

No significant finding, fit, installation or running job from this batch.

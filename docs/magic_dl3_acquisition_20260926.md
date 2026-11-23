# Open event-data qualification: MAGIC DL3

Date: 2026-09-26. Previous batch: progress (closed forecast-only BOAT fit).
This batch acquired real event/response data and audited observation identity.
No spectrum, likelihood, LIV limit, or discovery established.

## H.E.S.S. test release not eligible for discovery claims

Acquired release notes, README, and Zenodo metadata under
`data/raw/hess-dl3-gate-v1`. README and PDF match publisher MD5 checksums.
The README explicitly prohibits new scientific claims about the sources and
scientific publications derived from the data. Retain its terms verbatim in the
downloaded README. No event archive downloaded. Do not silently treat a public
test release as permission for our intended discovery use.

## MAGIC release acquired

[MAGIC Collaboration, PDR1 v0.3](https://zenodo.org/records/13898269) is a Crab
Nebula release covering varied observing conditions. Its embedded README
permits technical and scientific exploitation under CC-BY 4.0 and requires
citation of the release and [validation paper](https://arxiv.org/abs/2409.18823).
This is not the Mrk501 flare dataset and not a PeV observation sample.

`scripts/magic_dl3_acquire.py` downloaded the pinned metadata and ZIP with a
50 MB download cap, checked publisher size/MD5 and all ZIP CRCs, and inventoried
members without extraction or code execution. Stored at
`data/raw/magic-dl3-v03-v1/` with receipt and timestamps.

- Size: 45600331 bytes.
- MD5: `73234a0141811c4b65902d8dcbd00dcd` (publisher match).
- SHA256: `507b749de604c843931d632e8f59c71fe0bec212a0bebec336480aa5db85ab48`.
- Metadata SHA256:
  `aa388e8e69d3222bd999341f7c3e978ce66a7fe50bba7580c5d00627eccea848`.

Older v0.2 metadata was retained in `data/raw/magic-dl3-gate-v1` for provenance,
but no v0.2 archive was downloaded. Never mix its checksum with v0.3.

## Identity check

`scripts/magic_dl3_inventory.py` reads compressed FITS indices inside the ZIP.
Report: `data/derived/magic-dl3-inventory-v1/report.json`.

11 groups, 269 observation-index entries, 243 distinct observation IDs,
26 repeated IDs. Each group has internally unique IDs and positive durations.
The README warns that the multi-offset 0.4-degree sample overlaps the
single-offset sample with different response productions. Repeated IDs must
not be counted as independent observations.

Initial exact timestamp-equality assertion failed for ID 5032065. The audit
now records differences rather than assuming identical exposure. Its two
entries have common start 341547526.871689 s but end at 341548284.142852 and
341548409.687441 s. All other repeated IDs have matching index start/stop.
This is an index-level observation, not proof of an erroneous release or
byte-identical photon lists. GTIs, time reference metadata, event selection,
and response provenance must be inspected before interpreting the difference.

The first exploratory FITS read failed because gzip bytes were passed as raw
FITS. Explicit gzip decompression fixed it; no ignore_missing_simple override
or damaged data was used. No environment changes or analysis installation.

## Scientific gate before fitting

1. Inspect GTI/events/response coverage for a prespecified non-overlapping dark
   sample; honor documented energy thresholds, particularly for moon data.
2. Estimate attainable photon-survival sensitivity against existing PeV limits.
   If this lower-energy sample cannot support a distinct scientifically useful
   test, stop before building an extensive calibration-only pipeline.
3. Only if a justified test survives, reproduce a standard Crab spectrum with
   a supported analysis library and background treatment, then perform injection
   recovery and systematics checks before considering new-physics inference.

Having open data removes an access obstacle; it does not create statistical
power, remove source-model assumptions, or imply progress toward a final theory
by itself. All jobs terminal; broad goal remains incomplete.

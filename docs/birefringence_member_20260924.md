# Selective full-event metadata retrieval

Date: 2026-09-24. Previous turn: progress, completed sample-integrity checks.
Selective retrieval succeeded within the frozen 128 MiB transfer cap.

Archive: https://zenodo.org/records/21403342/files/SSB.zip
Total archive size from HEAD: 1,242,350,333 bytes. A 22-byte tail probe
returned HTTP 206 with exact Content-Range/Length. ZIP access then transferred
28,170,030 bytes in six requests. Each range identity/length was checked.
The first alphabetically sorted HDF member is GW230601_224134, stored as
`../SSB/samples/O4a/ssb_GW230601_224134_kv5_posterior_samples.h5`.
The traversal prefix was NEVER used as a filesystem path: bytes were read
through ZipFile and saved under the fixed local name `event.h5`.

Member size: 35,403,435 bytes; CRC32: 1542277370, verified on decompression.
SHA256: `af8fd6ce2757e0d8d56bc13e90c3dbc3c067071f62a9e4f4c5efb67c618394a3`.
All cached ranges and member hash pass offline replay. No publisher whole-ZIP
MD5 check was performed. The range responses supply neither ETag nor
Last-Modified, so there is no server-side version validator; CRC and fixed
record identity mitigate but do not eliminate that provenance limitation.

Raw ranges, member and receipts: `data/raw/gw-birefringence-member-v1/`.
The decompressed member is an extra derived disk copy, not new acquisition.
Including the separately retained probe, cumulative acquisition is now
4,375,978,153 bytes. This counts retained overlapping range bytes, not unique
archive coverage. Generated receipts excluded; disk use includes every copy.

## Metadata recovered

Run label: `ssb_kv5_rerun_v1`.
Analytic prior: kv5 Uniform(0, 5e-13), unit m.
Distance: UniformSourceFrame(600, 9000), Mpc, Planck15.
Source: `bilby_tgr.ssb.source.lal_binary_black_hole`.
Conversion: `bilby_tgr.ssb.conversion.convert_to_lal_binary_black_hole_parameters`.
Approximant: IMRPhenomXPHM. The config prior dictionary agrees with the
analytic kv5 prior. Strings read as inert data, never evaluated or imported.

Artifact: `data/derived/gw-birefringence-v1/member_metadata.json`.
These are ONE released run's settings, not demonstrated settings for all forty
curated events. Its kv5 name and flat-prior metadata differ from the curated
ssb_coeff naming and the paper's propagation-time prior description. This
could reflect a rerun or parameter conversion; neither is assumed. No bug,
prior correction or scientific discrepancy established from this difference.

## Next decision

Metadata exist, so the missing-metadata stopping condition did not occur.
Use existing local files to check whether this full event and the curated
event share posterior rows, and inspect the recorded package versions/source
conversion before identifying kv5 with kv5_eff. Do not generalize this prior
to all events. No more event downloads or new sampler until this mapping is
resolved. A mismatch should close common-coefficient inference rather than
trigger an unbounded acquisition chain.

Commands: scripts/birefringence_range_probe.py,
scripts/birefringence_member_fetch.py, scripts/birefringence_member_metadata.py
(all run with .venv/bin/python). No new packages, author-code execution,
posterior inference or long-running jobs. Overall goal active, no discovery.

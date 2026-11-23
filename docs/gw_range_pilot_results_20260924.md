# Partial-access pilot: integrity gate stopped

Standing-goal continuation; previous turn classified as progress. Heavy-field
curvature priority already addressed by `heavy_curvature_results_20260918.md`.
Its known, conditional result does not justify repeating the calculation.

Selected GW240420_175625 by smallest O4b container size, not by an interesting
signal. Its pinned container is96,144,364bytes; waveform group requested would
be `C00:IMRPhenomXPHM-SpinTaylor`. No waveform group was actually read.

One request to the manifest's versioned Zenodo API URL returned HTTP206 with
`Content-Range: bytes 0-131071/96144364` and Content-Length131072. Thus this
endpoint supports this particular partial request. It returned **no ETag**.
The frozen protocol requires stable strong ETags across requests, so it stopped
before consuming the body. No retries, alternate endpoint or relaxed identity
criterion were attempted. No samples, priors or calibration settings extracted.

This is NOT evidence of data corruption, a missing dataset, or a fundamental
inability to read HDF remotely. It demonstrates a limitation of this chosen
transport identity protocol on this endpoint. Publisher full-file MD5 remains
unverified. A partial block hash alone would not verify that full-file digest.

## Next action supported by evidence

A complete download of this ONE96.14MB event could be checked against its
published MD5 and a local SHA256, then used to measure compact extraction size
and inspect embedded priors. It fits the previously measured disk headroom and
parent acquisition budget, but exceeds this turn's4MiB pilot cap. Specify that
as a new bounded batch, not an automatic expansion of this failed experiment.
It would test extraction correctness, not make full235-event transfer affordable.
Alternatively, a different partial-access integrity strategy needs an explicit
threat model and independent validation before use. Do not falsely mark partial
data as publisher-checksum verified or repeat this unchanged ETag probe.

## Artifacts and verification

Scope: `docs/gw_range_pilot_scope_20260924.md`.
Code: `scripts/gw_range_pilot.py`; retained event/version, script hash and outcome:
`data/derived/gw-range-pilot-v1/result.json`.
Response headers/request time and block receipts: same directory, `transport.json`.
No remote code executed, dependencies installed, inference run or data deleted.

Run `.venv/bin/python scripts/test_gw_range_pilot.py` for six offline checks of
range validation, cached read/seek, source/manifest hashes and the actual stop.
These do not validate unexercised remote-HDF traversal or scientific likelihoods.

New retained scientific body bytes:0. Cumulative retained-source accounting stays
2,318,326,869. The server advertised a131072-byte response; transport buffering
or on-wire bytes before close were not measured, so this is NOT a zero-network-
traffic claim. Headers and generated logs are outside prior payload accounting.
No background job remains. Goal remains active; no new-physics finding.

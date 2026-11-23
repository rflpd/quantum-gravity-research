# Disjoint cavity windows acquired

Previous batch completed a conditional noise benchmark. This batch verifies
that additional public measurements exist outside the already analyzed segment,
instead of extending the benchmark-only chain.

Pinned source metadata: data/raw/cavity-source-pilot-v1/record.json,
Zenodo record5717954. Acquired three supplementary windows using the recorded
URLs, sizes and MD5 checksums, sequential bounded512KiB/30s GETs. All checksums
match. SHA256, UTC retrieval times and code/metadata hashes are in
`data/raw/cavity-holdout-v1/receipt.json`. Total new bytes914978.

| window seconds from2019-07-06UTC | samples | valid nonzero |
| --- | --- | --- |
| 222000-232000 inclusive | 10001 | 9696 |
| 270000-288000 inclusive | 18001 | 15125 |
| 754000-765000 inclusive | 11001 | 10922 |

Total valid35743. All windows mutually disjoint and precede our833000-874000
segment. One integrity/layout/disjointness test passes. Only finite-value,
shape, checksum, and validity-mask checks performed; no mean, spectrum,
stability, amplitude or noise parameters estimated from these new arrays.

## What this enables and does not prove

These are possible temporal holdouts on the SAME apparatus. Non-overlapping
timestamps do not establish statistical independence: instrument effects and
correlated physical fields can persist between windows. Supplementary stability
plots have already been viewed, so do not claim a fully blind experiment.
The numerical phase/amplitude series have not been analyzed locally. Published
window selection may itself be relevant to inference.

The larger832000-890000supplementary window overlaps the development segment
and was not acquired. The high-pass-filtered figure3 product was not acquired.
No duplicate or filtered samples silently count as independent evidence.

## Next decision

Before opening holdout amplitudes, freeze whether a specific spatial/sidereal
response prediction can be tested across these times. Establish laboratory
baseline geometry, phase/coherence assumptions, and per-window offset/drift
treatment. Compare that design with plausible shared instrumental modulation,
using timestamps/masks only. Do not scan the holdouts and then invent the test.
Do not presume that a multi-window extension is novel: the existing scalar
analysis and other prior work must be checked for the same observable.

If no identifiable distinction or qualified noise model is available, preserve
the holdouts unused rather than promote an oscillation to a discovery. Their
availability changes the next action but does not establish a scientific result.
Counter and noise calibration limitations remain; no discovery scan qualified.

Scripts: scripts/cavity_holdout_acquire.py; tests/test_cavity_holdout.py.
No jobs remain. Earlier closures and the broad research goal are unchanged.

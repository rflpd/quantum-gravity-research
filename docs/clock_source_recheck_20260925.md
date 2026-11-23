# Clock Source Recheck And Route Decision

Previous fixed-frequency batch was progress: no candidate promoted, no physical
limit, final holdout untouched. This bounded source audit changes the next action
from more 2023 fits to a concrete alternative archive qualification.

## 2023 Release: Keep Conditional Scope

The [release](https://zenodo.org/records/16539534) still lists one campaign ZIP
and points to general [tintervals software](https://github.com/INRIM/tintervals).
Fresh API metadata exactly matches the previously retained SHA256
67b770cf8fbbfb078ef7dbfd6d2a3d25832ba7d2cee59de336a9a35f875eee23.
This recheck did not identify an exact producer commit, servo transfer function
or counter weighting for the selected 2023 ratio data. The related 2025 code
and historical clock settings remain nonmatching evidence, as documented in
the earlier processing gate. This is an unresolved local provenance result,
not proof such documentation does not exist. No further physical inference or
late-holdout access is justified by the present fit. Preserve all 2023 data.

## Alternatives Actually Checked

[Sherrill et al., arXiv2302.04565](https://arxiv.org/pdf/2302.04565), data
availability on PDF page25, provides the study's data on author request. No
directly downloadable release was established in this audit; do not present
it as already acquired or immediately runnable. No author contact was sent.

The [GPS companion repository](https://github.com/benroberts999/gps-analysis)
is associated with arXiv2312.13723, not automatically the older 2017 domain-wall
search. Its README warns of a missing JPL endpoint. We checked the endpoint
directly instead of treating the warning as current fact.

## New Access Evidence

[JPL index](https://sideshow.jpl.nasa.gov/pub/jpligsac/) and its listed
[week729 directory](https://sideshow.jpl.nasa.gov/pub/jpligsac/729/) both returned
HTTP200 to local bounded requests on2026-09-25. The latter lists, among others:

- JPL0OPSFIN_19940010000_01D_05M_CLK.CLK.gz
- JPL0OPSFIN_19940010000_01D_05M_ORB.SP3.gz

Only HTML listings were fetched, NOT these measurement products. Filename
tokens suggest five-minute products; cadence, contents, provenance, reprocessing
version and suitability must be verified from headers and authoritative specs.
Listing modification dates are not observation dates. Week729 was an access
probe, not a selected science epoch or confirmed replication sample. A working
directory does not guarantee every listed object is downloadable.

Snapshots and URL/time/status/size/SHA256 receipts are in
`data/raw/clock-source-recheck-v1/`, acquired by
`scripts/clock_source_recheck.py`, with a2MiB cap per file and30s timeout.
Four files,345494bytes total: release API, pinned author README, JPL root and
week729 listings. README commit4832c565e35ef8c4cf4629480b109bf8715b7e17.
No downloaded author code was executed. A browser-only week fetch failed;
the later local HTTP200 and retained body supersede that access observation.
An unrelated PMC identifier tried during source discovery was rejected by title;
it supplies no research evidence. Nature/PMC browser access failures were not
interpreted as unavailable scientific data.

## Next Bounded Acquisition Gate

Inspect the pinned GPS author's loader/notebook as text to determine original
product names, epochs, cadence, reference clocks, differencing and orbital
coordinates. Compare these to live listed products before fetching a maximum
of one clock/orbit day pair with size limits and hashes. Use an epoch supported
by author methods, not the arbitrary access-probe day. Read headers/metadata
first; no spectral scan or full archive download. Establish whether this is
replication of the published GPS analysis or a different reprocessed product
requiring a new response/error model. The earlier cavity branch remains closed
for its stated standalone discovery proposal; public GPS products do not fix
that degeneracy. Ultimate physics goal remains open with no discovery claim.
